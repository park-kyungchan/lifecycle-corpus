"""One-call search behavior of tools/find.py (specs/corpus.md R29, R38, R41)."""
import contextlib
import hashlib
import importlib.util
import io
import json
import pathlib
import re
import sqlite3
import subprocess
import tempfile
import unittest
from unittest import mock

TOOL = pathlib.Path(__file__).resolve().parent.parent / "tools" / "find.py"
_spec = importlib.util.spec_from_file_location("find_one_call", TOOL)
find = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(find)
NOTE = "as quoted; searched its words instead\n"
HIT_RE = re.compile(r"^\S+:\d+-\d+ · \d+ lines · ")


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = pathlib.Path(tmp.name)
        self.releases = self.root / "releases"

    def write(self, rel, text):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")

    def call(self, *argv):
        out = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
        err = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = find.main(list(argv), root=self.root, releases=self.releases)
        out.flush()
        return code, out.buffer.getvalue().decode("utf-8"), err.getvalue()


class PhraseFallback(Base):
    def setUp(self):
        super().setUp()
        self.write("docs/area/a.md", "# Rules\n\nSubmission criteria are checked before an action is applied.\n")

    def test_quoted_question_falls_back_to_its_words(self):
        code, text, err = self.call("how do submission criteria work")
        self.assertEqual((code, err), (0, ""))
        self.assertTrue(text.startswith('no section holds "how do submission criteria work" ' + NOTE), text)
        self.assertIn("docs/area/a.md:1-3 · 3 lines · docs", text)

    def test_held_phrase_stays_a_phrase_and_separate_words_get_no_note(self):
        code, text, _ = self.call("submission criteria")
        self.assertEqual(code, 0)
        self.assertNotIn(NOTE, text)
        code2, text2, _ = self.call("submission", "criteria")
        self.assertEqual(code2, 0)
        self.assertNotIn(NOTE, text2)

    def test_missing_words_and_all_stopwords_exit_1(self):
        code, text, _ = self.call("zebra quagga")
        self.assertEqual(code, 1)
        self.assertIn("no hits for zebra quagga", text)
        code2, text2, _ = self.call("the of")
        self.assertEqual(code2, 1)
        self.assertNotIn(NOTE, text2)

    def test_missing_phrase_beside_matching_term_does_not_fall_back(self):
        code, text, _ = self.call("nonexistent phrase", "submission")
        self.assertEqual(code, 0)
        self.assertNotIn(NOTE, text)


class OneCallOutput(Base):
    def test_three_full_hits_then_five_one_line_and_rows_flag(self):
        for k in range(10):
            self.write(f"docs/d{k}.md", f"# Doc {k}\n\nAlpha line one for doc {k}.\nAlpha line two.\n")
        code, text, err = self.call("alpha")
        self.assertEqual((code, err), (0, ""))
        lines = text.splitlines()
        hit_idx = [i for i, ln in enumerate(lines) if HIT_RE.match(ln)]
        self.assertEqual(len(hit_idx), 8, text)
        # First 3 hits include their numbered lines; next 5 are strictly one line each
        for pos in range(3):
            self.assertIn(f"  1: # Doc {pos}", lines)
            self.assertIn(f"  3: Alpha line one for doc {pos}.", lines)
            self.assertIn(f"  4: Alpha line two.", lines)
        for pos in range(3, 7):
            self.assertEqual(hit_idx[pos + 1] - hit_idx[pos], 1, lines[hit_idx[pos]:hit_idx[pos + 1] + 1])
        self.assertIn("... 2 more hits not shown", text)
        self.assertNotIn("answer checklist:", text)
        self.assertNotIn("registry:", text)
        # --rows restores the old compact list (10 hits, 1 matching line each, qualifiers checklist)
        code_r, text_r, _ = self.call("--rows", "alpha")
        self.assertEqual(code_r, 0)
        self.assertEqual(sum(1 for ln in text_r.splitlines() if HIT_RE.match(ln)), 10)
        self.assertIn("answer checklist:", text_r)

    def test_line_numbers_match_sed_with_non_lf_line_breaks(self):
        rel = "docs/breaks.md"
        # U+2028 and form feed inside line 3 must NOT shift line numbers (LF-only, like sed -n)
        self.write(rel, "# Breaks\n\nline3\u2028still3\fstill3 alpha\nline4\n")
        code, text, _ = self.call("alpha")
        self.assertEqual(code, 0)
        sed_out = subprocess.run(["sed", "-n", "1,4p", str(self.root / rel)],
                                 capture_output=True, text=True, check=True).stdout.split("\n")
        for n in range(1, 5):
            self.assertIn(f"  {n}: {sed_out[n - 1]}", text)

    def test_range_over_60_lines_prints_first_60_and_remaining_count(self):
        rel = "docs/long.md"
        body = "\n".join(f"line {k} nebula" for k in range(1, 76)) + "\n"
        self.write(rel, body)
        ident = "0123456789abcdef"
        d = self.releases / ident
        d.mkdir(parents=True)
        sha = hashlib.sha256((self.root / rel).read_bytes()).hexdigest()
        db = sqlite3.connect(d / "index.sqlite")
        db.execute("CREATE VIRTUAL TABLE chunk_fts USING fts5(path UNINDEXED, start_line UNINDEXED,"
                   " end_line UNINDEXED, sha256 UNINDEXED, source_class UNINDEXED, doc_date UNINDEXED,"
                   " heading, body, context, questions, tokenize='unicode61 remove_diacritics 2')")
        db.execute("INSERT INTO chunk_fts VALUES (?,?,?,?,?,?,?,?,?,?)",
                   (rel, 1, 75, sha, "docs", "undated", "Long", body, "", ""))
        db.commit()
        db.close()
        m = {"schema": 1, "release_id": ident, "corpus_commit": "a" * 40, "sums_sha256": "b" * 64,
             "index": {"file": "index.sqlite", "bytes": 0, "sha256": "c" * 64},
             "recipe": {"model": "m", "dim": 1, "dtype": "float32", "index_schema": 1, "builder_sha256": "d" * 64,
                        "context": {"model": "m", "prompt_version": "p1", "rows": 1, "context_rows": 1}},
             "counts": {"files": 1, "chunks": 1, "by_root": {}, "by_class": {}},
             "coverage": {"stale": [], "unindexed": []}, "eval": None, "parent": None,
             "built_at": "2026-01-01T00:00:00Z", "withdrawn": []}
        (d / "manifest.json").write_text(json.dumps(m), encoding="utf-8")
        (self.releases / "current.json").write_text(json.dumps(
            {"release_id": ident, "previous": None, "switched_at": "2026-01-01T00:00:00Z", "not_after": None}),
            encoding="utf-8")
        code, text, err = self.call("nebula")
        self.assertEqual((code, err), (0, ""))
        self.assertIn("  60: line 60 nebula", text)
        self.assertNotIn("  61: line 61 nebula", text)
        self.assertIn(f"  ... 15 more lines ({rel}:61-75)", text)

    def test_byte_bound_drops_text_after_first_hit_first(self):
        big = "omega " + "w" * 11000 + "\n"
        for k in range(3):
            self.write(f"docs/b{k}.md", f"# Big {k}\n\n{big}")
        code, text, err = self.call("omega")
        self.assertEqual((code, err), (0, ""))
        self.assertLessEqual(len(text.encode("utf-8")), find.LIMIT)
        self.assertIn("  1: # Big 0", text)
        self.assertNotIn("  1: # Big 1", text)
        self.assertNotIn("  1: # Big 2", text)
        self.assertIn("docs/b1.md:", text)
        self.assertIn("docs/b2.md:", text)
        self.assertIn("... text omitted for hits 2, 3 to fit 20480 bytes", text)

    def test_notes_and_checklist_only_for_shown_hits(self):
        self.write("palantir/docs/p/a.md", "# A\n\nTarget word quasar.\n")
        self.write("palantir/docs/p/b.md", "# B\n\nOther word pulsar.\n")
        self.write("palantir/index/manifest.jsonl", "".join(json.dumps(r) + "\n" for r in [
            {"path": "palantir/docs/p/a.md", "sha256": "0" * 64, "class": "documentation",
             "source": None, "copied": "2026-01-01", "title": "A", "former": []},
            {"path": "palantir/docs/p/b.md", "sha256": "0" * 64, "class": "documentation",
             "source": None, "copied": "2026-01-01", "title": "B", "former": []},
        ]))
        self.write("palantir/index/conflicts.jsonl", json.dumps({
            "id": "why.unshown", "fact": "Quasar fact on unshown page.", "current": "v2", "why": "newer",
            "values": [{"value": "v1", "path": "palantir/docs/p/b.md", "lines": [3, 3],
                        "date": "2026-01-01", "class": "documentation"},
                       {"value": "v2", "path": "palantir/docs/p/b.md", "lines": [3, 3],
                        "date": "2026-02-01", "class": "documentation"}],
            "basis": [],
        }) + "\n")
        code, text, _ = self.call("quasar")
        self.assertEqual(code, 0)
        self.assertNotIn("why.unshown", text)
        self.assertNotIn("answer checklist:", text)
        code2, text2, _ = self.call("--rows", "quasar")
        self.assertEqual(code2, 0)
        self.assertIn("registry:", text2)
        self.assertIn("why.unshown", text2)


class ExpiredRelease(Base):
    def setUp(self):
        super().setUp()
        self.write("docs/a.md", "# Alpha\n\nLive file holds zenith.\n")
        ident = "abcdef0123456789"
        d = self.releases / ident
        d.mkdir(parents=True)
        db = sqlite3.connect(d / "index.sqlite")
        db.execute("CREATE VIRTUAL TABLE chunk_fts USING fts5(path UNINDEXED, start_line UNINDEXED,"
                   " end_line UNINDEXED, sha256 UNINDEXED, source_class UNINDEXED, doc_date UNINDEXED,"
                   " heading, body, context, questions, tokenize='unicode61 remove_diacritics 2')")
        db.execute("INSERT INTO chunk_fts VALUES (?,?,?,?,?,?,?,?,?,?)",
                   ("docs/a.md", 1, 3, "f" * 64, "docs", "undated", "Alpha", "stale", "onlyinfts", ""))
        db.commit()
        db.close()
        m = {"schema": 1, "release_id": ident, "corpus_commit": "a" * 40, "sums_sha256": "b" * 64,
             "index": {"file": "index.sqlite", "bytes": 0, "sha256": "c" * 64},
             "recipe": {"model": "m", "dim": 1, "dtype": "float32", "index_schema": 1, "builder_sha256": "d" * 64,
                        "context": {"model": "m", "prompt_version": "p1", "rows": 1, "context_rows": 1}},
             "counts": {"files": 1, "chunks": 1, "by_root": {}, "by_class": {}},
             "coverage": {"stale": [], "unindexed": []}, "eval": None, "parent": None,
             "built_at": "2020-01-01T00:00:00Z", "withdrawn": []}
        (d / "manifest.json").write_text(json.dumps(m), encoding="utf-8")
        (self.releases / "current.json").write_text(json.dumps(
            {"release_id": ident, "previous": None, "switched_at": "2020-01-01T00:00:00Z",
             "not_after": "2020-02-01T00:00:00Z"}), encoding="utf-8")

    def test_expired_release_scans_and_says_so_on_first_line(self):
        for args in (("zenith",), ("--scan", "zenith"), ("--hybrid", "zenith")):
            with self.subTest(args):
                code, text, err = self.call(*args)
                self.assertEqual((code, err), (0, ""))
                first = text.splitlines()[0]
                self.assertIn("ranking by scan", first)
                self.assertIn("expired 2020-02-01T00:00:00Z", first)
                self.assertIn("\nsearch: scan\n", text)
                self.assertIn("docs/a.md:1-3", text)
        code, text, _ = self.call("onlyinfts")
        self.assertEqual(code, 1)
        self.assertIn("ranking by scan", text.splitlines()[0])


class EvidenceRootsAndReadError(Base):
    def test_github_and_philschmid_search_only_text_pages(self):
        self.write("github/docs/mq.md", "---\ntitle: MQ\ndate_copied: 2026-12-09\n---\n# MQ\n\nMerge queue cobalt.\n")
        self.write("github/raw/mq.md", "# MQ raw\n\nRaw cobalt.\n")
        self.write("github/README.md", "# Readme\n\nReadme cobalt.\n")
        self.write("philschmid/writing/post.md",
                   "---\ntitle: Post\ndate_published: \"2026-12-01\"\ndate_copied: 2026-12-09\n---\n# Post\n\nSwarm cobalt.\n")
        self.write("philschmid/raw/post.md", "# Raw\n\nRaw cobalt.\n")
        self.write("philschmid/README.md", "# Readme\n\nReadme cobalt.\n")
        code, text, err = self.call("cobalt")
        self.assertEqual((code, err), (0, ""))
        self.assertIn("github/docs/mq.md:5-7 · 7 lines · docs · copied 2026-12-09", text)
        self.assertIn("philschmid/writing/post.md:6-8 · 8 lines · writing · published 2026-12-01, copied 2026-12-09", text)
        self.assertNotIn("raw/", text)
        self.assertNotIn("README.md", text)
        c_gh, t_gh, _ = self.call("--root", "github", "cobalt")
        self.assertEqual(c_gh, 0)
        self.assertIn("1 of 1 files searched", t_gh)
        c_ps, t_ps, _ = self.call("--root", "philschmid", "cobalt")
        self.assertEqual(c_ps, 0)
        self.assertIn("1 of 1 files searched", t_ps)

    def test_unreadable_file_exits_2_not_no_hits(self):
        self.write("docs/bad.md", "# Bad\n\nHello.\n")
        with mock.patch.object(find.pathlib.Path, "read_bytes", side_effect=PermissionError("denied")):
            code, out, err = self.call("hello")
        self.assertEqual(code, 2)
        self.assertEqual(out, "")
        self.assertIn("denied", err)


if __name__ == "__main__":
    unittest.main()
