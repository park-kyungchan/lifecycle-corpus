"""tools/chunk_context.py (specs/corpus.md R39) on a scratch corpus and scratch indexes, offline."""
import contextlib
import importlib.util
import io
import json
import os
import pathlib
import sqlite3
import tempfile
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parent.parent

FILES = {
    "docs/alpha.md": "# Alpha guide\n\n## Limits\n\nEach project may hold ten pipelines; quotas apply per space.\n",
    "docs/beta.md": "# Beta guide\n\n## Renewal\n\nThe allowance renews on the first day of the calendar period.\n",
    "docs/gamma.md": "# Gamma notes\n\n## Unrelated\n\nColours of the dashboard follow the theme of the workspace.\n",
    "docs/delta.md": "# Delta notes\n\n## Other\n\nA widget lists the members of a team and their roles.\n",
    "docs/epsilon.md": "# Epsilon notes\n\n## Misc\n\nExports are written as CSV files to the chosen folder.\n",
    "youtube/chan/2026-01-01-AAAAAAAAAAA.md": (
        "---\ntitle: \"Captions talk\"\nchannel: \"chan\"\ncaptions: \"youtube-automatic\"\n---\n\n"
        "so today we talk about pipelines and how they run\n"),
    "youtube/chan/2026-01-02-BBBBBBBBBBB.md": (
        "---\ntitle: \"Transcribed talk\"\nchannel: \"chan\"\ncaptions: \"gemini-vertex\"\n---\n\n"
        "[00:00] The speaker shows how branches merge into the main line.\n"),
    "text/secret.md": "# Provenance\n\nraw provenance that no request may hold\n",
}


def load(name):
    spec = importlib.util.spec_from_file_location(f"test_{name}", ROOT / "tools" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def boom(*a, **k):
    raise AssertionError("no socket and no process")


class ChunkContext(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = pathlib.Path(tmp.name)
        self.corpus = self.tmp / "corpus"
        for rel, text in FILES.items():
            p = self.corpus / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
        self.cc = load("chunk_context")
        self.builder = self.cc.builder()
        self.work = self.tmp / "work"
        self.work.mkdir()
        self.index = self.work / "index.sqlite"
        self.make_index(self.index)

    def make_index(self, path):
        db = self.builder.init_db(path, dim=1, dtype="float32")
        for rel in FILES:
            root = rel.split("/")[0]
            if root == "text":
                continue
            sha, lines, chunks = self.builder.chunk_file(self.corpus, root, rel, {}, {})
            for c in chunks:
                db.execute(
                    "INSERT INTO chunks(path, root, start_line, end_line, heading, source_class, doc_date, sha256,"
                    " preview, embedding) VALUES (?,?,?,?,?,?,?,?,?,?)",
                    (c["path"], c["root"], c["start_line"], c["end_line"], c["heading"], c["source_class"],
                     c["doc_date"], c["sha256"], c["preview"], b"\0\0\0\0"))
            db.execute("INSERT INTO files VALUES (?,?,?,?,?,?)", (rel, root, sha, lines, len(chunks), "now"))
        # A row naming a file outside the corpus roots: never read into a request.
        db.execute(
            "INSERT INTO chunks(path, root, start_line, end_line, heading, source_class, doc_date, sha256, preview,"
            " embedding) VALUES ('text/secret.md','docs',1,3,'h','docs','undated',?,'p',x'00')", ("0" * 64,))
        db.commit()
        db.close()

    def run_cc(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        code = self.cc.main([str(a) for a in argv], out, err)
        return code, out.getvalue(), err.getvalue()

    def requests(self, *extra, out=None):
        out = out or self.work / "requests.jsonl"
        code, stdout, stderr = self.run_cc("requests", "--index", self.index, "--out", out,
                                           "--corpus-root", self.corpus, *extra)
        self.assertEqual(code, 0, stderr)
        lines = out.read_text(encoding="utf-8").splitlines()
        return lines, stdout

    def keys(self, lines):
        return [json.loads(x)["request"]["contents"][0]["parts"][0]["text"].split("\n", 1)[0] for x in lines]

    def chunk(self, path):
        db = sqlite3.connect(self.index)
        row = db.execute("SELECT start_line, end_line, sha256 FROM chunks WHERE path=?", (path,)).fetchone()
        db.close()
        return row

    def prediction(self, line, reply, usage=(100, 20, 5)):
        obj = json.loads(line)
        text = reply if isinstance(reply, str) else json.dumps(reply)
        return json.dumps({
            "request": obj["request"], "status": "", "processed_time": "2026-12-15T00:00:00Z",
            "response": {"candidates": [{"content": {"role": "model", "parts": [{"text": text}]},
                                         "finishReason": "STOP"}],
                         "usageMetadata": {"promptTokenCount": usage[0], "candidatesTokenCount": usage[1],
                                           "thoughtsTokenCount": usage[2]}}})

    def dump(self, path, tables=("chunks", "files", "meta")):
        db = sqlite3.connect(path)
        got = {t: db.execute(f"SELECT * FROM {t} ORDER BY 1, 2").fetchall() for t in tables}
        db.close()
        return got

    def test_chunk_context_requests_shape_captions_and_roots(self):
        lines, stdout = self.requests()
        self.assertEqual(len(lines), 6)
        size = (self.work / "requests.jsonl").stat().st_size
        self.assertEqual(stdout, f"requests: 6 chunks, {size} bytes, 1 caption chunks skipped\n")
        keys = self.keys(lines)
        self.assertEqual(keys, sorted(keys, key=lambda k: k.encode()))
        self.assertTrue(any(k.startswith("youtube/chan/2026-01-02-BBBBBBBBBBB.md:") for k in keys))
        self.assertFalse(any("AAAAAAAAAAA" in k or k.startswith("text/") for k in keys))
        for line in lines:
            obj = json.loads(line)
            self.assertEqual(set(obj), {"request"})
            req = obj["request"]
            self.assertEqual(set(req), {"contents", "generationConfig"})
            self.assertEqual(req["generationConfig"], {"temperature": 0, "maxOutputTokens": 2048,
                                                       "responseMimeType": "application/json"})
            self.assertEqual(len(req["contents"]), 1)
            self.assertEqual(req["contents"][0]["role"], "user")
            self.assertEqual([set(p) for p in req["contents"][0]["parts"]], [{"text"}])
            self.assertNotIn("fileData", line)
            self.assertNotIn("inlineData", line)
            self.assertNotIn("raw provenance", line)
        a, b, sha = self.chunk("docs/alpha.md")
        text = next(json.loads(x)["request"]["contents"][0]["parts"][0]["text"] for x in lines
                    if x.find("docs/alpha.md:") > 0)
        first = text.split("\n")
        self.assertEqual(first[0], f"docs/alpha.md:{a}-{b}@{sha[:12]}")
        self.assertEqual(first[1], f"prompt {self.cc.PROMPT_VERSION}")
        for want in ("Title: Alpha guide", "Heading path: Alpha guide › Limits", "Class: docs", "Date: undated",
                     "Each project may hold ten pipelines", '"context"', '"questions"'):
            self.assertIn(want, text)
        again, _ = self.requests(out=self.work / "again.jsonl")
        self.assertEqual(again, lines)

    def test_chunk_context_max_output_tokens_flag_outside_the_prompt_version(self):
        self.assertEqual(self.cc.PROMPT_VERSION, "p1-7a091b0d")
        default, _ = self.requests()
        lines, stdout = self.requests("--max-output-tokens", 4096, out=self.work / "big.jsonl")
        self.assertIn("requests: 6 chunks,", stdout)
        self.assertEqual(len(lines), len(default))
        for old, new in zip(default, lines):
            old, new = json.loads(old)["request"], json.loads(new)["request"]
            self.assertEqual(new["generationConfig"]["maxOutputTokens"], 4096)
            self.assertEqual(new["contents"], old["contents"])
            self.assertEqual(new["contents"][0]["parts"][0]["text"].split("\n")[1], "prompt p1-7a091b0d")
            self.assertEqual(dict(new["generationConfig"], maxOutputTokens=2048), old["generationConfig"])
        low, _ = self.requests("--max-output-tokens", 1, out=self.work / "low.jsonl")
        self.assertEqual(json.loads(low[0])["request"]["generationConfig"]["maxOutputTokens"], 1)
        for bad in ("0", "8193", "x", "-1", "2.5"):
            code, out, err = self.run_cc("requests", "--index", self.index, "--out", self.work / "bad.jsonl",
                                         "--corpus-root", self.corpus, "--max-output-tokens", bad)
            self.assertEqual((code, out), (2, ""), bad)
            self.assertIn("chunk_context: usage: --max-output-tokens", err)
        self.assertFalse((self.work / "bad.jsonl").exists())

    def test_chunk_context_request_lines_survive_splitlines(self):
        rel = "docs/separators.md"
        passage = "Line\u2028separator, paragraph\u2029separator and next\x85line in one passage."
        (self.corpus / rel).write_text("# Separators\n\n## Body\n\n" + passage + "\n", encoding="utf-8")
        FILES_EXTRA = dict(FILES)
        FILES_EXTRA[rel] = ""
        self.index.unlink()
        with mock.patch.dict(FILES, FILES_EXTRA):
            self.make_index(self.index)
        lines, stdout = self.requests()
        self.assertIn("requests: 7 chunks,", stdout)
        data = (self.work / "requests.jsonl").read_text(encoding="utf-8")
        self.assertEqual(data.splitlines(), data.split("\n")[:-1])
        for ch in ("\u2028", "\u2029", "\x85"):
            self.assertNotIn(ch, data)
        text = next(json.loads(x)["request"]["contents"][0]["parts"][0]["text"] for x in data.splitlines()
                    if rel + ":" in x)
        self.assertIn(passage, text)

    def test_chunk_context_limit_seed_and_gold_first(self):
        gold = self.work / "gold.jsonl"
        a, b, _ = self.chunk("docs/epsilon.md")
        rows = [{"id": "g1", "question": "where do exports go", "class": "documentation", "from": "t",
                 "deciding": [{"path": "docs/epsilon.md", "lines": [a, a]}]},
                {"id": "g2", "question": "captions only", "class": "transcript", "from": "t",
                 "deciding": [{"path": "youtube/chan/2026-01-01-AAAAAAAAAAA.md", "lines": [1, 7]}]}]
        gold.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
        one, out1 = self.requests("--gold", gold, "--limit", 3, "--seed", 1)
        self.assertIn("requests: 3 chunks,", out1)
        self.assertTrue(self.keys(one)[0].startswith("docs/epsilon.md:"))
        self.assertEqual(len(set(self.keys(one))), 3)
        same, _ = self.requests("--gold", gold, "--limit", 3, "--seed", 1, out=self.work / "same.jsonl")
        self.assertEqual(same, one)
        fills = {tuple(self.keys(self.requests("--gold", gold, "--limit", 3, "--seed", s,
                                               out=self.work / f"s{s}.jsonl")[0]))
                 for s in range(8)}
        self.assertTrue(all(k[0].startswith("docs/epsilon.md:") for k in fills))
        self.assertGreater(len(fills), 1)
        everything, out_all = self.requests("--gold", gold, "--limit", 100, "--seed", 1, out=self.work / "all.jsonl")
        self.assertIn("requests: 6 chunks,", out_all)
        self.assertEqual(sorted(self.keys(everything)), sorted(self.keys(self.requests(out=self.work / "x.jsonl")[0])))
        code, _, err = self.run_cc("requests", "--index", self.index, "--out", self.work / "y", "--seed", "1")
        self.assertEqual(code, 2)
        self.assertIn("chunk_context: usage:", err)

    def test_chunk_context_ingest_rejects_and_repeat_writes_nothing(self):
        lines, _ = self.requests()
        before = self.dump(self.index)
        good = {"context": "Says how many pipelines a project may hold.",
                "questions": ["how many pipelines per project", "do quotas apply per space", "what is the limit"]}
        preds = [self.prediction(lines[0], good), self.prediction(lines[1], "```json\n" + json.dumps(good) + "\n```"),
                 self.prediction(lines[2], "not json at all"),
                 self.prediction(lines[3], {"context": "x", "questions": ["q"] * 6}),
                 self.prediction(lines[4], {"context": "x", "questions": []})]
        err_line = json.loads(lines[5])
        err_line["status"] = "Internal error"
        preds.append(json.dumps(err_line))
        unknown = json.loads(lines[0])
        part = unknown["request"]["contents"][0]["parts"][0]
        part["text"] = "docs/none.md:1-3@" + "a" * 12 + part["text"][part["text"].index("\n"):]
        preds.append(self.prediction(json.dumps(unknown), good))
        preds.append("{broken")
        pfile = self.work / "predictions.jsonl"
        pfile.write_text("\n".join(preds) + "\n", encoding="utf-8")
        code, out, err = self.run_cc("ingest", "--index", self.index, "--predictions", pfile, "--model", "m1")
        self.assertEqual(code, 0, err)
        self.assertEqual(out, "ingested: 2, rejected: 6, tokens in 600 out 150\n")
        self.assertIn("rejected questions: 2", err)
        self.assertEqual(self.dump(self.index), before)
        db = sqlite3.connect(self.index)
        rows = db.execute("SELECT path, sha256, model, prompt_version, context, questions, input_tokens,"
                          " output_tokens FROM chunk_context ORDER BY path").fetchall()
        cols = [r[1] for r in db.execute("PRAGMA table_info(chunk_context)")]
        pk = [r[1] for r in sorted(db.execute("PRAGMA table_info(chunk_context)"), key=lambda r: r[5]) if r[5]]
        db.close()
        self.assertEqual(cols, ["path", "start_line", "end_line", "sha256", "model", "prompt_version", "context",
                                "questions", "input_tokens", "output_tokens"])
        self.assertEqual(pk, ["path", "start_line", "end_line", "sha256", "model", "prompt_version"])
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0][2:4], ("m1", self.cc.PROMPT_VERSION))
        self.assertEqual(len(rows[0][1]), 64)
        self.assertEqual(json.loads(rows[0][5]), good["questions"])
        self.assertEqual(rows[0][6:], (100, 25))
        code, out, _ = self.run_cc("ingest", "--index", self.index, "--predictions", pfile, "--model", "m1")
        self.assertEqual((code, out.split(",")[0]), (0, "ingested: 0"))
        missing, out = self.requests("--only-missing", "--model", "m1", out=self.work / "missing.jsonl")
        self.assertEqual(len(missing), 4)
        self.assertEqual(set(self.keys(missing)), set(self.keys(lines[2:])))
        other, _ = self.requests("--only-missing", "--model", "m2", out=self.work / "other.jsonl")
        self.assertEqual(len(other), 6)

    def test_chunk_context_only_missing_any_model_and_model_list(self):
        lines, _ = self.requests()
        good = {"context": "Existing context from another model.", "questions": ["what does it say"]}
        pfile = self.work / "p.jsonl"
        pfile.write_text(
            "\n".join([self.prediction(lines[0], good), self.prediction(lines[1], good)]) + "\n",
            encoding="utf-8",
        )
        self.assertEqual(self.run_cc("ingest", "--index", self.index, "--predictions", pfile, "--model", "gemini-3-flash-preview")[0], 0)
        # Add a third chunk contextualized by a second model
        pfile2 = self.work / "p2.jsonl"
        pfile2.write_text(self.prediction(lines[2], good) + "\n", encoding="utf-8")
        self.assertEqual(self.run_cc("ingest", "--index", self.index, "--predictions", pfile2, "--model", "gemini-helium")[0], 0)
        # Single-model --only-missing with a new model still selects all 6 (trap reproduced, contract preserved)
        trap, _ = self.requests("--only-missing", "--model", "other-model", out=self.work / "trap.jsonl")
        self.assertEqual(len(trap), 6)
        # --only-missing --any-model skips chunks covered by ANY model at PROMPT_VERSION
        any_m, _ = self.requests("--only-missing", "--any-model", out=self.work / "any.jsonl")
        self.assertEqual(len(any_m), 3)
        self.assertEqual(set(self.keys(any_m)), set(self.keys(lines[3:])))
        # --only-missing --model m1,m2 skips chunks covered by ANY listed model (matching build_fts.py)
        listed, _ = self.requests("--only-missing", "--model", "gemini-helium,gemini-3-flash-preview", out=self.work / "listed.jsonl")
        self.assertEqual(len(listed), 3)
        self.assertEqual(set(self.keys(listed)), set(self.keys(lines[3:])))
        # Single-item mismatching list still works
        single_old, _ = self.requests("--only-missing", "--model", "gemini-3-flash-preview", out=self.work / "old.jsonl")
        self.assertEqual(len(single_old), 4)
        # Usage errors: --any-model without --only-missing, --any-model with --model, empty model entries
        for bad_args in (
            ("--any-model",),
            ("--only-missing", "--any-model", "--model", "m1"),
            ("--only-missing",),
            ("--only-missing", "--model", "m1,,m2"),
            ("--only-missing", "--model", ",m1"),
            ("--only-missing", "--model", ""),
        ):
            code, out, err = self.run_cc("requests", "--index", self.index, "--out", self.work / "bad.jsonl",
                                         "--corpus-root", self.corpus, *bad_args)
            self.assertEqual((code, out), (2, ""), bad_args)
            self.assertIn("chunk_context: usage:", err, bad_args)

    def test_chunk_context_refuses_sealed_and_source_index(self):
        lines, _ = self.requests()
        pfile = self.work / "p.jsonl"
        pfile.write_text(self.prediction(lines[0], {"context": "c", "questions": ["q"]}) + "\n", encoding="utf-8")
        release = self.tmp / "releases" / "0123456789abcdef"
        release.mkdir(parents=True)
        sealed = release / "index.sqlite"
        self.make_index(sealed)
        (release / "manifest.json").write_text("{}", encoding="utf-8")
        link = self.work / "link.sqlite"
        link.symlink_to(sealed)
        for target in (sealed, link):
            before = sealed.read_bytes()
            code, out, err = self.run_cc("ingest", "--index", target, "--predictions", pfile, "--model", "m")
            self.assertEqual((code, out), (2, ""))
            self.assertIn("chunk_context: sealed_index:", err)
            self.assertEqual(sealed.read_bytes(), before)
        self.assertEqual(sorted(p.name for p in release.iterdir()), ["index.sqlite", "manifest.json"])
        code, _, err = self.run_cc("requests", "--index", sealed, "--out", release / "r.jsonl",
                                   "--corpus-root", self.corpus)
        self.assertEqual(code, 2)
        self.assertIn("chunk_context: sealed_dir:", err)
        code, out, _ = self.run_cc("requests", "--index", sealed, "--out", self.work / "r.jsonl",
                                   "--corpus-root", self.corpus)
        self.assertEqual(code, 0)
        self.assertEqual(sorted(p.name for p in release.iterdir()), ["index.sqlite", "manifest.json"])
        source_link = self.work / "source-link.sqlite"
        source_link.symlink_to(self.index)
        with mock.patch.object(self.builder, "DEFAULT_DB", self.index):
            for target in (self.index, source_link):
                code, out, err = self.run_cc("ingest", "--index", target, "--predictions", pfile, "--model", "m")
                self.assertEqual((code, out), (2, ""))
                self.assertIn("chunk_context: source_index:", err)
        self.assertNotIn("chunk_context", {r[0] for r in sqlite3.connect(self.index).execute(
            "SELECT name FROM sqlite_master")})
        self.assertEqual(self.cc.is_source_index(self.index), False)

    def test_chunk_context_pilot_score_ranks_text_and_context(self):
        lines, _ = self.requests()
        by_key = dict(zip(self.keys(lines), lines))
        ctx = {
            "docs/alpha.md": {"context": "Pipeline count limit of a project.", "questions": ["how many pipelines"]},
            "docs/beta.md": {"context": "When quotas reset monthly for a space.",
                             "questions": ["when do quotas reset", "is the reset monthly"]},
            "docs/gamma.md": {"context": "Dashboard colours.", "questions": ["what colour is the dashboard"]},
        }
        preds = [self.prediction(line, ctx[k.split(":")[0]]) for k, line in by_key.items() if k.split(":")[0] in ctx]
        pfile = self.work / "p.jsonl"
        pfile.write_text("\n".join(preds) + "\n", encoding="utf-8")
        self.assertEqual(self.run_cc("ingest", "--index", self.index, "--predictions", pfile, "--model", "m")[0], 0)
        a, b, _ = self.chunk("docs/beta.md")
        d, _, _ = self.chunk("docs/delta.md")
        gold = self.work / "gold.jsonl"
        rows = [{"question": "when do quotas reset monthly", "class": "documentation",
                 "deciding": [{"path": "docs/beta.md", "lines": [a, b]}]},
                {"question": "colours of the dashboard theme", "class": "blog",
                 "deciding": [{"path": "docs/gamma.md", "lines": [1, 99]}]},
                {"question": "members of a team", "class": "documentation",
                 "deciding": [{"path": "docs/delta.md", "lines": [d, d]}]}]
        gold.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
        code, out, err = self.run_cc("pilot-score", "--index", self.index, "--gold", gold, "--model", "m",
                                     "--corpus-root", self.corpus)
        self.assertEqual(code, 0, err)
        got = json.loads(out)
        self.assertEqual(set(got), {"model", "prompt_version", "rows", "hit_at_text", "hit_at_context", "by_class"})
        self.assertEqual((got["model"], got["prompt_version"], got["rows"]), ("m", self.cc.PROMPT_VERSION, 2))
        self.assertEqual(got["hit_at_text"], {"1": 0.5, "3": 0.5, "5": 0.5})
        self.assertEqual(got["hit_at_context"], {"1": 1.0, "3": 1.0, "5": 1.0})
        self.assertEqual(got["by_class"]["documentation"]["rows"], 1)
        self.assertEqual(got["by_class"]["documentation"]["hit_at_text"]["5"], 0.0)
        self.assertEqual(got["by_class"]["documentation"]["hit_at_context"]["1"], 1.0)
        self.assertEqual(got["by_class"]["blog"]["hit_at_text"]["1"], 1.0)
        code, out, _ = self.run_cc("pilot-score", "--index", self.index, "--gold", gold, "--model", "other",
                                   "--corpus-root", self.corpus)
        self.assertEqual(json.loads(out)["rows"], 0)

    def test_chunk_context_opens_no_socket_and_starts_no_process(self):
        with mock.patch("socket.socket", boom), mock.patch("socket.create_connection", boom), \
                mock.patch("subprocess.Popen", boom), mock.patch("subprocess.run", boom), \
                mock.patch("os.system", boom):
            lines, _ = self.requests()
            pfile = self.work / "p.jsonl"
            pfile.write_text(self.prediction(lines[0], {"context": "c", "questions": ["q"]}) + "\n", encoding="utf-8")
            self.assertEqual(self.run_cc("ingest", "--index", self.index, "--predictions", pfile, "--model", "m")[0], 0)
            gold = self.work / "gold.jsonl"
            gold.write_text(json.dumps({"question": "pipelines", "class": "documentation",
                                        "deciding": [{"path": "docs/alpha.md", "lines": [1, 9]}]}) + "\n")
            code, out, _ = self.run_cc("pilot-score", "--index", self.index, "--gold", gold, "--model", "m",
                                       "--corpus-root", self.corpus)
            self.assertEqual(code, 0)
        self.assertEqual(sorted(p.name for p in self.work.iterdir() if not p.name.startswith("index.sqlite-")),
                         ["gold.jsonl", "index.sqlite", "p.jsonl", "requests.jsonl"])

    def test_chunk_context_source_is_standard_library_only(self):
        import ast
        import sys
        tree = ast.parse((ROOT / "tools/chunk_context.py").read_text(encoding="utf-8"))
        names = {a.name.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
        names |= {n.module.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
        self.assertTrue(names <= set(sys.stdlib_module_names), names)
        self.assertFalse(names & {"socket", "subprocess", "urllib", "http"})


if __name__ == "__main__":
    unittest.main()
