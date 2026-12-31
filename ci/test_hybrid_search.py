"""Offline unit tests for Contextual Hybrid Semantic Search (tools/build_embeddings.py + tools/find.py --hybrid).

Uses a scratch copy of ci/fixtures/palantir/valid, synthetic SQLite vector DBs with normalized
768-dim float16/float32 blobs, and an injected mock query embedder -- zero network calls.
"""
import hashlib
import importlib.util
import io
import json
import math
import os
import pathlib
import random
import shutil
import socket
import sqlite3
import struct
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIXTURE = ROOT / "ci" / "fixtures" / "palantir" / "valid"
DOC = "palantir/docs/widgetry/ledger/overview.md"
RULES = "palantir/docs/widgetry/ledger/rules.md"
ANN = "palantir/docs/widgetry/announcements/2026-01.md"
TALK2 = "palantir/talks/fair2/fair2-01.md"
API = "palantir/docs/widgetry/api/v2/get-crate.md"
DIM = 768


def _load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _unit_basis(idx, dim=DIM):
    v = [0.0] * dim
    v[idx] = 1.0
    return v


def _mix(weights, dim=DIM):
    v = [0.0] * dim
    for idx, w in weights.items():
        v[idx] = w
    norm = math.sqrt(sum(x * x for x in v))
    return [x / norm for x in v]


class HybridSearchTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.find_mod = _load_module("ref_find", ROOT / "tools" / "find.py")
        cls.build_mod = _load_module("ref_build_embeddings", ROOT / "tools" / "build_embeddings.py")

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = pathlib.Path(tmp.name)
        env = mock.patch.dict(os.environ, {"CORPUS_RELEASES": str(self.root / "releases")})
        env.start()
        self.addCleanup(env.stop)
        shutil.copytree(FIXTURE, self.root, dirs_exist_ok=True)
        # Add a synthetic docs/ synthesis and youtube/ transcript for cross-root tests
        (self.root / "docs" / "rust").mkdir(parents=True, exist_ok=True)
        (self.root / "docs" / "rust" / "00-PLAYBOOK.md").write_text(
            "---\ntitle: Rust Playbook\ndate: \"2026-02-01\"\n---\n# Rust Playbook\n\n"
            "Zero-cost waiting agents suspend cleanly between tool turns.\n",
            encoding="utf-8",
        )
        (self.root / "youtube" / "demo").mkdir(parents=True, exist_ok=True)
        (self.root / "youtube" / "demo" / "2026-02-05-abc123.md").write_text(
            "---\ntitle: Agent Demo\nchannel: DemoChan\nupload_date: \"2026-02-05\"\n---\n"
            "# Agent Demo\n\n[00:00] Agents can pause and resume without burning compute.\n",
            encoding="utf-8",
        )
        self.db_path = self.root / "scratch-vectors.sqlite"
        self._build_synthetic_db()

    def _build_synthetic_db(self, db_path=None, dtype="float16", include_dtype_meta=True):
        target = self.db_path if db_path is None else db_path
        conn = self.build_mod.init_db(target, model="gemini-embedding-001", dim=DIM, dtype=dtype)
        if not include_dtype_meta:
            conn.execute("DELETE FROM meta WHERE key = 'dtype'")
        rows = [
            # Row 1: Palantir overview doc containing conflict + alias ("crate key")
            (
                DOC, "palantir", 1, 9, "Ledger overview › Fields", "documentation",
                "copied 2026-01-15", "a" * 64,
                "Every crate carries a crate key, chosen once and never reused.",
                self.build_mod.pack_vector(_unit_basis(0), dim=DIM, dtype=dtype),
            ),
            # Row 2: Palantir announcement with published date & conflict passage
            (
                ANN, "palantir", 6, 10, "Announcements › Crate keys renamed to yard keys", "announcement",
                "copied 2026-01-25", "b" * 64,
                "Crate keys are renamed to yard keys.",
                self.build_mod.pack_vector(_mix({0: 0.7, 1: 0.7}), dim=DIM, dtype=dtype),
            ),
            # Row 3: Synthetic docs synthesis + youtube transcript for conceptual Korean query
            (
                "docs/rust/00-PLAYBOOK.md", "docs", 5, 7, "Rust Playbook", "synthesis",
                "2026-02-01", "c" * 64,
                "Zero-cost waiting agents suspend cleanly between tool turns.",
                self.build_mod.pack_vector(_unit_basis(2), dim=DIM, dtype=dtype),
            ),
            (
                "youtube/demo/2026-02-05-abc123.md", "youtube", 6, 8, "Agent Demo", "transcript",
                "DemoChan, 2026-02-05", "d" * 64,
                "[00:00] Agents can pause and resume without burning compute.",
                self.build_mod.pack_vector(_mix({2: 0.8, 3: 0.6}), dim=DIM, dtype=dtype),
            ),
        ]
        rows = [r[:7] + (hashlib.sha256((self.root / r[0]).read_bytes()).hexdigest(),) + r[8:] for r in rows]
        conn.executemany(
            """
            INSERT INTO chunks(
                path, root, start_line, end_line, heading,
                source_class, doc_date, sha256, preview, embedding
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            rows,
        )
        conn.commit()
        conn.close()

    def test_contextual_chunking_invariants(self):
        manifest, dates = self.build_mod.load_root_records(self.root, "palantir")
        # 1. Contextual prefix format + exact 1-based line numbers
        sha, total_lines, chunks = self.build_mod.chunk_file(
            self.root, "palantir", DOC, manifest.get(DOC, {}), dates
        )
        self.assertEqual(len(sha), 64)
        self.assertTrue(chunks)
        c0 = chunks[0]
        self.assertTrue(1 <= c0["start_line"] <= c0["end_line"] <= total_lines)
        self.assertTrue(
            c0["embed_text"].startswith("[palantir | documentation | Ledger overview | "),
            c0["embed_text"][:120],
        )
        self.assertIn("copied 2026-01-15]", c0["embed_text"].splitlines()[0])

        # 2. Talks only index ## Transcript (never synthesized Summary/Key facts)
        _, _, talk_chunks = self.build_mod.chunk_file(
            self.root, "palantir", TALK2, manifest.get(TALK2, {}), dates
        )
        self.assertTrue(talk_chunks)
        for tc in talk_chunks:
            self.assertIn("Transcript", tc["heading"])
            self.assertGreaterEqual(tc["start_line"], 20)

        # 3. API pages strip JSON tail
        api_text = (self.root / API).read_text(encoding="utf-8")
        (self.root / API).write_text(api_text + '\n"secret_json_only_token": 1\n', encoding="utf-8")
        _, _, api_chunks = self.build_mod.chunk_file(
            self.root, "palantir", API, manifest.get(API, {}), dates
        )
        self.assertTrue(api_chunks)
        self.assertFalse(any("secret_json_only_token" in c["embed_text"] for c in api_chunks))

        # 4. Packed vectors default to L2-normalized 768-dim float16 blobs (with float32 opt-in)
        blob16 = self.build_mod.pack_vector([3.0, 4.0] + [0.0] * (DIM - 2), dim=DIM)
        self.assertEqual(len(blob16), DIM * 2)
        vals16 = struct.unpack(f"{DIM}e", blob16)
        self.assertAlmostEqual(vals16[0], 0.6, places=3)
        self.assertAlmostEqual(vals16[1], 0.8, places=3)
        self.assertAlmostEqual(sum(x * x for x in vals16), 1.0, places=3)

        blob32 = self.build_mod.pack_vector([3.0, 4.0] + [0.0] * (DIM - 2), dim=DIM, dtype="float32")
        self.assertEqual(len(blob32), DIM * 4)
        vals32 = struct.unpack(f"{DIM}f", blob32)
        self.assertAlmostEqual(vals32[0], 0.6, places=5)
        self.assertAlmostEqual(vals32[1], 0.8, places=5)
        self.assertAlmostEqual(sum(x * x for x in vals32), 1.0, places=5)

    def test_pure_semantic_korean_query_preserves_conflicts_aliases_and_checklist(self):
        # Korean query has 0 lexical hits in English fixture, but hits DOC + ANN semantically
        code, out = self.find_mod.find_hybrid(
            self.root,
            [["한글", "개념", "질의"]],
            cap=5,
            root_name="palantir",
            vector_db=self.db_path,
            embed_fn=lambda _q: _unit_basis(0),
        )
        self.assertEqual(code, 0, out)
        self.assertIn("0 lexical, 2 semantic", out)
        self.assertIn(DOC + ":1-9", out)
        self.assertIn("conflict language-data.crate-key-name:", out)
        self.assertIn("[this hit]", out)
        self.assertIn("also known as: yard key (formerly crate key;", out)
        self.assertIn("published: 2026-01-20", out)
        self.assertIn("answer checklist: the answer form of palantir/START.md", out)
        self.assertIn("conflict language-data.crate-key-name: name both values", out)
        self.assertIn("give both names: yard key (formerly crate key)", out)
        self.assertIn("re-read each cited range: copy every qualifier", out)

    def test_rrf_boosts_hit_present_in_both_lexical_and_semantic(self):
        # Query "crate key" matches DOC and ANN lexically; give ANN semantic rank #1 and DOC rank #2
        # Both should show lex=# and sem=# and RRF > single-channel 1/61
        code, out = self.find_mod.find_hybrid(
            self.root,
            [["crate", "key"]],
            cap=5,
            root_name="palantir",
            vector_db=self.db_path,
            embed_fn=lambda _q: _mix({0: 0.7, 1: 0.7}),
        )
        self.assertEqual(code, 0, out)
        self.assertIn("registry: what palantir/index/ records on these words", out)
        self.assertIn("lex=#", out)
        self.assertIn("sem=#", out)
        self.assertIn("cos=", out)
        # Verify RRF fused score exceeds single-channel max (1/61 = 0.01639)
        self.assertRegex(out, r"rrf=0\.03[0-9]{2}")

    def test_cross_root_default_surfaces_synthesis_and_transcript_with_classes_warning(self):
        code, out = self.find_mod.find_hybrid(
            self.root,
            [["비용", "없이", "대기"]],
            cap=2,
            root_name="all",
            vector_db=self.db_path,
            embed_fn=lambda _q: _unit_basis(2),
        )
        self.assertEqual(code, 0, out)
        self.assertIn("docs/rust/00-PLAYBOOK.md:", out)
        self.assertIn("synthesis", out)
        self.assertIn("youtube/demo/2026-02-05-abc123.md:", out)
        self.assertIn("transcript", out)
        self.assertIn("classes here: synthesis, transcript only, no documentation hit:", out)

    def test_cli_main_with_injected_embedder_and_missing_db(self):
        buf_out, buf_err = io.StringIO(), io.StringIO()
        # Missing DB returns exit code 2
        with redirect_stdout(buf_out), redirect_stderr(buf_err):
            code = self.find_mod.main(
                ["--hybrid", "--vector-db", str(self.root / "nonexistent.sqlite"), "crate"],
                root=self.root,
                embed_fn=lambda _q: _unit_basis(0),
            )
        self.assertEqual(code, 2)
        self.assertIn("vector DB not found", buf_err.getvalue())

        # Verify announced: note fires on a documentation page linked by an announcement
        (self.root / "palantir/docs/widgetry/announcements/2026-03.md").write_text(
            "# Announcements\n\n## Overview GA\n\nDate published: 2026-03-02\n\n"
            "See [overview](/widgetry/ledger/overview/).\n",
            encoding="utf-8",
        )
        code, out = self.find_mod.find_hybrid(
            self.root,
            [["개념검색"]],
            cap=3,
            root_name="palantir",
            vector_db=self.db_path,
            embed_fn=lambda _q: _unit_basis(0),
        )
        self.assertEqual(code, 0, out)
        self.assertIn("announced: palantir/docs/widgetry/announcements/2026-03.md:3-7 (2026-03-02)", out)
        self.assertIn("give the date it became GA/available:", out)

    def test_single_quoted_natural_language_query_triggers_registry_and_relaxed_lexical(self):
        # Quoted string where the words do not appear adjacently in the same doc
        code, out = self.find_mod.find_hybrid(
            self.root,
            [["crate", "key", "renamed"]],
            cap=5,
            root_name="palantir",
            vector_db=self.db_path,
            embed_fn=lambda _q: _mix({0: 0.7, 1: 0.7}),
        )
        self.assertEqual(code, 0, out)
        self.assertIn("registry: what palantir/index/ records on these words", out)
        self.assertIn("conflict language-data.crate-key-name:", out)
        self.assertIn("lex=#", out)
        self.assertIn("sem=#", out)


    def test_vector_backend_abstraction_and_custom_stage3_dropin(self):
        # Default "sqlite" backend resolves to SqliteNumpyBackend (a VectorBackend subclass)
        backend = self.find_mod.get_vector_backend("sqlite", vector_db=self.db_path)
        self.assertIsInstance(backend, self.find_mod.VectorBackend)
        self.assertIsInstance(backend, self.find_mod.SqliteNumpyBackend)
        self.assertEqual(backend.name, "sqlite")

        res = backend.search(_unit_basis(0), "palantir", top_k=5)
        self.assertEqual(len(res), 2)
        self.assertEqual(res[0][1]["path"], DOC)
        self.assertEqual(backend.last_stats["backend"], "sqlite")
        self.assertEqual(backend.last_stats["chunks"], 2)
        self.assertEqual(backend.last_stats["dtypes"], ("float16",))
        self.assertIsNone(backend.last_stats["scale_warning"])

        with self.assertRaises(ValueError):
            self.find_mod.get_vector_backend("nonexistent_backend", vector_db=self.db_path)

        # Custom Stage 3 drop-in (e.g. pgvector / usearch) plugs into find_hybrid without touching CLI/RRF/START.md
        doc_sha = hashlib.sha256((self.root / DOC).read_bytes()).hexdigest()
        class MockStage3Backend(self.find_mod.VectorBackend):
            name = "mock-pgvector"

            def __init__(self):
                self.calls = []

            def search(self, q_vec, root_name, top_k=120):
                self.calls.append((len(q_vec), root_name, top_k))
                return [(
                    0.995,
                    {
                        "id": 99, "path": DOC, "root": "palantir", "start_line": 1, "end_line": 9,
                        "heading": "Ledger overview › Fields", "source_class": "documentation",
                        "doc_date": "copied 2026-01-15",
                        "sha256": doc_sha,
                        "preview": "Every crate carries a crate key, chosen once and never reused.",
                    },
                )]

        custom = MockStage3Backend()
        code, out = self.find_mod.find_hybrid(
            self.root,
            [["개념질의"]],
            cap=3,
            root_name="palantir",
            embed_fn=lambda _q: _unit_basis(0),
            backend=custom,
        )
        self.assertEqual(code, 0, out)
        self.assertEqual(len(custom.calls), 1)
        self.assertIn(DOC + ":1-9", out)
        self.assertIn("conflict language-data.crate-key-name:", out)
        self.assertIn("answer checklist: the answer form of palantir/START.md", out)

    def test_float16_repack_halves_blob_size_and_preserves_ranking_and_cosine_parity(self):
        # Build a 64-chunk float32 DB with deterministic random unit vectors (distinct cosine scores)
        f32_db = self.root / "repack-test.sqlite"
        rng = random.Random(20261208)

        def rand_unit():
            v = [rng.gauss(0.0, 1.0) for _ in range(DIM)]
            n = math.sqrt(sum(x * x for x in v))
            return [x / n for x in v]

        query_vec = rand_unit()
        conn = self.build_mod.init_db(f32_db, model="gemini-embedding-001", dim=DIM, dtype="float32")
        rows = []
        for idx in range(64):
            # Mix query_vec with orthogonal noise at descending weights so top-10 ranking is well-separated
            noise = rand_unit()
            w = max(0.05, 0.95 - idx * 0.012)
            raw = [w * q + (1.0 - w) * n for q, n in zip(query_vec, noise)]
            blob = self.build_mod.pack_vector(raw, dim=DIM, dtype="float32")
            self.assertEqual(len(blob), DIM * 4)
            rows.append((
                DOC if idx % 2 == 0 else ANN,
                "palantir",
                idx + 1,
                idx + 2,
                f"Heading {idx}",
                "documentation",
                "copied 2026-01-15",
                f"{idx:064x}",
                f"Preview {idx}",
                blob,
            ))
        conn.executemany(
            """
            INSERT INTO chunks(
                path, root, start_line, end_line, heading,
                source_class, doc_date, sha256, preview, embedding
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            rows,
        )
        conn.commit()
        conn.close()

        before_backend = self.find_mod.SqliteNumpyBackend(f32_db)
        before_res = before_backend.search(query_vec, "all", top_k=15)
        self.assertEqual(before_backend.last_stats["dtypes"], ("float32",))
        before_size = f32_db.stat().st_size

        # Run --repack-float16 via CLI main() with TokenProvider hard-blocked to prove $0 API calls
        buf_out, buf_err = io.StringIO(), io.StringIO()
        with mock.patch.object(
            self.build_mod.TokenProvider, "_fetch", side_effect=AssertionError("must not call API")
        ):
            with redirect_stdout(buf_out), redirect_stderr(buf_err):
                rc = self.build_mod.main(["--repack-float16", "--db", str(f32_db)])
        self.assertEqual(rc, 0, buf_err.getvalue())
        self.assertIn("64 converted, 0 already float16", buf_out.getvalue())
        self.assertIn("$0.00 API calls", buf_out.getvalue())

        # Verify blob sizes halved (3072 -> 1536), meta dtype updated, and DB file shrank significantly
        after_size = f32_db.stat().st_size
        self.assertLess(after_size, before_size * 0.65)
        check_conn = sqlite3.connect(str(f32_db))
        try:
            meta = dict(check_conn.execute("SELECT key, value FROM meta").fetchall())
            self.assertEqual(meta.get("dtype"), "float16")
            lengths = {row[0] for row in check_conn.execute("SELECT LENGTH(embedding) FROM chunks").fetchall()}
            self.assertEqual(lengths, {DIM * 2})
        finally:
            check_conn.close()

        # Verify top-k ranking and >0.999 cosine parity vs float32
        after_backend = self.find_mod.SqliteNumpyBackend(f32_db)
        after_res = after_backend.search(query_vec, "all", top_k=15)
        self.assertEqual(after_backend.last_stats["dtypes"], ("float16",))
        self.assertEqual([r["id"] for _, r in after_res], [r["id"] for _, r in before_res])
        for (s_before, _), (s_after, _) in zip(before_res, after_res):
            self.assertLess(abs(s_before - s_after), 0.001)

        # Idempotent second run converts 0 rows
        buf_out2 = io.StringIO()
        with redirect_stdout(buf_out2):
            rc2 = self.build_mod.main(["--repack-float16", "--db", str(f32_db)])
        self.assertEqual(rc2, 0)
        self.assertIn("0 converted, 64 already float16", buf_out2.getvalue())

    def test_legacy_float32_and_mixed_dtype_db_backward_compatibility(self):
        # Legacy DB: float32 blobs and NO "dtype" key in meta table
        legacy_db = self.root / "legacy-f32.sqlite"
        self._build_synthetic_db(db_path=legacy_db, dtype="float32", include_dtype_meta=False)

        backend = self.find_mod.SqliteNumpyBackend(legacy_db)
        res = backend.search(_unit_basis(0), "palantir", top_k=5)
        self.assertEqual(len(res), 2)
        self.assertEqual(res[0][1]["path"], DOC)
        self.assertAlmostEqual(res[0][0], 1.0, places=5)
        self.assertEqual(backend.last_stats["dtypes"], ("float32",))

        code, out = self.find_mod.find_hybrid(
            self.root,
            [["한글", "질의"]],
            cap=5,
            root_name="palantir",
            vector_db=legacy_db,
            embed_fn=lambda _q: _unit_basis(0),
        )
        self.assertEqual(code, 0, out)
        self.assertIn(DOC + ":1-9", out)
        self.assertIn("conflict language-data.crate-key-name:", out)

        # Append a new float16 chunk into the same legacy DB and verify mixed-dtype scan works
        conn = sqlite3.connect(str(legacy_db))
        conn.execute(
            """
            INSERT INTO chunks(
                path, root, start_line, end_line, heading,
                source_class, doc_date, sha256, preview, embedding
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                RULES, "palantir", 1, 5, "Ledger rules", "documentation",
                "copied 2026-01-15", hashlib.sha256((self.root / RULES).read_bytes()).hexdigest(), "Rules preview",
                self.build_mod.pack_vector(_unit_basis(4), dim=DIM, dtype="float16"),
            ),
        )
        conn.commit()
        conn.close()

        mixed_res = backend.search(_unit_basis(4), "palantir", top_k=5)
        self.assertEqual(mixed_res[0][1]["path"], RULES)
        self.assertAlmostEqual(mixed_res[0][0], 1.0, places=3)
        self.assertEqual(backend.last_stats["dtypes"], ("float16", "float32"))

    def test_scale_warning_telemetry_triggers_on_env_thresholds(self):
        # Default thresholds (150k chunks / 800 ms) produce zero stderr output
        err_default = io.StringIO()
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("CORPUS_VECTOR_WARN_CHUNKS", None)
            os.environ.pop("CORPUS_VECTOR_WARN_MS", None)
            with redirect_stderr(err_default):
                code, out = self.find_mod.find_hybrid(
                    self.root,
                    [["한글", "질의"]],
                    cap=5,
                    root_name="palantir",
                    vector_db=self.db_path,
                    embed_fn=lambda _q: _unit_basis(0),
                )
        self.assertEqual(code, 0, out)
        self.assertEqual(err_default.getvalue(), "")

        # Lowering CORPUS_VECTOR_WARN_CHUNKS=2 emits a single stderr scale_warning without altering stdout
        err_warn = io.StringIO()
        with mock.patch.dict(os.environ, {"CORPUS_VECTOR_WARN_CHUNKS": "2"}):
            with redirect_stderr(err_warn):
                code2, out2 = self.find_mod.find_hybrid(
                    self.root,
                    [["한글", "질의"]],
                    cap=5,
                    root_name="palantir",
                    vector_db=self.db_path,
                    embed_fn=lambda _q: _unit_basis(0),
                )
        self.assertEqual(code2, 0, out2)
        self.assertEqual(out2, out)
        warn_lines = [ln for ln in err_warn.getvalue().splitlines() if ln.strip()]
        self.assertEqual(len(warn_lines), 1)
        self.assertIn("scale_warning", warn_lines[0])
        self.assertIn("pgvector", warn_lines[0])
        self.assertNotIn("scale_warning", out2)

        # Lowering CORPUS_VECTOR_WARN_MS=0 triggers latency threshold telemetry on SqliteNumpyBackend
        err_ms = io.StringIO()
        backend = self.find_mod.SqliteNumpyBackend(self.db_path)
        with mock.patch.dict(os.environ, {"CORPUS_VECTOR_WARN_MS": "0"}):
            with redirect_stderr(err_ms):
                backend.search(_unit_basis(0), "all", top_k=4)
        self.assertEqual(backend.last_stats["chunks"], 4)
        self.assertGreaterEqual(backend.last_stats["scan_ms"], 0.0)
        self.assertIsNotNone(backend.last_stats["scale_warning"])
        self.assertIn("scale_warning", err_ms.getvalue())


class HybridFtsLegTest(unittest.TestCase):
    IDENT = "0123456789abcdef"
    CONTEXT = {"model": "m", "prompt_version": "p1-7a091b0d", "rows": 4, "context_rows": 4}

    @classmethod
    def setUpClass(cls):
        cls.find_mod = _load_module("ref_find_fts_leg", ROOT / "tools" / "find.py")
        cls.build_mod = _load_module("ref_build_fts_leg", ROOT / "tools" / "build_embeddings.py")

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = pathlib.Path(tmp.name) / "corpus"
        self.releases = pathlib.Path(tmp.name) / "releases"
        shutil.copytree(FIXTURE, self.root, dirs_exist_ok=True)
        (self.root / "docs" / "rust").mkdir(parents=True, exist_ok=True)
        (self.root / "docs" / "rust" / "00-PLAYBOOK.md").write_text(
            "---\ntitle: Rust Playbook\ndate: \"2026-02-01\"\n---\n# Rust Playbook\n\n"
            "Zero-cost waiting agents suspend cleanly between tool turns.\n",
            encoding="utf-8",
        )
        (self.root / "youtube" / "demo").mkdir(parents=True, exist_ok=True)
        (self.root / "youtube" / "demo" / "2026-02-05-abc123.md").write_text(
            "---\ntitle: Agent Demo\nchannel: DemoChan\nupload_date: \"2026-02-05\"\n---\n"
            "# Agent Demo\n\n[00:00] Agents can pause and resume without burning compute.\n",
            encoding="utf-8",
        )
        self.db_path = self._build_index(pathlib.Path(tmp.name) / "index.sqlite")

    def _sha(self, rel):
        return hashlib.sha256((self.root / rel).read_bytes()).hexdigest()

    def _build_index(self, target, with_fts=True, extra_fts_rows=()):
        conn = self.build_mod.init_db(target, model="gemini-embedding-001", dim=DIM, dtype="float16")
        doc_sha = self._sha(DOC)
        ann_sha = self._sha(ANN)
        playbook_rel = "docs/rust/00-PLAYBOOK.md"
        yt_rel = "youtube/demo/2026-02-05-abc123.md"
        pb_sha = self._sha(playbook_rel)
        yt_sha = self._sha(yt_rel)
        chunks = [
            (DOC, "palantir", 1, 9, "Ledger overview › Fields", "documentation",
             "copied 2026-01-15", doc_sha,
             "Every crate carries a crate key, chosen once and never reused.",
             self.build_mod.pack_vector(_unit_basis(0), dim=DIM, dtype="float16")),
            (ANN, "palantir", 6, 10, "Announcements › Crate keys renamed to yard keys", "announcement",
             "copied 2026-01-25", ann_sha,
             "Crate keys are renamed to yard keys.",
             self.build_mod.pack_vector(_mix({0: 0.7, 1: 0.7}), dim=DIM, dtype="float16")),
            (playbook_rel, "docs", 5, 7, "Rust Playbook", "synthesis",
             "2026-02-01", pb_sha,
             "Zero-cost waiting agents suspend cleanly between tool turns.",
             self.build_mod.pack_vector(_unit_basis(2), dim=DIM, dtype="float16")),
            (yt_rel, "youtube", 6, 8, "Agent Demo", "transcript",
             "DemoChan, 2026-02-05", yt_sha,
             "[00:00] Agents can pause and resume without burning compute.",
             self.build_mod.pack_vector(_mix({2: 0.8, 3: 0.6}), dim=DIM, dtype="float16")),
        ]
        conn.executemany(
            "INSERT INTO chunks(path, root, start_line, end_line, heading, source_class, doc_date,"
            " sha256, preview, embedding) VALUES (?,?,?,?,?,?,?,?,?,?)",
            chunks,
        )
        if with_fts:
            conn.execute(
                "CREATE VIRTUAL TABLE chunk_fts USING fts5("
                "path UNINDEXED, start_line UNINDEXED, end_line UNINDEXED, "
                "sha256 UNINDEXED, source_class UNINDEXED, doc_date UNINDEXED, "
                "heading, body, context, questions, "
                "tokenize='unicode61 remove_diacritics 2')"
            )
            fts_rows = [
                (DOC, 1, 9, doc_sha, "documentation", "copied 2026-01-15",
                 "Ledger overview › Fields",
                 "Every crate carries a crate key, chosen once and never reused. The stamp is written by the yard clerk.",
                 "Explains crate key identity and ledger rules.",
                 "who writes the zebrafinch"),
                (ANN, 6, 10, ann_sha, "announcement", "copied 2026-01-25",
                 "Announcements › Crate keys renamed to yard keys",
                 "Crate keys are renamed to yard keys.",
                 "Announcement renaming crate key to yard key.",
                 "when were crate keys renamed"),
                (playbook_rel, 5, 7, pb_sha, "synthesis", "2026-02-01",
                 "Rust Playbook",
                 "Zero-cost waiting agents suspend cleanly between tool turns.",
                 "Synthesis note about suspending agents.",
                 "how do agents wait without cost"),
                (yt_rel, 6, 8, yt_sha, "transcript", "DemoChan, 2026-02-05",
                 "Agent Demo",
                 "Agents can pause and resume without burning compute.",
                 "Video demo of pausing agents.",
                 "can agents pause and resume"),
            ] + list(extra_fts_rows)
            conn.executemany("INSERT INTO chunk_fts VALUES (?,?,?,?,?,?,?,?,?,?)", fts_rows)
        conn.commit()
        conn.close()
        return target

    def _serve(self, index_path, context=True, withdrawn=()):
        d = self.releases / self.IDENT
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True)
        m = {
            "schema": 1, "release_id": self.IDENT, "corpus_commit": "a" * 40,
            "sums_sha256": "b" * 64,
            "index": {"file": "index.sqlite", "bytes": 0, "sha256": "c" * 64},
            "recipe": {"model": "gemini-embedding-001", "dim": DIM, "dtype": "float16",
                       "index_schema": 1, "builder_sha256": "d" * 64},
            "counts": {"files": 4, "chunks": 4, "by_root": {}, "by_class": {}},
            "coverage": {"stale": [], "unindexed": []}, "eval": None, "parent": None,
            "built_at": "2026-01-01T00:00:00Z",
            "withdrawn": [{"item": "x", "path": p, "ruling": "withdraw", "reason": "x"}
                          for p in sorted(withdrawn)],
        }
        if context:
            m["recipe"]["context"] = self.CONTEXT
        (d / "manifest.json").write_text(json.dumps(m), encoding="utf-8")
        shutil.copy2(index_path, d / "index.sqlite")
        (self.releases / "current.json").write_text(json.dumps({
            "release_id": self.IDENT, "previous": None,
            "switched_at": "2026-01-01T00:00:00Z", "not_after": None,
        }), encoding="utf-8")

    def _run_main(self, argv, embed_fn=None):
        raw_out = io.BytesIO()
        out = io.TextIOWrapper(raw_out, encoding="utf-8")
        err = io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = self.find_mod.main(
                argv, root=self.root,
                embed_fn=embed_fn or (lambda _q: _mix({0: 0.7, 1: 0.7})),
                releases=self.releases,
            )
        out.flush()
        return code, raw_out.getvalue().decode("utf-8"), err.getvalue()

    def test_fts_leg_uses_chunk_fts_and_fuses_with_sqlite_vector(self):
        self._serve(self.db_path, context=True)
        with mock.patch.object(
            self.find_mod, "_collect_hybrid_lexical",
            side_effect=AssertionError("must not call file scan"),
        ):
            code, out, err = self._run_main(["--hybrid", "--root", "palantir", "crate", "key"])
        self.assertEqual(code, 0, err)
        self.assertIn("lexical fts", out)
        self.assertNotIn("lexical scan", out)
        self.assertIn("lex=#", out)
        self.assertIn("sem=#", out)
        self.assertIn("cos=", out)
        self.assertRegex(out, r"rrf=0\.03[0-9]{2}")
        self.assertIn("conflict language-data.crate-key-name:", out)
        self.assertIn("also known as: yard key", out)
        self.assertIn("published: 2026-01-20", out)
        self.assertIn("answer checklist: the answer form of palantir/START.md", out)
        self.assertNotIn("docs/rust/00-PLAYBOOK.md", out)
        self.assertNotIn("youtube/demo/2026-02-05-abc123.md", out)

        # Term appearing only in chunk_fts context/questions still hits via FTS leg
        with mock.patch.object(
            self.find_mod, "_collect_hybrid_lexical",
            side_effect=AssertionError("must not call file scan"),
        ):
            code2, out2, err2 = self._run_main(["--hybrid", "--root", "palantir", "zebrafinch"])
        self.assertEqual(code2, 0, err2)
        self.assertIn("lexical fts", out2)
        self.assertIn(DOC + ":1-9", out2)

    def test_fts_leg_works_with_pg_vector_backend_and_explicit_vector_db(self):
        self._serve(self.db_path, context=True)
        doc_sha = self._sha(DOC)

        class FakePgBackend(self.find_mod.VectorBackend):
            name = "pg"

            def search(self, q_vec, root_name, top_k=120):
                return [(0.95, {
                    "id": 1, "path": DOC, "root": "palantir", "start_line": 1, "end_line": 9,
                    "heading": "Ledger overview › Fields", "source_class": "documentation",
                    "doc_date": "copied 2026-01-15", "sha256": doc_sha,
                    "preview": "Every crate carries a crate key.",
                })]

        with mock.patch.object(
            self.find_mod, "_collect_hybrid_lexical",
            side_effect=AssertionError("must not call file scan"),
        ), mock.patch.object(
            self.find_mod, "get_vector_backend", return_value=FakePgBackend()
        ):
            code, out, err = self._run_main(["--hybrid", "--vector-backend", "pg", "--root", "palantir", "crate", "key"])
        self.assertEqual(code, 0, err)
        self.assertIn("lexical fts", out)
        self.assertIn("lex=#", out)
        self.assertIn("sem=#", out)
        self.assertRegex(out, r"rrf=0\.03[0-9]{2}")

        # Explicit sqlite --vector-db without chunk_fts still takes lexical leg from served release
        vec_only = self.root.parent / "vec-only.sqlite"
        self._build_index(vec_only, with_fts=False)
        with mock.patch.object(
            self.find_mod, "_collect_hybrid_lexical",
            side_effect=AssertionError("must not call file scan"),
        ):
            code2, out2, err2 = self._run_main(
                ["--hybrid", "--vector-db", str(vec_only), "--root", "palantir", "zebrafinch"]
            )
        self.assertEqual(code2, 0, err2)
        self.assertIn("lexical fts", out2)
        self.assertIn(DOC + ":1-9", out2)

    def test_fts_leg_drops_stale_and_withdrawn_and_cuts_at_top_k(self):
        extra = [
            (RULES, 1, 5, "0" * 64, "documentation", "copied 2026-01-15",
             "Ledger rules", "crate key stale body", "stale context", "stale question"),
        ]
        # Add 125 matching rows for DOC so FTS leg must cut at max(cap * 6, 120) = 120 for cap=5
        doc_sha = self._sha(DOC)
        for i in range(125):
            extra.append((
                DOC, 1, 9, doc_sha, "documentation", "copied 2026-01-15",
                f"Section {i}", "manyhits token body", "ctx", "q",
            ))
        idx_path = self.root.parent / "index-stale-cap.sqlite"
        self._build_index(idx_path, with_fts=True, extra_fts_rows=extra)
        self._serve(idx_path, context=True, withdrawn=(ANN,))

        code, out, err = self._run_main(["--hybrid", "--root", "palantir", "--max", "5", "crate", "key"])
        self.assertEqual(code, 0, err)
        self.assertIn("lexical fts", out)
        self.assertIn("1 stale rows dropped", out)
        # ANN withdrawn in both FTS leg and vector leg
        self.assertIn("withdrawn hits dropped", out)
        self.assertNotIn(ANN + ":6-10 ·", out)
        self.assertNotIn(RULES, out)

        code2, out2, err2 = self._run_main(
            ["--hybrid", "--root", "palantir", "--max", "5", "manyhits"],
            embed_fn=lambda _q: _unit_basis(9),
        )
        self.assertEqual(code2, 0, err2)
        self.assertIn("(120 lexical,", out2)
        self.assertIn("lexical fts", out2)

        # Empty FTS result (no match in chunk_fts, no matching vector rows) does not fall back to scan
        empty_vec = self.root.parent / "empty-vec.sqlite"
        conn = self.build_mod.init_db(empty_vec, model="gemini-embedding-001", dim=DIM, dtype="float16")
        conn.commit()
        conn.close()
        with mock.patch.object(
            self.find_mod, "_collect_hybrid_lexical",
            side_effect=AssertionError("must not fall back to scan on empty FTS hits"),
        ):
            code3, out3, err3 = self._run_main(
                ["--hybrid", "--vector-db", str(empty_vec), "--root", "palantir", "nonexistenttokenxyz"]
            )
        self.assertEqual(code3, 1, err3)
        self.assertIn("lexical fts", out3)

    def test_fts_leg_fallbacks_to_scan_without_release_context_or_table(self):
        # 1. No release at all -> lexical scan
        code, out, err = self._run_main(
            ["--hybrid", "--vector-db", str(self.db_path), "--root", "palantir", "crate", "key"]
        )
        self.assertEqual(code, 0, err)
        self.assertIn("lexical scan", out)

        # 2. Release without context in recipe -> lexical scan
        self._serve(self.db_path, context=False)
        code2, out2, err2 = self._run_main(["--hybrid", "--root", "palantir", "crate", "key"])
        self.assertEqual(code2, 0, err2)
        self.assertIn("lexical scan", out2)

        # 3. Release with context in recipe but without chunk_fts table -> lexical scan
        no_fts = self.root.parent / "no-fts.sqlite"
        self._build_index(no_fts, with_fts=False)
        self._serve(no_fts, context=True)
        code3, out3, err3 = self._run_main(["--hybrid", "--root", "palantir", "crate", "key"])
        self.assertEqual(code3, 0, err3)
        self.assertIn("lexical scan", out3)

        # 4. --scan with --hybrid is still refused with exit 2
        code4, out4, err4 = self._run_main(["--hybrid", "--scan", "--root", "palantir", "crate"])
        self.assertEqual(code4, 2)
        self.assertEqual(out4, "")

    def test_fts_leg_opens_no_socket_and_starts_no_process(self):
        self._serve(self.db_path, context=True)
        with mock.patch.object(socket, "socket", side_effect=AssertionError("socket opened")), \
             mock.patch.object(socket, "create_connection", side_effect=AssertionError("connection opened")), \
             mock.patch.object(subprocess, "Popen", side_effect=AssertionError("process started")), \
             mock.patch.object(subprocess, "run", side_effect=AssertionError("process started")):
            code, out, err = self._run_main(["--hybrid", "--root", "palantir", "crate", "key"])
        self.assertEqual(code, 0, err)
        self.assertIn("lexical fts", out)

    def test_fts_leg_deduplicates_stale_rows_across_legs_and_caps_scan_count(self):
        stale_sha = "0" * 64
        extra = [
            (RULES, 1, 5, stale_sha, "documentation", "copied 2026-01-15",
             "Ledger rules", "crate key stale body", "stale context", "stale question"),
        ]
        idx_path = self.root.parent / "index-stale-dedup.sqlite"
        self._build_index(idx_path, with_fts=True, extra_fts_rows=extra)
        self._serve(idx_path, context=True)

        class StaleVecBackend(self.find_mod.VectorBackend):
            name = "fake"

            def search(self, q_vec, root_name, top_k=120):
                return [
                    # Same (path, start_line, end_line) as FTS stale row -> counted once
                    (0.99, {"id": 10, "path": RULES, "root": "palantir", "start_line": 1, "end_line": 5,
                            "heading": "Ledger rules", "source_class": "documentation",
                            "doc_date": "copied 2026-01-15", "sha256": stale_sha, "preview": "stale"}),
                    # Distinct stale chunk on the same file -> counted as a second stale row
                    (0.95, {"id": 11, "path": RULES, "root": "palantir", "start_line": 6, "end_line": 10,
                            "heading": "Ledger rules", "source_class": "documentation",
                            "doc_date": "copied 2026-01-15", "sha256": stale_sha, "preview": "stale2"}),
                ]

        with mock.patch.object(self.find_mod, "get_vector_backend", return_value=StaleVecBackend()):
            code, out, err = self._run_main(
                ["--hybrid", "--vector-backend", "pg", "--root", "palantir", "--max", "5", "crate", "key"]
            )
        self.assertEqual(code, 0, err)
        self.assertIn("lexical fts", out)
        self.assertIn("2 stale rows dropped", out)

        # Single overlapping stale chunk in both legs -> counted once (1, not 2)
        class SingleOverlapStaleBackend(self.find_mod.VectorBackend):
            name = "fake"

            def search(self, q_vec, root_name, top_k=120):
                return [
                    (0.99, {"id": 10, "path": RULES, "root": "palantir", "start_line": 1, "end_line": 5,
                            "heading": "Ledger rules", "source_class": "documentation",
                            "doc_date": "copied 2026-01-15", "sha256": stale_sha, "preview": "stale"}),
                ]

        with mock.patch.object(self.find_mod, "get_vector_backend", return_value=SingleOverlapStaleBackend()):
            code2, out2, err2 = self._run_main(
                ["--hybrid", "--vector-backend", "pg", "--root", "palantir", "--max", "5", "crate", "key"]
            )
        self.assertEqual(code2, 0, err2)
        self.assertIn("lexical fts", out2)
        self.assertIn("1 stale rows dropped", out2)

        # Scan mode also cuts lex_hits to max(cap * 6, 120) before the summary head line
        self._serve(self.db_path, context=False)
        many_scan = [
            {"rel": DOC, "a": 0, "b": 8, "i": 0, "on_line": 1, "title": 0, "head": 0,
             "density": 0.0, "cls": "documentation", "date": "copied 2026-01-15", "count": 9,
             "source": None, "path": "Ledger", "line": f"hit {idx}", "matched_terms": 1, "spec_score": 0}
            for idx in range(135)
        ]
        with mock.patch.object(self.find_mod, "_collect_hybrid_lexical", return_value=(many_scan, 1)):
            code3, out3, err3 = self._run_main(["--hybrid", "--root", "palantir", "--max", "5", "crate", "key"])
        self.assertEqual(code3, 0, err3)
        self.assertIn("lexical scan", out3)
        self.assertIn("(120 lexical,", out3)


class ChunksOnlyIndexTests(unittest.TestCase):
    """Tests for tools/build_embeddings.py --chunks-only and zero-vector handling (specs/corpus.md R46)."""

    def _load(self, name):
        import importlib.util
        spec = importlib.util.spec_from_file_location(f"test_co_{name}", ROOT / "tools" / f"{name}.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod

    def _make_corpus_and_prev_db(self, tmp):
        import struct
        corpus = tmp / "corpus"
        (corpus / "docs").mkdir(parents=True)
        files = {
            "docs/unchanged.md": "# Unchanged\n\nAlpha stable token stays identical.\n",
            "docs/changed.md": "# Changed\n\nOld beta token before update.\n",
            "docs/gone.md": "# Gone\n\nLegacy gamma token removed later.\n",
        }
        for rel, text in files.items():
            (corpus / rel).write_text(text, encoding="utf-8")

        builder = self._load("build_embeddings")
        cc = self._load("chunk_context")
        prev_db = tmp / "prev.sqlite"
        conn = builder.init_db(prev_db, model="gemini-embedding-001", dim=4, dtype="float16")
        conn.execute(cc.TABLE)
        vec = struct.pack("4e", 1.0, 0.0, 0.0, 0.0)
        for rel in sorted(files):
            sha, lc, chunks = builder.chunk_file(corpus, "docs", rel, {}, {})
            for c in chunks:
                conn.execute(
                    "INSERT INTO chunks(path, root, start_line, end_line, heading, source_class,"
                    " doc_date, sha256, preview, embedding) VALUES (?,?,?,?,?,?,?,?,?,?)",
                    (c["path"], c["root"], c["start_line"], c["end_line"], c["heading"],
                     c["source_class"], c["doc_date"], c["sha256"], c["preview"], vec),
                )
                conn.execute(
                    "INSERT INTO chunk_context(path, start_line, end_line, sha256, model,"
                    " prompt_version, context, questions, input_tokens, output_tokens)"
                    " VALUES (?,?,?,?,?,?,?,?,?,?)",
                    (c["path"], c["start_line"], c["end_line"], c["sha256"], "ctx-m1",
                     cc.PROMPT_VERSION, f"context for {rel}", json.dumps(["What is this?"]), 5, 5),
                )
            conn.execute("INSERT INTO files VALUES (?,?,?,?,?,?)",
                         (rel, "docs", sha, lc, len(chunks), "2026-01-01T00:00:00Z"))
        conn.execute("INSERT OR REPLACE INTO meta(key, value) VALUES ('updated_at', '2026-01-01T00:00:00Z')")
        conn.commit()
        conn.close()

        # Mutate corpus: keep unchanged, modify changed, delete gone, add new.
        (corpus / "docs/changed.md").write_text("# Changed\n\nUpdated delta token after edit.\n", encoding="utf-8")
        (corpus / "docs/gone.md").unlink()
        (corpus / "docs/new.md").write_text("# New\n\nBrand new epsilon token added offline.\n", encoding="utf-8")
        return corpus, prev_db, builder, cc, vec

    def test_chunks_only_incremental_inherits_and_zeroes_without_network(self):
        import contextlib
        with tempfile.TemporaryDirectory() as td:
            tmp = pathlib.Path(td)
            corpus, prev_db, builder, cc, orig_vec = self._make_corpus_and_prev_db(tmp)
            prev_bytes = prev_db.read_bytes()
            new_db = tmp / "new.sqlite"
            out = io.StringIO()
            err = io.StringIO()
            argv = [
                "--chunks-only", "--from", str(prev_db), "--db", str(new_db),
                "--corpus-root", str(corpus), "--roots", "docs",
                "--model", "gemini-embedding-001", "--dim", "4", "--dtype", "float16",
            ]
            with mock.patch.object(socket, "socket", side_effect=AssertionError("socket opened")), \
                 mock.patch.object(socket, "create_connection", side_effect=AssertionError("connection opened")), \
                 mock.patch.object(subprocess, "run", side_effect=AssertionError("process started")), \
                 mock.patch.object(subprocess, "Popen", side_effect=AssertionError("process started")), \
                 mock.patch.object(builder.urllib.request, "urlopen", side_effect=AssertionError("http call")), \
                 contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                code = builder.main(argv)
            self.assertEqual(code, 0, err.getvalue())
            self.assertIn("chunks-only indexed 2 files (2 zero-vector chunks", out.getvalue())
            self.assertIn("skipped 1, deleted 1", out.getvalue())
            self.assertEqual(prev_db.read_bytes(), prev_bytes)

            conn = sqlite3.connect(str(new_db))
            rows = {
                r[0]: (r[1], r[2])
                for r in conn.execute("SELECT path, sha256, embedding FROM chunks").fetchall()
            }
            self.assertEqual(set(rows), {"docs/unchanged.md", "docs/changed.md", "docs/new.md"})
            self.assertEqual(rows["docs/unchanged.md"][1], orig_vec)
            zero_vec = bytes(4 * 2)
            self.assertEqual(rows["docs/changed.md"][1], zero_vec)
            self.assertEqual(rows["docs/new.md"][1], zero_vec)

            # Unchanged chunk keeps its chunk_context row and model; changed/new have none matching.
            ctx_matches = conn.execute(
                "SELECT c.path, x.model, x.context FROM chunks c"
                " JOIN chunk_context x ON x.path=c.path AND x.start_line=c.start_line"
                " AND x.end_line=c.end_line AND x.sha256=c.sha256"
            ).fetchall()
            conn.close()
            self.assertEqual(ctx_matches, [("docs/unchanged.md", "ctx-m1", "context for docs/unchanged.md")])

    def test_chunks_only_zero_vectors_skipped_and_counted_in_hybrid(self):
        import builtins
        import contextlib
        import struct
        with tempfile.TemporaryDirectory() as td:
            tmp = pathlib.Path(td)
            corpus, prev_db, builder, cc, _ = self._make_corpus_and_prev_db(tmp)
            new_db = tmp / "new.sqlite"
            self.assertEqual(builder.main([
                "--chunks-only", "--from", str(prev_db), "--db", str(new_db),
                "--corpus-root", str(corpus), "--roots", "docs",
                "--model", "gemini-embedding-001", "--dim", "4", "--dtype", "float16",
            ]), 0)
            # Also add one empty blob and one -0.0 vector row to confirm both are skipped and counted.
            conn = sqlite3.connect(str(new_db))
            conn.execute(
                "INSERT INTO chunks(path, root, start_line, end_line, heading, source_class,"
                " doc_date, sha256, preview, embedding) VALUES (?,?,?,?,?,?,?,?,?,?)",
                ("docs/empty_vec.md", "docs", 1, 1, "H", "docs", "undated", "a" * 64, "p", b""),
            )
            neg_zero = struct.pack("4e", -0.0, 0.0, -0.0, 0.0)
            conn.execute(
                "INSERT INTO chunks(path, root, start_line, end_line, heading, source_class,"
                " doc_date, sha256, preview, embedding) VALUES (?,?,?,?,?,?,?,?,?,?)",
                ("docs/neg_zero.md", "docs", 1, 1, "H", "docs", "undated", "b" * 64, "p", neg_zero),
            )
            conn.commit()
            conn.close()

            find_mod = self._load("find")
            # Default path (NumPy if installed).
            be = find_mod.get_vector_backend("sqlite", vector_db=new_db)
            sem = be.search([1.0, 0.0, 0.0, 0.0], "docs", top_k=10)
            self.assertEqual([r["path"] for _, r in sem], ["docs/unchanged.md"])
            self.assertEqual(be.last_stats["zero_vectors"], 4)
            self.assertEqual(be.last_stats["chunks"], 1)

            # Stdlib fallback path (force ImportError for numpy).
            real_import = builtins.__import__

            def no_numpy(name, *args, **kwargs):
                if name == "numpy":
                    raise ImportError("no numpy")
                return real_import(name, *args, **kwargs)

            be_std = find_mod.get_vector_backend("sqlite", vector_db=new_db)
            with mock.patch.object(builtins, "__import__", side_effect=no_numpy):
                sem_std = be_std.search([1.0, 0.0, 0.0, 0.0], "docs", top_k=10)
            self.assertEqual([r["path"] for _, r in sem_std], ["docs/unchanged.md"])
            self.assertEqual(be_std.last_stats["zero_vectors"], 4)
            self.assertEqual(be_std.last_stats["chunks"], 1)

            # Full hybrid call still finds zero-vector doc via lexical side and reports count.
            out = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
            err = io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                code = find_mod.main(
                    ["--hybrid", "--root", "docs", "--vector-db", str(new_db), "epsilon"],
                    root=corpus, releases=tmp / "no-releases",
                    embed_fn=lambda q: [1.0, 0.0, 0.0, 0.0],
                )
            out.flush()
            text = out.buffer.getvalue().decode("utf-8")
            self.assertEqual(code, 0, err.getvalue())
            self.assertIn("docs/new.md:", text)
            self.assertIn("4 chunks without vector", text)

            # No-hits hybrid call (all vectors zero, no lexical match) also reports zero-vector count.
            conn = sqlite3.connect(str(new_db))
            conn.execute("UPDATE chunks SET embedding = ?", (bytes(4 * 2),))
            conn.commit()
            conn.close()
            out2 = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
            with contextlib.redirect_stdout(out2), contextlib.redirect_stderr(io.StringIO()):
                code2 = find_mod.main(
                    ["--hybrid", "--root", "docs", "--vector-db", str(new_db), "nonexistentxyz"],
                    root=corpus, releases=tmp / "no-releases",
                    embed_fn=lambda q: [1.0, 0.0, 0.0, 0.0],
                )
            out2.flush()
            self.assertEqual(code2, 1)
            self.assertIn("5 chunks without vector", out2.buffer.getvalue().decode("utf-8"))

    def test_chunks_only_build_fts_release_verify_and_publish_gold(self):
        import os
        with tempfile.TemporaryDirectory() as td:
            tmp = pathlib.Path(td)
            corpus, prev_db, builder, cc, _ = self._make_corpus_and_prev_db(tmp)
            # Prepare scratch corpus as a git repo for release.py.
            (corpus / "tools").mkdir()
            (corpus / "tools/build_embeddings.py").write_text(
                'VALID_ROOTS=("docs",)\n'
                'def discover_files(root, roots):\n'
                '    return [("docs", p.relative_to(root).as_posix(), {}, {})'
                ' for p in sorted((root / "docs").glob("*.md"))]\n',
                encoding="utf-8",
            )
            lines = []
            for p in sorted((corpus / "docs").glob("*.md")):
                sha = hashlib.sha256(p.read_bytes()).hexdigest()
                lines.append(f"{sha}  ./{p.relative_to(corpus).as_posix()}\n")
            (corpus / "SHA256SUMS").write_text("".join(lines), encoding="utf-8")
            for args in (
                ["init", "-q"], ["config", "user.name", "Test"],
                ["config", "user.email", "test@example.invalid"],
                ["add", "."], ["commit", "-qm", "fixture"],
            ):
                subprocess.run(["git", "-C", str(corpus), *args], check=True,
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE)

            new_db = tmp / "new.sqlite"
            self.assertEqual(builder.main([
                "--chunks-only", "--from", str(prev_db), "--db", str(new_db),
                "--corpus-root", str(corpus), "--roots", "docs",
                "--model", "gemini-embedding-001", "--dim", "4", "--dtype", "float16",
            ]), 0)

            fts_mod = self._load("build_fts")
            fts_out, fts_err = io.StringIO(), io.StringIO()
            code = fts_mod.main(
                ["--index", str(new_db), "--model", "ctx-m1", "--corpus-root", str(corpus)],
                fts_out, fts_err,
            )
            self.assertEqual(code, 0, fts_err.getvalue())
            self.assertIn("fts: 3 rows, 1 with context, 0 stale chunks skipped", fts_out.getvalue())

            releases = tmp / "releases"
            rel_script = ROOT / "tools/release.py"
            p_build = subprocess.run(
                ["python3", "-I", "-B", str(rel_script), "build",
                 "--index", str(new_db), "--out", str(releases), "--corpus", str(corpus)],
                capture_output=True, text=True,
            )
            self.assertEqual(p_build.returncode, 0, p_build.stdout + p_build.stderr)
            ident = p_build.stdout.strip()
            manifest = json.loads((releases / ident / "manifest.json").read_text())
            self.assertEqual(manifest["recipe"]["context"]["rows"], 3)
            self.assertEqual(manifest["recipe"]["context"]["context_rows"], 1)

            p_ver = subprocess.run(
                ["python3", "-I", "-B", str(rel_script), "verify",
                 str(releases / ident), "--corpus", str(corpus)],
                capture_output=True, text=True,
            )
            self.assertEqual(p_ver.returncode, 0, p_ver.stdout + p_ver.stderr)

            # Minimal fake ont executable for release.py publish --gold.
            fake_ont = tmp / "fake_ont.py"
            fake_ont.write_text(
                "#!/usr/bin/env python3\n"
                "import json, sys\n"
                "args = sys.argv[1:]\n"
                "if 'search' in args:\n"
                "    req = json.loads(sys.stdin.read())\n"
                "    if req.get('object_type') == 'publication':\n"
                "        print(json.dumps({'status':'ok','result':{'objects':[{'id':{'namespace':{'kind':'local','name':'test'}}}]}}))\n"
                "    else:\n"
                "        print(json.dumps({'status':'ok','result':{'objects':[]}}))\n"
                "elif 'fn' in args:\n"
                "    print(json.dumps({'status':'ok','function':'withdrawn_items','answer':[]}))\n"
                "else:\n"
                "    print(json.dumps({'status':'ok','result':{}}))\n",
                encoding="utf-8",
            )
            os.chmod(fake_ont, 0o755)
            gold = tmp / "gold.jsonl"
            gold.write_text("", encoding="utf-8")
            env = dict(os.environ, ONT=str(fake_ont))
            p_pub = subprocess.run(
                ["python3", "-I", "-B", str(rel_script), "publish",
                 str(releases), ident, "--gold", str(gold), "--corpus", str(corpus)],
                capture_output=True, text=True, env=env,
            )
            self.assertEqual(p_pub.returncode, 0, p_pub.stdout + p_pub.stderr)
            cur = json.loads((releases / "current.json").read_text())
            self.assertEqual(cur["release_id"], ident)

    def test_chunks_only_then_paid_build_fills_zero_vectors_and_keeps_unchanged(self):
        import contextlib
        import struct
        with tempfile.TemporaryDirectory() as td:
            tmp = pathlib.Path(td)
            corpus, prev_db, builder, _, orig_vec = self._make_corpus_and_prev_db(tmp)
            new_db = tmp / "new.sqlite"
            self.assertEqual(builder.main([
                "--chunks-only", "--from", str(prev_db), "--db", str(new_db),
                "--corpus-root", str(corpus), "--roots", "docs",
                "--model", "gemini-embedding-001", "--dim", "4", "--dtype", "float16",
            ]), 0)

            # Re-running --chunks-only reports remaining zero vectors on the early return.
            co_out = io.StringIO()
            with contextlib.redirect_stdout(co_out):
                rc_co = builder.main([
                    "--chunks-only", "--db", str(new_db),
                    "--corpus-root", str(corpus), "--roots", "docs",
                    "--model", "gemini-embedding-001", "--dim", "4", "--dtype", "float16",
                ])
            self.assertEqual(rc_co, 0)
            self.assertIn("up to date", co_out.getvalue())
            self.assertIn("2 zero vectors remain", co_out.getvalue())

            # Fake embedder fills every zero vector while unchanged file stays byte for byte identical.
            filled_vec = struct.pack("4e", 0.0, 1.0, 0.0, 0.0)
            calls = []

            def fake_embed(texts, _tp, _url, dim=4, task_type="RETRIEVAL_DOCUMENT", dtype="float16"):
                calls.extend(texts)
                return [filled_vec] * len(texts), len(texts) * 5

            paid_out, paid_err = io.StringIO(), io.StringIO()
            with mock.patch.object(builder.TokenProvider, "get", return_value="fake-tok"), \
                 mock.patch.object(builder, "embed_batch", side_effect=fake_embed), \
                 contextlib.redirect_stdout(paid_out), contextlib.redirect_stderr(paid_err):
                rc_paid = builder.main([
                    "--db", str(new_db), "--corpus-root", str(corpus), "--roots", "docs",
                    "--model", "gemini-embedding-001", "--dim", "4", "--dtype", "float16",
                    "--workers", "1",
                ])
            self.assertEqual(rc_paid, 0, paid_err.getvalue())
            self.assertEqual(len(calls), 2)
            self.assertIn("indexed 2 files (2 chunks", paid_out.getvalue())
            self.assertIn("skipped 1", paid_out.getvalue())

            conn = sqlite3.connect(str(new_db))
            rows = dict(conn.execute("SELECT path, embedding FROM chunks").fetchall())
            conn.close()
            self.assertEqual(rows["docs/unchanged.md"], orig_vec)
            self.assertEqual(rows["docs/changed.md"], filled_vec)
            self.assertEqual(rows["docs/new.md"], filled_vec)

            # Subsequent paid run is up to date with no zero-vector warning and no API calls.
            up_out = io.StringIO()
            with mock.patch.object(builder.TokenProvider, "get", side_effect=AssertionError("no token")), \
                 contextlib.redirect_stdout(up_out):
                rc_up = builder.main([
                    "--db", str(new_db), "--corpus-root", str(corpus), "--roots", "docs",
                    "--model", "gemini-embedding-001", "--dim", "4", "--dtype", "float16",
                ])
            self.assertEqual(rc_up, 0)
            self.assertIn("up to date", up_out.getvalue())
            self.assertNotIn("zero vectors remain", up_out.getvalue())

    def test_chunks_only_refuses_default_db(self):
        import contextlib
        with tempfile.TemporaryDirectory() as td:
            tmp = pathlib.Path(td)
            corpus, prev_db, builder, _, _ = self._make_corpus_and_prev_db(tmp)
            err = io.StringIO()
            with mock.patch.object(builder, "DEFAULT_DB", prev_db), \
                 contextlib.redirect_stderr(err):
                code = builder.main([
                    "--chunks-only", "--db", str(prev_db),
                    "--corpus-root", str(corpus), "--roots", "docs",
                    "--model", "gemini-embedding-001", "--dim", "4", "--dtype", "float16",
                ])
            self.assertEqual(code, 2)
            self.assertIn("source_index", err.getvalue())


if __name__ == "__main__":
    unittest.main()
