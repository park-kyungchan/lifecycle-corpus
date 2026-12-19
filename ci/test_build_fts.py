"""tools/build_fts.py (specs/corpus.md R40) on a scratch corpus and scratch indexes, offline."""
import ast
import contextlib
import importlib.util
import io
import json
import pathlib
import sqlite3
import sys
import tempfile
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parent.parent

FILES = {
    "docs/alpha.md": "# Alpha guide\n\n## Limits\n\nEach project may hold ten pipelines; quotas apply per space.\n",
    "docs/beta.md": "# Beta guide\n\n## Renewal\n\nThe allowance renews on the first day of the calendar period.\n",
    "docs/gamma.md": "# Gamma notes\n\n## Unrelated\n\nColours of the dashboard follow the théme of the workspace.\n",
    "youtube/chan/2026-01-01-AAAAAAAAAAA.md": (
        "---\ntitle: \"Captions talk\"\nchannel: \"chan\"\ncaptions: \"youtube-automatic\"\n---\n\n"
        "so today we talk about pipelines and how they run\n"),
    "youtube/chan/2026-01-02-BBBBBBBBBBB.md": (
        "---\ntitle: \"Transcribed talk\"\nchannel: \"chan\"\ncaptions: \"gemini-vertex\"\n---\n\n"
        "[00:00] The speaker shows how branches merge into the main line.\n"),
}


def load(name):
    spec = importlib.util.spec_from_file_location(f"test_fts_{name}", ROOT / "tools" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def boom(*a, **k):
    raise AssertionError("no socket and no process")


class BuildFts(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = pathlib.Path(tmp.name)
        self.corpus = self.tmp / "corpus"
        for rel, text in FILES.items():
            p = self.corpus / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
        self.fts = load("build_fts")
        self.cc = self.fts.context_tool()
        self.builder = self.cc.builder()
        self.work = self.tmp / "work"
        self.work.mkdir()
        self.index = self.work / "index.sqlite"
        self.make_index(self.index)

    def make_index(self, path):
        db = self.builder.init_db(path, dim=1, dtype="float32")
        for rel in FILES:
            root = rel.split("/")[0]
            sha, lines, chunks = self.builder.chunk_file(self.corpus, root, rel, {}, {})
            for c in chunks:
                db.execute(
                    "INSERT INTO chunks(path, root, start_line, end_line, heading, source_class, doc_date, sha256,"
                    " preview, embedding) VALUES (?,?,?,?,?,?,?,?,?,?)",
                    (c["path"], c["root"], c["start_line"], c["end_line"], c["heading"], c["source_class"],
                     c["doc_date"], c["sha256"], c["preview"], b"\0\0\0\0"))
            db.execute("INSERT INTO files VALUES (?,?,?,?,?,?)", (rel, root, sha, lines, len(chunks), "now"))
        db.execute(self.cc.TABLE)
        db.commit()
        db.close()

    def chunk(self, path):
        db = sqlite3.connect(self.index)
        row = db.execute("SELECT start_line, end_line, sha256 FROM chunks WHERE path=?", (path,)).fetchone()
        db.close()
        return row

    def add_context(self, path, context, questions, model="m", version=None):
        a, b, sha = self.chunk(path)
        db = sqlite3.connect(self.index)
        db.execute("INSERT INTO chunk_context VALUES (?,?,?,?,?,?,?,?,?,?)",
                   (path, a, b, sha, model, version or self.cc.PROMPT_VERSION, context,
                    json.dumps(questions), 10, 5))
        db.commit()
        db.close()

    def run_fts(self, *argv, index=None):
        out, err = io.StringIO(), io.StringIO()
        args = ["--index", index or self.index, "--model", "m", "--corpus-root", self.corpus, *argv]
        code = self.fts.main([str(a) for a in args], out, err)
        return code, out.getvalue(), err.getvalue()

    def dump(self, path, tables=("chunks", "files", "chunk_context")):
        db = sqlite3.connect(path)
        got = {t: db.execute(f"SELECT * FROM {t} ORDER BY 1, 2, 3").fetchall() for t in tables}
        db.close()
        return got

    def fts_rows(self, path=None):
        db = sqlite3.connect(path or self.index)
        rows = db.execute("SELECT path, start_line, end_line, sha256, source_class, doc_date, heading, body,"
                          " context, questions FROM chunk_fts ORDER BY rowid").fetchall()
        meta = dict(db.execute("SELECT key, value FROM meta WHERE key LIKE 'fts_%'"))
        db.close()
        return rows, meta

    def test_build_fts_rows_body_context_and_meta(self):
        self.add_context("docs/alpha.md", "Pipeline count limit of a project.",
                         ["how many pipelines", "is there a quota"])
        self.add_context("docs/beta.md", "Other model's context.", ["q"], model="other")
        self.add_context("docs/gamma.md", "Earlier prompt's context.", ["q"], version="p0-00000000")
        before = self.dump(self.index)
        code, out, err = self.run_fts()
        self.assertEqual(code, 0, err)
        self.assertEqual(out, "fts: 5 rows, 1 with context, 0 stale chunks skipped\n")
        self.assertEqual(self.dump(self.index), before)
        rows, meta = self.fts_rows()
        self.assertEqual(meta, {"fts_model": "m", "fts_prompt_version": "p1-7a091b0d", "fts_rows": "5",
                                "fts_context_rows": "1"})
        by_path = {r[0]: r for r in rows}
        self.assertEqual(sorted(by_path), sorted(FILES))
        a, b, sha = self.chunk("docs/alpha.md")
        alpha = by_path["docs/alpha.md"]
        self.assertEqual(alpha[1:6], (a, b, sha, "docs", "undated"))
        self.assertEqual(alpha[6], "Alpha guide › Limits")
        lines = FILES["docs/alpha.md"].split("\n")
        self.assertEqual(alpha[7], "\n".join(lines[a - 1:b]).strip())
        self.assertIn("ten pipelines", alpha[7])
        self.assertEqual(alpha[8:], ("Pipeline count limit of a project.", "how many pipelines\nis there a quota"))
        self.assertEqual(by_path["docs/beta.md"][8:], ("", ""))
        self.assertEqual(by_path["docs/gamma.md"][8:], ("", ""))
        for rel in ("youtube/chan/2026-01-01-AAAAAAAAAAA.md", "youtube/chan/2026-01-02-BBBBBBBBBBB.md"):
            self.assertNotIn("captions:", by_path[rel][7])
            self.assertNotIn("---", by_path[rel][7])
        self.assertIn("branches merge", by_path["youtube/chan/2026-01-02-BBBBBBBBBBB.md"][7])
        db = sqlite3.connect(self.index)
        sql = db.execute("SELECT sql FROM sqlite_master WHERE name='chunk_fts'").fetchone()[0]
        self.assertIn("unicode61 remove_diacritics 2", sql)
        match = lambda q: [r[0] for r in db.execute("SELECT path FROM chunk_fts WHERE chunk_fts MATCH ?", (q,))]
        self.assertEqual(match("quota"), ["docs/alpha.md"])
        self.assertEqual(match("theme"), ["docs/gamma.md"])
        self.assertEqual(match("context:count"), ["docs/alpha.md"])
        self.assertEqual(match("undated"), [])
        db.close()

    def test_build_fts_skips_stale_and_replaces_in_one_transaction(self):
        self.add_context("docs/alpha.md", "Pipeline count limit.", ["how many pipelines"])
        self.assertEqual(self.run_fts()[0], 0)
        (self.corpus / "docs/beta.md").write_text("# Beta guide\n\nchanged\n", encoding="utf-8")
        (self.corpus / "docs/gamma.md").unlink()
        code, out, _ = self.run_fts()
        self.assertEqual((code, out), (0, "fts: 3 rows, 1 with context, 2 stale chunks skipped\n"))
        rows, meta = self.fts_rows()
        self.assertEqual(len(rows), 3)
        self.assertEqual(meta["fts_rows"], "3")
        self.assertNotIn("docs/beta.md", {r[0] for r in rows})
        db = sqlite3.connect(self.index)
        self.assertEqual(db.execute("SELECT COUNT(*) FROM sqlite_master WHERE name='chunk_fts'").fetchone()[0], 1)
        db.close()
        # A write that fails after the old table is dropped and the new one created rolls back whole.
        real = self.fts.rows_of

        def with_a_bad_row(*args):
            got, with_context, skipped = real(*args)
            return [("bad",)] + got, with_context, skipped

        with mock.patch.object(self.fts, "rows_of", side_effect=with_a_bad_row):
            code, out, err = self.run_fts()
        self.assertEqual((code, out), (2, ""))
        self.assertIn("build_fts: index_write:", err)
        self.assertEqual(self.fts_rows(), (rows, meta))

    def test_build_fts_without_chunk_context_table(self):
        db = sqlite3.connect(self.index)
        db.execute("DROP TABLE chunk_context")
        db.commit()
        db.close()
        code, out, err = self.run_fts()
        self.assertEqual((code, out), (0, "fts: 5 rows, 0 with context, 0 stale chunks skipped\n"), err)

    def test_build_fts_refuses_sealed_and_source_index(self):
        release = self.tmp / "releases" / "0123456789abcdef"
        release.mkdir(parents=True)
        sealed = release / "index.sqlite"
        self.make_index(sealed)
        (release / "manifest.json").write_text("{}", encoding="utf-8")
        link = self.work / "link.sqlite"
        link.symlink_to(sealed)
        for target in (sealed, link):
            before = sealed.read_bytes()
            code, out, err = self.run_fts(index=target)
            self.assertEqual((code, out), (2, ""))
            self.assertIn("build_fts: sealed_index:", err)
            self.assertEqual(sealed.read_bytes(), before)
        self.assertEqual(sorted(p.name for p in release.iterdir()), ["index.sqlite", "manifest.json"])
        source_link = self.work / "source-link.sqlite"
        source_link.symlink_to(self.index)
        with mock.patch.object(self.builder, "DEFAULT_DB", self.index):
            for target in (self.index, source_link):
                code, out, err = self.run_fts(index=target)
                self.assertEqual((code, out), (2, ""))
                self.assertIn("build_fts: source_index:", err)
        self.assertNotIn("chunk_fts", {r[0] for r in sqlite3.connect(self.index).execute(
            "SELECT name FROM sqlite_master")})
        for argv in ([], ["--index", self.index], ["--index", self.index, "--model", "m", "--bogus", "x"]):
            out, err = io.StringIO(), io.StringIO()
            self.assertEqual(self.fts.main([str(a) for a in argv], out, err), 2)
            self.assertIn("build_fts: usage:", err.getvalue())
        code, _, err = self.run_fts(index=self.work / "missing.sqlite")
        self.assertEqual(code, 2)
        self.assertIn("build_fts: no_index:", err)

    def test_build_fts_feeds_a_release_recipe(self):
        self.add_context("docs/alpha.md", "Pipeline count limit.", ["how many pipelines"])
        self.assertEqual(self.run_fts()[0], 0)
        release = load("release")
        db = sqlite3.connect(self.index)
        meta = dict(db.execute("SELECT key, value FROM meta"))
        has = db.execute("SELECT 1 FROM sqlite_master WHERE name='chunk_fts'").fetchone()
        db.close()
        self.assertTrue(has)
        context = {"model": meta["fts_model"], "prompt_version": meta["fts_prompt_version"],
                   "rows": int(meta["fts_rows"]), "context_rows": int(meta["fts_context_rows"])}
        self.assertEqual(context, {"model": "m", "prompt_version": "p1-7a091b0d", "rows": 5, "context_rows": 1})
        self.assertTrue(release.recipe_form({"model": "x", "dim": 1, "dtype": "float32", "index_schema": 1,
                                             "builder_sha256": "d" * 64, "context": context}))

    def test_build_fts_opens_no_socket_and_starts_no_process(self):
        self.add_context("docs/alpha.md", "Pipeline count limit.", ["how many pipelines"])
        with mock.patch("socket.socket", boom), mock.patch("socket.create_connection", boom), \
                mock.patch("subprocess.Popen", boom), mock.patch("subprocess.run", boom), \
                mock.patch("os.system", boom):
            code, out, err = self.run_fts()
        self.assertEqual(code, 0, err)
        self.assertEqual(sorted(p.name for p in self.work.iterdir() if not p.name.startswith("index.sqlite-")),
                         ["index.sqlite"])

    def test_build_fts_source_is_standard_library_only(self):
        tree = ast.parse((ROOT / "tools/build_fts.py").read_text(encoding="utf-8"))
        names = {a.name.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
        names |= {n.module.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
        self.assertTrue(names <= set(sys.stdlib_module_names), names)
        self.assertFalse(names & {"socket", "subprocess", "urllib", "http"})

    def test_build_fts_model_priority_list(self):
        self.add_context("docs/alpha.md", "Primary alpha.", ["q1"], model="new-m")
        self.add_context("docs/alpha.md", "Fallback alpha.", ["q2"], model="old-m")
        self.add_context("docs/beta.md", "Fallback beta.", ["q3"], model="old-m")
        self.add_context("docs/gamma.md", "Unlisted gamma.", ["q4"], model="other-m")
        out, err = io.StringIO(), io.StringIO()
        code = self.fts.main(
            ["--index", str(self.index), "--model", "new-m,old-m", "--corpus-root", str(self.corpus)],
            out, err,
        )
        self.assertEqual(code, 0, err.getvalue())
        self.assertEqual(out.getvalue(), "fts: 5 rows, 2 with context, 0 stale chunks skipped\n")
        rows, meta = self.fts_rows()
        by_path = {r[0]: r for r in rows}
        self.assertEqual(by_path["docs/alpha.md"][8:], ("Primary alpha.", "q1"))
        self.assertEqual(by_path["docs/beta.md"][8:], ("Fallback beta.", "q3"))
        self.assertEqual(by_path["docs/gamma.md"][8:], ("", ""))
        self.assertEqual(meta["fts_model"], "new-m,old-m")
        for bad in ("new-m,,old-m", ",old-m", "new-m, ", ""):
            out2, err2 = io.StringIO(), io.StringIO()
            self.assertEqual(
                self.fts.main(
                    ["--index", str(self.index), "--model", bad, "--corpus-root", str(self.corpus)],
                    out2, err2,
                ),
                2,
            )
            self.assertIn("build_fts: usage:", err2.getvalue())


if __name__ == "__main__":
    unittest.main()
