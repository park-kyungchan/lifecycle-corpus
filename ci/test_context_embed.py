"""tools/context_embed.py (specs/corpus.md R44) on a scratch corpus and scratch indexes, offline."""
import ast
import importlib.util
import io
import json
import math
import pathlib
import re
import sqlite3
import struct
import sys
import tempfile
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parent.parent

FILES = {
    "docs/alpha.md": (
        "---\ntitle: \"Alpha guide\"\ndate: \"2026-02-01\"\n---\n\n"
        "# Alpha guide\n\n## Limits\n\nEach project may hold ten pipelines; quotas apply per space.\n"
    ),
    "docs/beta.md": "# Beta guide\n\n## Renewal\n\nThe allowance renews on the first day of the calendar period.\n",
    "docs/gamma.md": "# Gamma notes\n\n## Body\n\nLine\u2028separator, paragraph\u2029separator and next\x85line.\n",
    "youtube/chan/2026-01-01-AAAAAAAAAAA.md": (
        "---\ntitle: \"Captions talk\"\nchannel: \"chan\"\ncaptions: \"youtube-automatic\"\n---\n\n"
        "so today we talk about pipelines and how they run\n"
    ),
    "youtube/chan/2026-01-02-BBBBBBBBBBB.md": (
        "---\ntitle: \"Transcribed talk\"\nchannel: \"chan\"\ncaptions: \"gemini-vertex\"\n---\n\n"
        "[00:00] The speaker shows how branches merge into the main line.\n"
    ),
    "text/secret.md": "# Provenance\n\nraw provenance that must never be embedded\n",
}


def load(name):
    spec = importlib.util.spec_from_file_location(f"test_ce_{name}", ROOT / "tools" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def boom(*a, **k):
    raise AssertionError("no socket and no process")


class ContextEmbed(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = pathlib.Path(tmp.name)
        self.corpus = self.tmp / "corpus"
        for rel, text in FILES.items():
            p = self.corpus / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
        self.ce = load("context_embed")
        self.cc = self.ce.context_tool()
        self.fts = self.ce.fts_tool()
        self.builder = self.ce.builder()
        self.work = self.tmp / "work"
        self.work.mkdir()
        self.index = self.work / "index.sqlite"
        self.make_index(self.index, dim=4, dtype="float16")

    def make_index(self, path, model="gemini-embedding-001", dim=4, dtype="float16", include_outside=True):
        db = self.builder.init_db(path, model=model, dim=dim, dtype=dtype)
        zero_blob = struct.pack(f"{dim}{self.builder.DTYPE_STRUCT_FMT[dtype]}", *([0.0] * dim))
        for rel in FILES:
            root = rel.split("/")[0]
            if root == "text":
                continue
            sha, lines, chunks = self.builder.chunk_file(self.corpus, root, rel, {}, {})
            for c in chunks:
                db.execute(
                    "INSERT INTO chunks(path, root, start_line, end_line, heading, source_class, doc_date, sha256,"
                    " preview, embedding) VALUES (?,?,?,?,?,?,?,?,?,?)",
                    (
                        c["path"], c["root"], c["start_line"], c["end_line"], c["heading"], c["source_class"],
                        c["doc_date"], c["sha256"], c["preview"], zero_blob,
                    ),
                )
            db.execute("INSERT INTO files VALUES (?,?,?,?,?,?)", (rel, root, sha, lines, len(chunks), "now"))
        if include_outside:
            db.execute(
                "INSERT INTO chunks(path, root, start_line, end_line, heading, source_class, doc_date, sha256,"
                " preview, embedding) VALUES ('text/secret.md','docs',1,3,'h','docs','undated',?,'p',?)",
                ("0" * 64, zero_blob),
            )
        db.execute(self.cc.TABLE)
        db.commit()
        db.close()

    def chunk(self, path, index=None):
        db = sqlite3.connect(index or self.index)
        row = db.execute("SELECT id, start_line, end_line, sha256 FROM chunks WHERE path=?", (path,)).fetchone()
        db.close()
        return row

    def chunk_key(self, path, index=None):
        _, a, b, sha = self.chunk(path, index=index)
        return f"{path}:{a}-{b}@{sha[:12]}"

    def add_context(self, path, context, questions, model="ctx-m", version=None, index=None):
        _, a, b, sha = self.chunk(path, index=index)
        db = sqlite3.connect(index or self.index)
        db.execute(
            "INSERT INTO chunk_context VALUES (?,?,?,?,?,?,?,?,?,?)",
            (path, a, b, sha, model, version or self.cc.PROMPT_VERSION, context, json.dumps(questions), 10, 5),
        )
        db.commit()
        db.close()

    def run_ce(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        code = self.ce.main([str(a) for a in argv], out, err)
        return code, out.getvalue(), err.getvalue()

    def test_context_embed_requests_shape_prefix_context_truncation_and_escaping(self):
        self.add_context("docs/alpha.md", "Pipeline limit per project.", ["How many pipelines?", "Do quotas apply?"])
        self.add_context("docs/gamma.md", "Separators context.", ["Which separators?"])
        self.add_context("docs/beta.md", "Wrong model context.", ["q"], model="other-model")
        self.add_context(
            "youtube/chan/2026-01-02-BBBBBBBBBBB.md", "Wrong version.", ["q"], version="p0-00000000"
        )

        out_file = self.work / "requests.jsonl"
        code, stdout, stderr = self.run_ce(
            "requests", "--index", self.index, "--out", out_file, "--context-model", "ctx-m",
            "--corpus-root", self.corpus,
        )
        self.assertEqual(code, 0, stderr)
        size = out_file.stat().st_size
        # text/secret.md is outside roots -> 1 stale skipped; alpha + gamma have matching context -> 2 chunks
        self.assertEqual(stdout, f"requests: 2 chunks, {size} bytes, 2 with context, 1 stale skipped\n")

        raw = out_file.read_text(encoding="utf-8")
        self.assertEqual(raw.splitlines(), raw.split("\n")[:-1])
        for ch in ("\u2028", "\u2029", "\x85"):
            self.assertNotIn(ch, raw)
        self.assertNotIn("fileData", raw)
        self.assertNotIn("inlineData", raw)
        self.assertNotIn("raw provenance", raw)

        records = [json.loads(ln) for ln in raw.splitlines()]
        self.assertEqual([r["key"] for r in records], [self.chunk_key("docs/alpha.md"), self.chunk_key("docs/gamma.md")])
        for r in records:
            self.assertEqual(set(r), {"key", "request"})
            req = r["request"]
            self.assertEqual(set(req), {"content", "embed_content_config"})
            self.assertEqual(req["embed_content_config"], {
                "output_dimensionality": 4,
                "task_type": "RETRIEVAL_DOCUMENT",
            })
            self.assertEqual([set(p) for p in req["content"]["parts"]], [{"text"}])

        alpha_text = records[0]["request"]["content"]["parts"][0]["text"]
        self.assertTrue(alpha_text.startswith("[docs | docs | Alpha guide | Alpha guide › Limits | 2026-02-01]\n"))
        self.assertIn("Pipeline limit per project.\nHow many pipelines?\nDo quotas apply?\n\n", alpha_text)
        self.assertIn("Each project may hold ten pipelines", alpha_text)
        self.assertNotIn("date:", alpha_text)
        self.assertNotIn("---", alpha_text)

        gamma_text = records[1]["request"]["content"]["parts"][0]["text"]
        self.assertIn("Line\u2028separator, paragraph\u2029separator and next\x85line.", gamma_text)

        # Verify body truncation to HARD_MAX_EMBED_CHARS
        long_rel = "docs/long.md"
        long_body = "x" * (self.builder.HARD_MAX_EMBED_CHARS + 500)
        (self.corpus / long_rel).write_text("# Long\n\n" + long_body + "\n", encoding="utf-8")
        long_idx = self.work / "long.sqlite"
        db = self.builder.init_db(long_idx, model="gemini-embedding-001", dim=4, dtype="float16")
        sha = __import__("hashlib").sha256((self.corpus / long_rel).read_bytes()).hexdigest()
        db.execute(
            "INSERT INTO chunks(path, root, start_line, end_line, heading, source_class, doc_date, sha256,"
            " preview, embedding) VALUES (?,?,?,?,?,?,?,?,?,?)",
            (long_rel, "docs", 1, 3, "Long", "docs", "undated", sha, "x" * 10, b"\0" * 8),
        )
        db.execute(self.cc.TABLE)
        db.execute(
            "INSERT INTO chunk_context VALUES (?,?,?,?,?,?,?,?,?,?)",
            (long_rel, 1, 3, sha, "ctx-m", self.cc.PROMPT_VERSION, "Long summary.", json.dumps(["Q1?"]), 1, 1),
        )
        db.commit()
        db.close()
        long_out = self.work / "long.jsonl"
        code, _, err = self.run_ce(
            "requests", "--index", long_idx, "--out", long_out, "--context-model", "ctx-m",
            "--corpus-root", self.corpus, "--dim", "8",
        )
        self.assertEqual(code, 0, err)
        rec = json.loads(long_out.read_text(encoding="utf-8").splitlines()[0])
        self.assertEqual(rec["request"]["embed_content_config"]["output_dimensionality"], 8)
        body_part = rec["request"]["content"]["parts"][0]["text"].split("\n\n", 1)[1]
        self.assertEqual(len(body_part), self.builder.HARD_MAX_EMBED_CHARS)

    def test_context_embed_requests_include_without_context_only_missing_offset_limit_and_stale(self):
        self.add_context("docs/alpha.md", "Alpha ctx.", ["Q alpha?"])
        self.add_context("docs/gamma.md", "Gamma ctx.", ["Q gamma?"])
        # Make docs/beta.md stale by changing working copy
        (self.corpus / "docs/beta.md").write_text("# Beta guide\n\nChanged text.\n", encoding="utf-8")

        out_all = self.work / "all.jsonl"
        code, stdout, stderr = self.run_ce(
            "requests", "--index", self.index, "--out", out_all, "--context-model", "ctx-m",
            "--include-without-context", "--corpus-root", self.corpus,
        )
        self.assertEqual(code, 0, stderr)
        # 5 corpus files + 1 outside(text/secret.md) = 6 chunks total; 2 stale/outside (beta + secret) -> 4 emitted, 2 with context
        self.assertIn("requests: 4 chunks,", stdout)
        self.assertIn("2 with context, 2 stale skipped", stdout)
        recs = [json.loads(ln) for ln in out_all.read_text(encoding="utf-8").splitlines()]
        keys = [r["key"] for r in recs]
        self.assertEqual(keys, [
            self.chunk_key("docs/alpha.md"),
            self.chunk_key("docs/gamma.md"),
            self.chunk_key("youtube/chan/2026-01-01-AAAAAAAAAAA.md"),
            self.chunk_key("youtube/chan/2026-01-02-BBBBBBBBBBB.md"),
        ])
        # Without context: prefix + \n + body (no front matter)
        yt_text = recs[2]["request"]["content"]["parts"][0]["text"]
        self.assertNotIn("captions:", yt_text)
        self.assertTrue(yt_text.startswith("[youtube | transcript | Captions talk | "))
        self.assertIn("\nso today we talk about pipelines and how they run", yt_text)

        # Mark docs/alpha.md as done for (gemini-embedding-001, ctx-m, PROMPT_VERSION)
        _, a, b, sha = self.chunk("docs/alpha.md")
        db = sqlite3.connect(self.index)
        db.execute(self.ce.TABLE)
        db.execute(
            "INSERT INTO context_embed_done VALUES (?,?,?,?,?,?,?,?)",
            ("docs/alpha.md", a, b, sha, "gemini-embedding-001", "ctx-m", self.cc.PROMPT_VERSION, 42),
        )
        # Also mark docs/gamma.md as done for a DIFFERENT embed model (must NOT be skipped for default embed model)
        _, ga, gb, gsha = self.chunk("docs/gamma.md")
        db.execute(
            "INSERT INTO context_embed_done VALUES (?,?,?,?,?,?,?,?)",
            ("docs/gamma.md", ga, gb, gsha, "other-embed", "ctx-m", self.cc.PROMPT_VERSION, 11),
        )
        db.commit()
        db.close()

        # --only-missing applied BEFORE --offset/--limit
        out_slice = self.work / "slice.jsonl"
        code, stdout, stderr = self.run_ce(
            "requests", "--index", self.index, "--out", out_slice, "--context-model", "ctx-m",
            "--include-without-context", "--only-missing", "--offset", "1", "--limit", "1",
            "--corpus-root", self.corpus,
        )
        self.assertEqual(code, 0, stderr)
        # Remaining after --only-missing: [gamma, yt-A, yt-B]; offset 1 limit 1 -> [yt-A]
        self.assertIn("requests: 1 chunks,", stdout)
        self.assertIn("0 with context, 2 stale skipped", stdout)
        recs_slice = [json.loads(ln) for ln in out_slice.read_text(encoding="utf-8").splitlines()]
        self.assertEqual([r["key"] for r in recs_slice], [self.chunk_key("youtube/chan/2026-01-01-AAAAAAAAAAA.md")])

    def test_context_embed_ingest_primary_fallback_normalize_pack_meta_and_idempotency(self):
        # Build FTS table first to confirm ingest never alters chunk_fts
        self.add_context("docs/alpha.md", "Alpha ctx.", ["Q alpha?"])
        self.assertEqual(
            self.fts.main(["--index", str(self.index), "--model", "ctx-m", "--corpus-root", str(self.corpus)],
                          io.StringIO(), io.StringIO()),
            0,
        )

        db = sqlite3.connect(self.index)
        before_files = db.execute("SELECT * FROM files ORDER BY path").fetchall()
        before_ctx = db.execute("SELECT * FROM chunk_context ORDER BY path").fetchall()
        before_fts = db.execute("SELECT * FROM chunk_fts ORDER BY rowid").fetchall()
        before_cols = db.execute(
            "SELECT id, path, root, start_line, end_line, heading, source_class, doc_date, sha256, preview"
            " FROM chunks ORDER BY id"
        ).fetchall()
        db.close()

        k_alpha = self.chunk_key("docs/alpha.md")
        k_beta = self.chunk_key("docs/beta.md")
        k_gamma = self.chunk_key("docs/gamma.md")
        preds = [
            # Primary format with int tokenCount
            json.dumps({
                "key": k_alpha,
                "status": "",
                "response": {"embedding": {"values": [3.0, 4.0, 0.0, 0.0]}, "tokenCount": 120},
            }),
            # Primary format with numeric string tokenCount
            json.dumps({
                "key": k_beta,
                "response": {"embedding": {"values": [0.0, 0.0, 6.0, 8.0]}, "tokenCount": "85"},
            }),
            # Fallback format (predictions[0].embeddings.values + statistics.token_count)
            json.dumps({
                "key": k_gamma,
                "status": None,
                "response": {
                    "predictions": [{
                        "embeddings": {
                            "values": [1.0, 1.0, 1.0, 1.0],
                            "statistics": {"token_count": 45},
                        }
                    }]
                },
            }),
        ]
        pfile = self.work / "preds.jsonl"
        pfile.write_text("\n".join(preds) + "\n", encoding="utf-8")

        code, stdout, stderr = self.run_ce(
            "ingest", "--index", self.index, "--predictions", pfile,
            "--embed-model", "gemini-embedding-001", "--context-model", "ctx-m",
        )
        self.assertEqual(code, 0, stderr)
        self.assertEqual(stdout, "ingested: 3, rejected: 0, tokens in 250\n")

        db = sqlite3.connect(self.index)
        # Verify untouched tables and columns
        self.assertEqual(db.execute("SELECT * FROM files ORDER BY path").fetchall(), before_files)
        self.assertEqual(db.execute("SELECT * FROM chunk_context ORDER BY path").fetchall(), before_ctx)
        self.assertEqual(db.execute("SELECT * FROM chunk_fts ORDER BY rowid").fetchall(), before_fts)
        self.assertEqual(
            db.execute(
                "SELECT id, path, root, start_line, end_line, heading, source_class, doc_date, sha256, preview"
                " FROM chunks ORDER BY id"
            ).fetchall(),
            before_cols,
        )

        # Verify L2-normalized float16 vectors
        alpha_blob = db.execute("SELECT embedding FROM chunks WHERE path='docs/alpha.md'").fetchone()[0]
        self.assertEqual(len(alpha_blob), 4 * 2)
        alpha_vec = struct.unpack("4e", alpha_blob)
        self.assertAlmostEqual(alpha_vec[0], 0.6, places=2)
        self.assertAlmostEqual(alpha_vec[1], 0.8, places=2)
        self.assertAlmostEqual(sum(x * x for x in alpha_vec), 1.0, places=2)

        gamma_blob = db.execute("SELECT embedding FROM chunks WHERE path='docs/gamma.md'").fetchone()[0]
        gamma_vec = struct.unpack("4e", gamma_blob)
        self.assertAlmostEqual(gamma_vec[0], 0.5, places=2)

        # Verify context_embed_done schema and rows
        cols = [r[1] for r in db.execute("PRAGMA table_info(context_embed_done)")]
        self.assertEqual(cols, [
            "path", "start_line", "end_line", "sha256",
            "embed_model", "context_model", "prompt_version", "input_tokens",
        ])
        done_rows = db.execute(
            "SELECT path, embed_model, context_model, prompt_version, input_tokens"
            " FROM context_embed_done ORDER BY path"
        ).fetchall()
        self.assertEqual(done_rows, [
            ("docs/alpha.md", "gemini-embedding-001", "ctx-m", self.cc.PROMPT_VERSION, 120),
            ("docs/beta.md", "gemini-embedding-001", "ctx-m", self.cc.PROMPT_VERSION, 85),
            ("docs/gamma.md", "gemini-embedding-001", "ctx-m", self.cc.PROMPT_VERSION, 45),
        ])

        meta = dict(db.execute("SELECT key, value FROM meta"))
        db.close()
        self.assertEqual(meta["normalized"], "1")
        self.assertEqual(meta["context_embed_model"], "gemini-embedding-001")
        self.assertEqual(meta["context_embed_context_model"], "ctx-m")
        self.assertEqual(meta["context_embed_prompt_version"], self.cc.PROMPT_VERSION)
        self.assertEqual(meta["context_embed_rows"], "3")
        self.assertRegex(meta["updated_at"], r"^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$")
        first_updated_at = meta["updated_at"]

        # Repeat ingest is idempotent: 0 ingested, 0 rejected, updated_at unchanged
        code2, stdout2, stderr2 = self.run_ce(
            "ingest", "--index", self.index, "--predictions", pfile,
            "--embed-model", "gemini-embedding-001", "--context-model", "ctx-m",
        )
        self.assertEqual(code2, 0, stderr2)
        self.assertEqual(stdout2, "ingested: 0, rejected: 0, tokens in 250\n")
        db = sqlite3.connect(self.index)
        self.assertEqual(
            db.execute("SELECT value FROM meta WHERE key='updated_at'").fetchone()[0],
            first_updated_at,
        )
        db.close()

        # Also verify float32 packing
        f32_idx = self.work / "f32.sqlite"
        self.make_index(f32_idx, dim=4, dtype="float32")
        k32 = self.chunk_key("docs/alpha.md", index=f32_idx)
        p32 = self.work / "p32.jsonl"
        p32.write_text(
            json.dumps({"key": k32, "response": {"embedding": {"values": [3.0, 4.0, 0.0, 0.0]}, "tokenCount": 10}})
            + "\n",
            encoding="utf-8",
        )
        code3, stdout3, stderr3 = self.run_ce(
            "ingest", "--index", f32_idx, "--predictions", p32,
            "--embed-model", "gemini-embedding-001", "--context-model", "ctx-m",
        )
        self.assertEqual(code3, 0, stderr3)
        self.assertEqual(stdout3, "ingested: 1, rejected: 0, tokens in 10\n")
        db = sqlite3.connect(f32_idx)
        blob32 = db.execute("SELECT embedding FROM chunks WHERE path='docs/alpha.md'").fetchone()[0]
        db.close()
        self.assertEqual(len(blob32), 4 * 4)
        vec32 = struct.unpack("4f", blob32)
        self.assertAlmostEqual(vec32[0], 0.6, places=6)
        self.assertAlmostEqual(vec32[1], 0.8, places=6)

    def test_context_embed_ingest_rejects_bad_lines_and_counts_their_tokens(self):
        k_alpha = self.chunk_key("docs/alpha.md")
        k_beta = self.chunk_key("docs/beta.md")
        db = sqlite3.connect(self.index)
        before_alpha = db.execute("SELECT embedding FROM chunks WHERE path='docs/alpha.md'").fetchone()[0]
        db.close()

        lines = [
            "{not json",
            "[]",
            # Truthy status (still counts tokens!)
            json.dumps({
                "key": k_alpha,
                "status": "RESOURCE_EXHAUSTED",
                "response": {"embedding": {"values": [1.0, 0.0, 0.0, 0.0]}, "tokenCount": 11},
            }),
            # Invalid key format
            json.dumps({
                "key": "not-a-valid-key",
                "response": {"embedding": {"values": [1.0, 0.0, 0.0, 0.0]}, "tokenCount": 13},
            }),
            # Unmatched key
            json.dumps({
                "key": "docs/missing.md:1-2@" + "a" * 12,
                "response": {"embedding": {"values": [1.0, 0.0, 0.0, 0.0]}, "tokenCount": 17},
            }),
            # Wrong dimension
            json.dumps({
                "key": k_alpha,
                "response": {"embedding": {"values": [1.0, 0.0, 0.0]}, "tokenCount": 19},
            }),
            # Non-finite float (NaN)
            '{"key": "' + k_alpha + '", "response": {"embedding": {"values": [NaN, 1.0, 0.0, 0.0]}, "tokenCount": 23}}',
            # Non-finite float (Infinity)
            '{"key": "' + k_alpha + '", "response": {"embedding": {"values": [Infinity, 1.0, 0.0, 0.0]}, "tokenCount": 29}}',
            # Boolean in values
            json.dumps({
                "key": k_alpha,
                "response": {"embedding": {"values": [True, 1.0, 0.0, 0.0]}, "tokenCount": 31},
            }),
            # Zero-norm vector
            json.dumps({
                "key": k_alpha,
                "response": {"embedding": {"values": [0.0, 0.0, 0.0, 0.0]}, "tokenCount": 37},
            }),
            # Huge integer overflowing float conversion
            json.dumps({
                "key": k_alpha,
                "response": {"embedding": {"values": [10**400, 1.0, 0.0, 0.0]}, "tokenCount": 41},
            }),
            # One valid line to ensure mixed batch writes only valid rows
            json.dumps({
                "key": k_beta,
                "response": {"embedding": {"values": [0.0, 1.0, 0.0, 0.0]}, "tokenCount": 40},
            }),
        ]
        pfile = self.work / "bad.jsonl"
        pfile.write_text("\n".join(lines) + "\n", encoding="utf-8")

        code, stdout, stderr = self.run_ce(
            "ingest", "--index", self.index, "--predictions", pfile,
            "--embed-model", "gemini-embedding-001", "--context-model", "ctx-m",
        )
        self.assertEqual(code, 0, stderr)
        expected_tokens = 11 + 13 + 17 + 19 + 23 + 29 + 31 + 37 + 41 + 40
        self.assertEqual(stdout, f"ingested: 1, rejected: 11, tokens in {expected_tokens}\n")

        db = sqlite3.connect(self.index)
        after_alpha = db.execute("SELECT embedding FROM chunks WHERE path='docs/alpha.md'").fetchone()[0]
        done_paths = [r[0] for r in db.execute("SELECT path FROM context_embed_done")]
        db.close()
        self.assertEqual(after_alpha, before_alpha)
        self.assertEqual(done_paths, ["docs/beta.md"])

    def test_context_embed_refusals_sealed_source_unreadable_model_mismatch_and_usage(self):
        pfile = self.work / "empty.jsonl"
        pfile.write_text("", encoding="utf-8")

        # sealed_index (direct and symlink)
        release = self.tmp / "releases" / "0123456789abcdef"
        release.mkdir(parents=True)
        sealed = release / "index.sqlite"
        self.make_index(sealed)
        (release / "manifest.json").write_text("{}", encoding="utf-8")
        link = self.work / "sealed-link.sqlite"
        link.symlink_to(sealed)
        for target in (sealed, link):
            before = sealed.read_bytes()
            code, out, err = self.run_ce(
                "ingest", "--index", target, "--predictions", pfile,
                "--embed-model", "gemini-embedding-001", "--context-model", "ctx-m",
            )
            self.assertEqual((code, out), (2, ""))
            self.assertIn("context_embed: sealed_index:", err)
            self.assertEqual(sealed.read_bytes(), before)
        self.assertEqual(sorted(p.name for p in release.iterdir()), ["index.sqlite", "manifest.json"])

        # sealed_dir on requests --out
        code, out, err = self.run_ce(
            "requests", "--index", self.index, "--out", release / "req.jsonl", "--context-model", "ctx-m",
            "--corpus-root", self.corpus,
        )
        self.assertEqual((code, out), (2, ""))
        self.assertIn("context_embed: sealed_dir:", err)

        # source_index (direct and symlink)
        src_link = self.work / "src-link.sqlite"
        src_link.symlink_to(self.index)
        with mock.patch.object(self.builder, "DEFAULT_DB", self.index):
            for target in (self.index, src_link):
                code, out, err = self.run_ce(
                    "ingest", "--index", target, "--predictions", pfile,
                    "--embed-model", "gemini-embedding-001", "--context-model", "ctx-m",
                )
                self.assertEqual((code, out), (2, ""))
                self.assertIn("context_embed: source_index:", err)

        # model_mismatch
        code, out, err = self.run_ce(
            "ingest", "--index", self.index, "--predictions", pfile,
            "--embed-model", "other-embed-model", "--context-model", "ctx-m",
        )
        self.assertEqual((code, out), (2, ""))
        self.assertIn("context_embed: model_mismatch:", err)

        # index_unreadable: missing file, missing chunks, missing meta, bad dim, bad dtype
        code, out, err = self.run_ce(
            "ingest", "--index", self.work / "missing.sqlite", "--predictions", pfile,
            "--embed-model", "gemini-embedding-001", "--context-model", "ctx-m",
        )
        self.assertEqual((code, out), (2, ""))
        self.assertIn("context_embed: index_unreadable:", err)

        for label, sql in (
            ("no_chunks", "DROP TABLE chunks"),
            ("no_meta", "DROP TABLE meta"),
            ("bad_dim", "UPDATE meta SET value='0' WHERE key='dim'"),
            ("bad_dtype", "UPDATE meta SET value='int8' WHERE key='dtype'"),
            ("no_model", "DELETE FROM meta WHERE key='model'"),
        ):
            bad_db = self.work / f"{label}.sqlite"
            self.make_index(bad_db)
            conn = sqlite3.connect(bad_db)
            conn.execute(sql)
            conn.commit()
            conn.close()
            code, out, err = self.run_ce(
                "ingest", "--index", bad_db, "--predictions", pfile,
                "--embed-model", "gemini-embedding-001", "--context-model", "ctx-m",
            )
            self.assertEqual((code, out), (2, ""), label)
            self.assertIn("context_embed: index_unreadable:", err, label)

        # usage errors
        for argv in (
            [],
            ["bogus"],
            ["requests", "--index", self.index],
            ["requests", "--index", self.index, "--out", self.work / "x", "--context-model", "m", "--dim", "0"],
            ["requests", "--index", self.index, "--out", self.work / "x", "--context-model", "m", "--limit", "-1"],
            ["ingest", "--index", self.index, "--predictions", pfile, "--embed-model", "", "--context-model", "m"],
        ):
            code, out, err = self.run_ce(*argv)
            self.assertEqual((code, out), (2, ""), argv)
            self.assertIn("context_embed: usage:", err, argv)

    def test_context_embed_requests_refuses_out_source_index_and_same_as_index(self):
        self.add_context("docs/alpha.md", "Alpha ctx.", ["Q alpha?"])

        # --out resolving to DEFAULT_DB (direct and symlink)
        default_db = self.work / "default.sqlite"
        self.make_index(default_db)
        before_default = default_db.read_bytes()
        default_link = self.work / "default-link.sqlite"
        default_link.symlink_to(default_db)
        with mock.patch.object(self.builder, "DEFAULT_DB", default_db):
            for target in (default_db, default_link):
                code, out, err = self.run_ce(
                    "requests", "--index", self.index, "--out", target, "--context-model", "ctx-m",
                    "--corpus-root", self.corpus,
                )
                self.assertEqual((code, out), (2, ""))
                self.assertIn("context_embed: source_index:", err)
                self.assertEqual(default_db.read_bytes(), before_default)

        # --out resolving to --index (direct and symlink)
        before_index = self.index.read_bytes()
        idx_link = self.work / "idx-link.sqlite"
        idx_link.symlink_to(self.index)
        for target in (self.index, idx_link):
            code, out, err = self.run_ce(
                "requests", "--index", self.index, "--out", target, "--context-model", "ctx-m",
                "--corpus-root", self.corpus,
            )
            self.assertEqual((code, out), (2, ""))
            self.assertIn("context_embed: out_is_index:", err)
            self.assertEqual(self.index.read_bytes(), before_index)

    def test_context_embed_offline_and_stdlib_only(self):
        self.add_context("docs/alpha.md", "Alpha ctx.", ["Q alpha?"])
        out_file = self.work / "req.jsonl"
        pfile = self.work / "pred.jsonl"
        pfile.write_text(
            json.dumps({
                "key": self.chunk_key("docs/alpha.md"),
                "response": {"embedding": {"values": [1.0, 2.0, 3.0, 4.0]}, "tokenCount": 25},
            }) + "\n",
            encoding="utf-8",
        )
        with mock.patch("socket.socket", boom), mock.patch("socket.create_connection", boom), \
                mock.patch("subprocess.Popen", boom), mock.patch("subprocess.run", boom), \
                mock.patch("os.system", boom):
            c1, _, e1 = self.run_ce(
                "requests", "--index", self.index, "--out", out_file, "--context-model", "ctx-m",
                "--corpus-root", self.corpus,
            )
            c2, _, e2 = self.run_ce(
                "ingest", "--index", self.index, "--predictions", pfile,
                "--embed-model", "gemini-embedding-001", "--context-model", "ctx-m",
            )
        self.assertEqual(c1, 0, e1)
        self.assertEqual(c2, 0, e2)

        tree = ast.parse((ROOT / "tools/context_embed.py").read_text(encoding="utf-8"))
        names = {a.name.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
        names |= {n.module.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
        self.assertTrue(names <= set(sys.stdlib_module_names), names)
        self.assertFalse(names & {"socket", "subprocess", "urllib", "http"})


if __name__ == "__main__":
    unittest.main()
