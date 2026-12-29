"""tools/eval_retrieval.py (specs/corpus.md R20) on scratch copies of the invented fixture trees.

No test opens a socket: the lexical runs patch it to fail, the hybrid runs pass a mock embed_fn and a
synthetic SQLite vector database (as ci/test_hybrid_search.py does). The real gold file is only read
and resolved against this tree, never searched.
"""
import contextlib
import importlib.util
import io
import json
import hashlib
import math
import os
import pathlib
import shutil
import sqlite3
import sys
import tempfile
import types
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIXTURES = ROOT / "ci" / "fixtures"
GOLD = ROOT / "ci" / "gold" / "retrieval.jsonl"
DOC = "palantir/docs/widgetry/ledger/overview.md"
RULES = "palantir/docs/widgetry/ledger/rules.md"
API = "palantir/docs/widgetry/api/v2/get-crate.md"
DUP = "palantir/docs/widgetry/ledger/dup.md"
NEWS = "anthropic/writing/news/widget-launch.md"
TALK = "youtube/demo/2026-02-05-abc123.md"
MANIFEST = "palantir/index/manifest.jsonl"
DIM = 768
PROBE = ("when does an automation mute itself after failing effects",
         "automation paused because it fired too many times",
         "priority order of ontology design principles",
         "how to test an ontology design with people before agents",
         "simulate ontology edits in an evaluation before applying them",
         "what happens when a project passes its compute budget",
         "prepend chunk context before embedding to improve retrieval",
         "run an action as the effect of an automation with parameters",
         "fallback when an automation effect fails",
         "which user identity does an automation execute as",
         "submission criteria that block an action from being applied",
         "release channels and constraints for rolling out a product version")


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def row(ident, question, path, lines, cls="documentation", source="a probe"):
    return {"id": ident, "question": question, "deciding": [{"path": path, "lines": list(lines)}],
            "class": cls, "from": source}


ROWS = [
    row("r-doc", "stamp written at the gate by whom", DOC, (9, 9)),
    row("r-blog", "what does the batch lane do to price", NEWS, (14, 16), "blog"),
    row("r-miss", "crate key chosen once never reused", RULES, (20, 21)),
    row("r-api", "which file holds the served json of a crate", API, (10, 10)),
    row("r-dup", "an identical copy of the ledger overview", DUP, (1, 3)),
    row("r-talk", "agents pausing and resuming without burning compute", TALK, (8, 8), "transcript"),
]


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ev = load("ref_eval_retrieval", ROOT / "tools" / "eval_retrieval.py")
        cls.build = load("ref_build_embeddings", ROOT / "tools" / "build_embeddings.py")

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = pathlib.Path(tmp.name)
        env = mock.patch.dict(os.environ, {"CORPUS_RELEASES": str(self.root / "releases")})
        env.start()
        self.addCleanup(env.stop)
        for tree in ("palantir", "anthropic"):
            shutil.copytree(FIXTURES / tree / "valid", self.root, dirs_exist_ok=True)
        self.write(DUP, "# Ledger overview\n\nThe same words as the overview.\nNothing else.\n")
        rec = {"path": DUP, "sha256": "0" * 64, "class": "documentation", "source": None, "copied": None,
               "title": None, "former": [], "same_as": DOC}
        with open(self.root / MANIFEST, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec) + "\n")
        self.write(TALK, "---\ntitle: Agent Demo\nchannel: DemoChan\nupload_date: \"2026-02-05\"\n---\n"
                         "# Agent Demo\n\n[00:00] Agents can pause and resume without burning compute.\n")
        self.gold = self.root / "gold.jsonl"
        self.write_gold(ROWS)

    def write(self, rel, text):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")

    def write_gold(self, rows):
        self.gold.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")

    def run_eval(self, *args, embed_fn=None, gold=True):
        argv = (["--gold", str(self.gold)] if gold else []) + list(args)
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = self.ev.main(argv, root=self.root, embed_fn=embed_fn)
        return code, out.getvalue(), err.getvalue()

    def lexical(self, *args):
        with mock.patch("socket.socket", side_effect=AssertionError("a socket was opened")), \
                mock.patch("socket.create_connection", side_effect=AssertionError("a connection was opened")):
            code, out, err = self.run_eval(*args)
        self.assertEqual(code, 0, err)
        return json.loads(out)

    def make_db(self):
        db = self.root / "scratch-vectors.sqlite"
        conn = self.build.init_db(db, model="gemini-embedding-001", dim=DIM, dtype="float16")

        def vec(weights):
            v = [0.0] * DIM
            for i, w in weights.items():
                v[i] = w
            n = math.sqrt(sum(x * x for x in v))
            return self.build.pack_vector([x / n for x in v], dim=DIM, dtype="float16")
        conn.executemany(
            "INSERT INTO chunks(path, root, start_line, end_line, heading, source_class, doc_date, sha256,"
            " preview, embedding) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [(DOC, "palantir", 1, 9, "Ledger overview", "documentation", "copied 2026-01-15", hashlib.sha256((self.root / DOC).read_bytes()).hexdigest(),
              "The stamp is written by the yard clerk.", vec({0: 1.0})),
             (TALK, "youtube", 6, 8, "Agent Demo", "transcript", "DemoChan, 2026-02-05", hashlib.sha256((self.root / TALK).read_bytes()).hexdigest(),
              "[00:00] Agents can pause and resume.", vec({2: 0.8, 3: 0.6}))])
        conn.commit()
        conn.close()
        return db


class Lexical(Base):
    def test_scores_hits_misses_and_what_the_offline_call_cannot_return(self):
        r = self.lexical()
        self.assertEqual(r["mode"], "lexical")
        self.assertIsNone(r["vector_db"])
        self.assertEqual((r["n"], r["searched"]), (6, 4))
        self.assertEqual(r["hit_at"], {"3": 0.667, "5": 0.667, "10": 0.667})
        self.assertEqual(r["misses"], ["r-miss"])
        # youtube/ is searched by the offline call; a same_as copy and an API body are not
        self.assertEqual(r["unsearched"], ["r-api", "r-dup"])
        self.assertEqual(r["by_class"]["documentation"], {"n": 2, "hit_at": {"3": 0.5, "5": 0.5, "10": 0.5}})
        self.assertEqual(r["by_class"]["blog"], {"n": 1, "hit_at": {"3": 1.0, "5": 1.0, "10": 1.0}})
        self.assertEqual(r["by_class"]["transcript"], {"n": 1, "hit_at": {"3": 1.0, "5": 1.0, "10": 1.0}})
        self.assertIsInstance(r["median_seconds"], float)

    def test_the_output_is_one_object_with_sorted_keys_and_out_writes_the_same_text(self):
        out_file = self.root / "score.json"
        code, out, err = self.run_eval("--out", str(out_file))
        self.assertEqual(code, 0, err)
        self.assertEqual(out_file.read_text(encoding="utf-8"), out)
        self.assertEqual(list(json.loads(out)), sorted(json.loads(out)))
        self.assertEqual(out, json.dumps(json.loads(out), sort_keys=True, ensure_ascii=False, indent=2) + "\n")

    def test_lexical_default_call_is_one_call_without_root_of_the_question_words_minus_the_stop_list(self):
        calls = []
        real = self.ev.load_find()
        real_main = real.main

        def spy(argv, root=None, embed_fn=None, releases=None):
            calls.append(list(argv))
            return real_main(argv, root=root, embed_fn=embed_fn, releases=releases)
        real.main = spy
        with mock.patch.object(self.ev, "load_find", lambda: real):
            self.write_gold([ROWS[0]])
            code, _, err = self.run_eval()
        self.assertEqual(code, 0, err)
        # one call a question, no --root: one ranking over every root of the offline call
        self.assertEqual(calls, [["stamp", "written", "gate", "--rows-only", "--max", "10"]])

    def test_the_stop_list_and_the_words(self):
        self.assertEqual(self.ev.arguments("When does the Automation mute ITSELF after 3 failing-effects?"),
                         ["automation", "mute", "itself", "3", "failing", "effects"])
        self.assertEqual(self.ev.words("Ünï-code, v2.0"), ["n", "code", "v2", "0"])

    def test_the_median_is_of_the_seconds_of_the_searched_rows(self):
        ticks = iter([0, 1, 10, 13, 20, 22, 30, 34])
        with mock.patch.object(self.ev, "time", types.SimpleNamespace(perf_counter=lambda: next(ticks))):
            r = self.lexical()
        self.assertEqual(r["median_seconds"], 2.5)

    def test_max_cuts_the_returned_list(self):
        self.write_gold([row("r-late", "crate key chosen once never reused", RULES, (3, 3))])
        self.assertEqual(self.lexical("--max", "1")["hit_at"], {"3": 0.0, "5": 0.0, "10": 0.0})
        self.assertEqual(self.lexical("--max", "1")["misses"], ["r-late"])

    def test_authority_order_and_release_selection(self):
        releases = self.root / "other-releases"
        ident = "1234567890abcdef"
        directory = releases / ident
        directory.mkdir(parents=True)
        manifest = {"schema": 1, "release_id": ident, "corpus_commit": "a" * 40,
                    "sums_sha256": "b" * 64, "index": {"file": "index.sqlite", "bytes": 0, "sha256": "c" * 64},
                    "recipe": {"model": "x", "dim": 1, "dtype": "float32", "index_schema": 1, "builder_sha256": "d" * 64},
                    "counts": {"files": 0, "chunks": 0, "by_root": {}, "by_class": {}},
                    "coverage": {"stale": [], "unindexed": []}, "eval": None, "parent": None,
                    "built_at": "2026-01-01T00:00:00Z", "withdrawn": []}
        (directory / "manifest.json").write_text(json.dumps(manifest))
        (releases / "current.json").write_text(json.dumps({"release_id": ident, "previous": None,
            "switched_at": "2026-01-01T00:00:00Z", "not_after": None}))
        db = self.make_db()
        shutil.copyfile(db, directory / "index.sqlite")
        self.write_gold([ROWS[0]])
        code, out, err = self.run_eval("--mode", "hybrid", "--releases", str(releases),
                                       embed_fn=lambda _q: [1.0] + [0.0] * (DIM - 1))
        self.assertEqual(code, 0, err)
        result = json.loads(out)
        self.assertEqual(result["release"], ident)
        self.assertEqual(result["vector_db"], str(directory / "index.sqlite"))
        (releases / "current.json").write_text("invalid")
        code, out, err = self.run_eval("--mode", "hybrid", "--releases", str(releases), "--vector-db", str(db),
                                       embed_fn=lambda _q: [1.0] + [0.0] * (DIM - 1))
        self.assertEqual(code, 0, err)
        self.assertIsNone(json.loads(out)["release"])
        find = self.ev.load_find()
        rows = self.ev.read_gold(self.root, self.gold)
        with mock.patch.object(self.ev, "search", return_value=[(TALK, 8, 8), (DOC, 9, 9)]):
            result = self.ev.evaluate(find, rows, "lexical", 10, None, self.root, None, releases)
        self.assertEqual(result["authority"], {"rows": 1, "transcript_first": 1})
        with mock.patch.object(self.ev, "search", return_value=[(DOC, 9, 9), (TALK, 8, 8)]):
            result = self.ev.evaluate(find, rows, "lexical", 10, None, self.root, None, releases)
        self.assertEqual(result["authority"]["transcript_first"], 0)

    def test_strata_authority_and_sealed_counts(self):
        a, b = dict(ROWS[0], stratum="first_proof"), dict(ROWS[5], stratum="slide")
        self.write_gold([a, b, ROWS[2]])
        result = self.lexical("--sealed")
        self.assertEqual(result["by_stratum"]["first_proof"]["n"], 1)
        self.assertEqual(result["by_stratum"]["slide"]["n"], 1)
        self.assertEqual(result["authority"], {"rows": 2, "transcript_first": 2})
        self.assertEqual((result["misses"], result["unsearched"]), (1, 0))
        self.assertEqual(result["gold_sha256"], hashlib.sha256(self.gold.read_bytes()).hexdigest())
        self.assertIsNone(result["release"])

    def test_expired_release_exits_4_before_scoring(self):
        releases, ident = self.root / "expired-releases", "fedcba9876543210"
        d = releases / ident
        d.mkdir(parents=True)
        m = {"schema": 1, "release_id": ident, "corpus_commit": "a" * 40, "sums_sha256": "b" * 64,
             "index": {"file": "index.sqlite", "bytes": 0, "sha256": "c" * 64},
             "recipe": {"model": "x", "dim": 1, "dtype": "float32", "index_schema": 1, "builder_sha256": "d" * 64},
             "counts": {"files": 0, "chunks": 0, "by_root": {}, "by_class": {}},
             "coverage": {"stale": [], "unindexed": []}, "eval": None, "parent": None,
             "built_at": "2020-01-01T00:00:00Z", "withdrawn": []}
        (d / "manifest.json").write_text(json.dumps(m), encoding="utf-8")
        (releases / "current.json").write_text(json.dumps(
            {"release_id": ident, "previous": None, "switched_at": "2020-01-01T00:00:00Z",
             "not_after": "2020-02-01T00:00:00Z"}), encoding="utf-8")
        with mock.patch.object(self.ev, "search", side_effect=AssertionError("scored after expiry")):
            code, out, err = self.run_eval("--releases", str(releases))
        self.assertEqual((code, out), (4, ""))
        self.assertIn("release_expired", err)
        self.assertIn("2020-02-01T00:00:00Z", err)

    def test_identifier_exception_and_invalid_stratum(self):
        item = row("exact", "who says each row carries a crate key", DOC, (3, 4))
        item["stratum"] = "identifier"
        self.write_gold([item])
        self.assertEqual(self.run_eval()[0], 0)
        item["stratum"] = "unknown"
        self.write_gold([item])
        self.assertEqual(self.run_eval()[0], 2)

    def test_a_vector_db_without_hybrid_is_refused(self):
        code, out, err = self.run_eval("--vector-db", "x.sqlite")
        self.assertEqual((code, out), (2, ""))
        self.assertIn("--vector-db", err)

    def test_the_api_body_cut_decides_unsearched(self):
        self.write_gold([row("above", "an endpoint returning a single crate", API, (8, 8)),
                         row("below", "which file holds the served json of a crate", API, (10, 10))])
        r = self.lexical()
        self.assertEqual((r["searched"], r["unsearched"]), (1, ["below"]))
        self.assertEqual(r["by_class"]["documentation"]["n"], 1)


class Scoring(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ev = load("ref_eval_retrieval", ROOT / "tools" / "eval_retrieval.py")

    def test_a_hit_shares_at_least_one_line_in_the_same_file(self):
        r = {"deciding": [{"path": "a.md", "lines": [10, 20]}]}
        self.assertEqual(self.ev.first_hit([("b.md", 10, 20), ("a.md", 1, 9), ("a.md", 20, 30)], r), 3)
        self.assertEqual(self.ev.first_hit([("a.md", 1, 9), ("a.md", 21, 30), ("b.md", 10, 20)], r), None)
        self.assertEqual(self.ev.first_hit([("a.md", 12, 14)], r), 1)
        self.assertEqual(self.ev.first_hit([("a.md", 1, 10)], r), 1)

    def test_fractions_at_three_five_and_ten(self):
        self.assertEqual(self.ev.fractions([1, 4, 9, None]), {"3": 0.25, "5": 0.5, "10": 0.75})
        self.assertEqual(self.ev.fractions([1, 2, 12]), {"3": 0.667, "5": 0.667, "10": 0.667})
        self.assertEqual(self.ev.fractions([]), {"3": None, "5": None, "10": None})

    def test_the_shared_run_of_four_words(self):
        text = "The stamp is written by the yard clerk"
        self.assertEqual(self.ev.shared_run("who says the stamp is written", text), "the stamp is written")
        self.assertIsNone(self.ev.shared_run("the stamp was written by", text))
        self.assertIsNone(self.ev.shared_run("stamp is written", text))


class BadGold(Base):
    def refused(self, bad, *needles):
        self.write_gold([bad])
        code, out, err = self.run_eval()
        self.assertEqual((code, out), (2, ""))
        for n in needles:
            self.assertIn(n, err)

    def test_a_path_that_does_not_exist(self):
        self.refused(row("r-x", "stamp gate", "palantir/docs/none.md", (1, 2)), "r-x", "palantir/docs/none.md")

    def test_lines_outside_the_file(self):
        self.refused(row("r-x", "stamp gate", DOC, (5, 99)), "r-x", "outside the file")
        self.refused(row("r-x", "stamp gate", DOC, (0, 2)), "r-x", "outside the file")

    def test_a_run_of_four_words_shared_with_the_deciding_lines(self):
        self.refused(row("r-x", "who says each row carries a crate key", DOC, (3, 4)), "r-x", "each row carries a")

    def test_a_row_under_youtube_is_a_transcript(self):
        self.refused(row("r-x", "agents pausing", TALK, (8, 8), "documentation"), "r-x", "transcript")

    def test_a_question_of_stop_words_only(self):
        self.refused(row("r-x", "what is it of the", DOC, (3, 4)), "r-x", "stop list")

    def test_keys_class_and_id(self):
        bad = row("r-x", "stamp gate", DOC, (3, 4))
        del bad["from"]
        self.refused(bad, "r-x", "keys")
        self.refused(row("r-x", "stamp gate", DOC, (3, 4), "essay"), "r-x", "class")
        self.write_gold([ROWS[0], ROWS[0]])
        self.assertEqual(self.run_eval()[0], 2)

    def test_a_path_that_leaves_the_tree(self):
        self.refused(row("r-x", "stamp gate", "../outside.md", (1, 1)), "r-x", "leaves the tree")


class Errors(Base):
    def stub_find(self, text, code=0):
        real = self.ev.load_find()
        real.main = lambda argv, root=None, embed_fn=None, releases=None: (print(text, end=""), code)[1]
        return mock.patch.object(self.ev, "load_find", lambda: real)

    def test_a_returned_range_that_does_not_resolve_is_an_error_naming_it(self):
        self.write_gold([ROWS[0]])
        for line, reason in (("palantir/docs/none.md:1-3 · 5 lines · documentation · x · y\n", "no such file"),
                             (DOC + ":2-99 · 9 lines · documentation · x · y\n", "outside the file")):
            with self.stub_find(line):
                code, out, err = self.run_eval()
            self.assertEqual((code, out), (2, ""))
            self.assertIn(line.split(" ")[0], err)
            self.assertIn("r-doc", err)
            self.assertIn(reason, err)

    def test_a_call_that_ends_in_an_error_is_never_a_miss(self):
        self.write_gold([ROWS[0]])
        with self.stub_find("", 2):
            code, out, err = self.run_eval()
        self.assertEqual((code, out), (2, ""))
        self.assertIn("r-doc", err)
        self.assertIn("stamp written at the gate by whom", err)

    def test_sealed_failures_disclose_only_line_numbers(self):
        secret = row("private-id", "stamp written at the gate by whom", DOC, (9, 9))
        self.write_gold([secret])
        for response, code in (("", 2), ("palantir/docs/none.md:1-3 · 5 lines · x · y\n", 0)):
            with self.stub_find(response, code):
                status, out, err = self.run_eval("--sealed")
            self.assertEqual((status, out), (2, ""))
            self.assertIn("line 1", err)
            self.assertNotIn(secret["id"], err)
            for word in secret["question"].split():
                self.assertNotIn(word, err.lower().split())
        secret["deciding"][0]["path"] = "private-path"
        self.write_gold([secret])
        status, _, err = self.run_eval("--sealed")
        self.assertEqual(status, 2)
        self.assertIn("line 1", err)
        self.assertNotIn("private-path", err)

    def test_a_missing_vector_database_names_the_question(self):
        self.write_gold([ROWS[0]])
        code, out, err = self.run_eval("--mode", "hybrid", "--vector-db", str(self.root / "none.sqlite"),
                                       embed_fn=lambda _q: [1.0] + [0.0] * (DIM - 1))
        self.assertEqual((code, out), (2, ""))
        self.assertIn("vector DB not found", err)
        self.assertIn("r-doc", err)

    def test_an_exception_of_the_embedder_names_the_question(self):
        self.write_gold([ROWS[0]])

        def boom(_q):
            raise OSError("network is down")
        code, out, err = self.run_eval("--mode", "hybrid", "--vector-db", str(self.make_db()), embed_fn=boom)
        self.assertEqual((code, out), (2, ""))
        self.assertIn("r-doc", err)
        self.assertIn("network is down", err)

    def test_a_missing_gold_file_and_a_bad_argument(self):
        self.assertEqual(self.run_eval("--gold", str(self.root / "none.jsonl"), gold=False)[0], 2)
        self.assertEqual(self.run_eval("--mode", "semantic")[0], 2)
        self.assertEqual(self.run_eval("--max", "0")[0], 2)
        self.assertEqual(self.run_eval("--nonsense")[0], 2)

    def test_scan_mode_calls_find_with_scan_as_lexical_calls_it_and_both_score_one_release(self):
        calls, outputs = [], []
        real = self.ev.load_find()
        real_main = real.main

        def spy(argv, root=None, embed_fn=None, releases=None):
            calls.append(list(argv))
            buf = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
            with contextlib.redirect_stdout(buf):
                code = real_main(argv, root=root, embed_fn=embed_fn, releases=releases)
            buf.flush()
            outputs.append(buf.buffer.getvalue().decode("utf-8"))
            sys.stdout.buffer.write(buf.buffer.getvalue())  # the harness reads what find printed
            sys.stdout.flush()
            return code
        real.main = spy
        # a served release whose recipe holds context and whose index holds chunk_fts (specs/corpus.md R41)
        releases, ident = self.root / "releases", "0123456789abcdef"
        (releases / ident).mkdir(parents=True)
        fts = load("ref_build_fts", ROOT / "tools" / "build_fts.py")
        db = sqlite3.connect(releases / ident / "index.sqlite")
        db.execute(fts.CREATE)
        db.execute("INSERT INTO chunk_fts VALUES (?,?,?,?,?,?,?,?,?,?)",
                   (DOC, 7, 9, hashlib.sha256((self.root / DOC).read_bytes()).hexdigest(), "documentation", "x",
                    "Ledger overview › Fields", "The stamp is written by the yard clerk at the gate.", "", ""))
        db.commit()
        db.close()
        manifest = {"schema": 1, "release_id": ident, "corpus_commit": "a" * 40, "sums_sha256": "b" * 64,
                    "index": {"file": "index.sqlite", "bytes": 0, "sha256": "c" * 64},
                    "recipe": {"model": "x", "dim": 1, "dtype": "float32", "index_schema": 1, "builder_sha256": "d" * 64,
                               "context": {"model": "m", "prompt_version": "p", "rows": 1, "context_rows": 0}},
                    "counts": {"files": 0, "chunks": 0, "by_root": {}, "by_class": {}},
                    "coverage": {"stale": [], "unindexed": []}, "eval": None, "parent": None,
                    "built_at": "2026-01-01T00:00:00Z", "withdrawn": []}
        (releases / ident / "manifest.json").write_text(json.dumps(manifest))
        (releases / "current.json").write_text(json.dumps({"release_id": ident, "previous": None,
                                                           "switched_at": "2026-01-01T00:00:00Z", "not_after": None}))
        self.write_gold([ROWS[0]])
        got = {}
        with mock.patch.object(self.ev, "load_find", lambda: real):
            for mode in ("lexical", "scan"):
                code, out, err = self.run_eval("--mode", mode, "--releases", str(releases))
                self.assertEqual(code, 0, err)
                got[mode] = json.loads(out)
        self.assertEqual(calls, [["stamp", "written", "gate", "--rows-only", "--max", "10"],
                                 ["stamp", "written", "gate", "--scan", "--max", "10"]])
        self.assertEqual([o.splitlines()[2] for o in outputs], ["search: fts", "search: scan"])
        for mode, r in got.items():
            self.assertEqual((r["mode"], r["vector_db"], r["release"], r["searched"]), (mode, None, ident, 1))
            self.assertEqual(r["hit_at"]["3"], 1.0)


class Hybrid(Base):
    def test_without_a_credential_it_is_refused_and_never_runs_offline(self):
        home = self.root / "home"
        home.mkdir()
        with mock.patch.dict(os.environ, {"HOME": str(home), "GOOGLE_APPLICATION_CREDENTIALS": ""}), \
                mock.patch.object(self.ev, "ADC_ROOT", self.root / "none.json"), \
                mock.patch.object(self.ev, "load_find", side_effect=AssertionError("find was loaded")):
            code, out, err = self.run_eval("--mode", "hybrid")
        self.assertEqual((code, out), (3, ""))
        self.assertIn("no_credential", err)

    def test_a_credential_is_a_file_and_gcloud_on_path(self):
        home = self.root / "home"
        adc = home / ".config" / "gcloud"
        adc.mkdir(parents=True)
        with mock.patch.dict(os.environ, {"HOME": str(home), "GOOGLE_APPLICATION_CREDENTIALS": ""}), \
                mock.patch.object(self.ev, "ADC_ROOT", self.root / "none.json"):
            with mock.patch.object(self.ev.shutil, "which", return_value="/usr/bin/gcloud"):
                self.assertFalse(self.ev.credential_present())
                (adc / "application_default_credentials.json").write_text("{}", encoding="utf-8")
                self.assertTrue(self.ev.credential_present())
            with mock.patch.object(self.ev.shutil, "which", return_value=None):
                self.assertFalse(self.ev.credential_present())
        root_adc = self.root / "root-adc.json"
        root_adc.write_text("{}", encoding="utf-8")
        with mock.patch.dict(os.environ, {"HOME": str(self.root / "elsewhere")}), \
                mock.patch.object(self.ev, "ADC_ROOT", root_adc), \
                mock.patch.object(self.ev.shutil, "which", return_value="/usr/bin/gcloud"):
            self.assertTrue(self.ev.credential_present())

    def test_the_scored_call_passes_the_vector_database_unchanged_and_reports_it(self):
        db = self.make_db()
        calls = []
        real = self.ev.load_find()
        real_main = real.main

        def spy(argv, root=None, embed_fn=None, releases=None):
            calls.append(list(argv))
            return real_main(argv, root=root, embed_fn=embed_fn, releases=releases)
        real.main = spy
        self.write_gold([ROWS[0], ROWS[5]])
        with mock.patch.object(self.ev, "load_find", lambda: real), \
                mock.patch("socket.socket", side_effect=AssertionError("a socket was opened")):
            code, out, err = self.run_eval("--mode", "hybrid", "--vector-db", str(db), "--max", "7",
                                           embed_fn=lambda _q: [0.0, 0.0, 0.0, 1.0] + [0.0] * (DIM - 4))
        self.assertEqual(code, 0, err)
        self.assertEqual(calls[0], ["stamp", "written", "gate", "--hybrid", "--max", "7",
                                    "--vector-db", str(db)])
        self.assertEqual(len(calls), 2)
        r = json.loads(out)
        self.assertEqual((r["mode"], r["vector_db"], r["n"], r["searched"]), ("hybrid", str(db), 2, 2))
        self.assertEqual(r["unsearched"], [])
        self.assertEqual(r["misses"], [])
        self.assertEqual(r["hit_at"], {"3": 1.0, "5": 1.0, "10": 1.0})

    def test_transcript_rows_are_scored_apart_and_stay_out_of_the_top_level(self):
        db = self.make_db()
        self.write_gold([ROWS[0], row("r-lost", "stamp written at the gate by whom", TALK, (1, 2), "transcript"),
                         ROWS[5]])
        code, out, err = self.run_eval("--mode", "hybrid", "--vector-db", str(db),
                                       embed_fn=lambda _q: [0.0, 0.0, 0.0, 1.0] + [0.0] * (DIM - 4))
        self.assertEqual(code, 0, err)
        r = json.loads(out)
        self.assertEqual(r["by_class"]["transcript"]["n"], 2)
        self.assertEqual(r["by_class"]["transcript"]["hit_at"]["10"], 0.5)
        self.assertEqual(r["by_class"]["documentation"]["n"], 1)
        self.assertEqual(r["hit_at"], {"3": 1.0, "5": 1.0, "10": 1.0})
        self.assertEqual(r["misses"], [])

    def test_hybrid_pg_requires_credentials_and_forwards_pg_flags(self):
        home = self.root / "home-pg"
        home.mkdir()
        with mock.patch.dict(os.environ, {"HOME": str(home), "GOOGLE_APPLICATION_CREDENTIALS": ""}), \
                mock.patch.object(self.ev, "ADC_ROOT", self.root / "none.json"), \
                mock.patch.object(self.ev, "load_find", side_effect=AssertionError("find was loaded")):
            code, out, err = self.run_eval("--mode", "hybrid-pg")
        self.assertEqual((code, out), (3, ""))
        self.assertIn("no_credential", err)

        # --pg-container and --pg-db are refused outside --mode hybrid-pg
        code, out, err = self.run_eval("--mode", "lexical", "--pg-db", "corpus")
        self.assertEqual((code, out), (2, ""))
        self.assertIn("--pg-db", err)

        calls = []
        real = self.ev.load_find()

        def spy(argv, root=None, embed_fn=None, releases=None):
            calls.append(list(argv))
            print(f"{DOC}:7-9 · 9 lines · documentation · copied 2026-01-15 · Ledger overview\n")
            return 0

        real.main = spy
        self.write_gold([ROWS[0]])
        with mock.patch.object(self.ev, "load_find", lambda: real):
            code, out, err = self.run_eval(
                "--mode", "hybrid-pg", "--pg-container", "pg-box", "--pg-db", "corpus_x", "--max", "6",
                embed_fn=lambda _q: [1.0] + [0.0] * (DIM - 1),
            )
        self.assertEqual(code, 0, err)
        self.assertEqual(calls, [[
            "stamp", "written", "gate", "--hybrid", "--vector-backend", "pg",
            "--max", "6", "--pg-container", "pg-box", "--pg-db", "corpus_x",
        ]])
        r = json.loads(out)
        self.assertEqual((r["mode"], r["vector_db"]), ("hybrid-pg", "pg:corpus_x"))
        self.assertEqual(r["hit_at"]["3"], 1.0)


class RealGold(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ev = load("ref_eval_retrieval", ROOT / "tools" / "eval_retrieval.py")
        cls.rows = cls.ev.read_gold(ROOT, GOLD)

    def test_at_least_thirty_rows_and_five_of_each_class(self):
        self.assertGreaterEqual(len(self.rows), 30)
        for c in self.ev.CLASSES:
            self.assertGreaterEqual(sum(1 for r in self.rows if r["class"] == c), 5, c)

    def test_every_range_resolves_and_no_question_shares_four_words_with_its_lines(self):
        for r in self.rows:
            for d in r["deciding"]:
                data, why = self.ev.resolve(ROOT, d["path"], *d["lines"])
                self.assertIsNone(why, (r["id"], d))
                if r.get("stratum") != "identifier":
                    self.assertIsNone(self.ev.shared_run(r["question"], self.ev.lines_text(data, *d["lines"])), r["id"])

    def test_stratum_minima(self):
        self.assertGreaterEqual(len(self.rows), 60)
        for name, count in (("first_proof", 10), ("identifier", 8), ("stale", 8), ("conflict", 8)):
            self.assertGreaterEqual(sum(r.get("stratum") == name for r in self.rows), count)

    def test_first_proof_ranges_contain_text(self):
        for r in self.rows:
            if r.get("stratum") == "first_proof":
                for d in r["deciding"]:
                    data, why = self.ev.resolve(ROOT, d["path"], *d["lines"])
                    self.assertIsNone(why, r["id"])
                    self.assertTrue(self.ev.lines_text(data, *d["lines"]).strip(), r["id"])

    def test_the_probe_questions_are_in_the_set(self):
        questions = {r["question"] for r in self.rows}
        for q in PROBE:
            self.assertIn(q, questions)

    def test_transcripts_lie_under_youtube_and_the_others_do_not(self):
        for r in self.rows:
            under = all(d["path"].startswith("youtube/") for d in r["deciding"])
            self.assertEqual(r["class"] == "transcript", under, r["id"])

    def test_the_offline_call_can_return_every_row_transcripts_included(self):
        find = self.ev.load_find()
        ids = self.ev.searchable(find, "lexical", ROOT, self.rows)
        self.assertEqual({r["id"] for r in self.rows if r["id"] not in ids}, set())


if __name__ == "__main__":
    unittest.main()
