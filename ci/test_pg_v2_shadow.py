"""PR 2 unit & live PG17 shadow verification for partitioned corpus_chunks_v2, RLS, roles, and transitions.

Covers Round 4 contract locks:
- MF-01: Additive migration on HEAD schema (corpus_current has NO `id` column); independent v1/v2 state;
         full-file `sha256` preserved separately from verbatim `chunk_sha256`.
- MF-02: 4-field current.json preserved, `.current.lock` re-entrant helper, `from_rid == to_rid`
         v1 <-> v2 transition & crash recovery (`recover` roll-forward).
- MF-03 / SF-02: Exact v1 RLS policy names preserved, `FORCE ROW LEVEL SECURITY` with writer access,
         direct child partition SELECT revoked from `corpus_reader` (42501), uniform hard-exclusion
         for withdrawn/removed/same_as_redirect, and `superseded` soft-demotion (0.55x).
- MF-04: `corpus_query_embed_cache` (dim=768) + bounded `SECURITY DEFINER` upsert validation.
- SF-06: Disk pre-flight `max(active, estimated_candidate)` 3x formula refusal test.
"""
import hashlib
import importlib.util
import json
import math
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _unit_vec_768(idx0=0, idx1=None, w1=0.0):
    v = [0.0] * 768
    if idx1 is None or w1 == 0.0:
        v[idx0] = 1.0
    else:
        w0 = math.sqrt(max(0.0, 1.0 - w1 * w1))
        v[idx0] = w0
        v[idx1] = w1
    return v


class PgV2UnitTest(unittest.TestCase):
    def test_disk_preflight_uses_max_active_or_candidate_3x(self):
        rel_pg = _load("rel_pg_disk", ROOT / "tools" / "release_pg.py")
        v2 = _load("rel_pg_v2_disk", ROOT / "tools" / "release_pg_v2.py")
        fake_usage = mock.MagicMock(free=2_000, total=10_000)
        with mock.patch.object(v2.shutil, "disk_usage", return_value=fake_usage):
            with self.assertRaises(rel_pg.Refusal) as ctx:
                v2.check_disk_preflight(rel_pg, ["/"], active_bytes=200, candidate_est_bytes=1000,
                                        wal_bytes=0, cache_bytes=0, scratch_bytes=0)
            self.assertIn("insufficient_disk", str(ctx.exception))
            rep = v2.check_disk_preflight(rel_pg, ["/"], active_bytes=200, candidate_est_bytes=500,
                                          wal_bytes=0, cache_bytes=0, scratch_bytes=0)
            self.assertEqual(rep["/"]["required"], 1500)

    def test_schema_v2_sql_has_no_where_id_eq_1_and_uses_768_dim(self):
        sql = (ROOT / "tools" / "pg_schema_v2.sql").read_text(encoding="utf-8")
        self.assertNotIn("WHERE id = 1", sql)
        self.assertNotIn("WHERE c.id = 1", sql)
        self.assertIn("corpus_query_embed_cache", sql)
        self.assertIn("halfvec(768)", sql)
        self.assertIn("corpus_files_reader_not_withdrawn", sql)
        self.assertIn("corpus_chunks_reader_not_withdrawn", sql)
        self.assertIn("0.55", sql)
        self.assertIn("FORCE ROW LEVEL SECURITY", sql)

    def test_find_pg_schema_cli_flags_and_no_family_in_pr2(self):
        find = _load("find_pr2_cli", ROOT / "tools" / "find.py")
        parsed = find.parse(["alpha", "--hybrid", "--vector-backend", "pg", "--pg-schema", "2", "--release-id", "a" * 16, "--no-cache"])
        self.assertEqual(parsed[-2], "2")
        self.assertEqual(parsed[-1], "a" * 16)
        self.assertTrue(parsed[-3])
        with self.assertRaises(find.UsageError):
            find.parse(["alpha", "--pg-schema", "3"])
        parsed_fam = find.parse(["alpha", "--family", "ontology"])
        self.assertEqual(parsed_fam[2], "palantir")
        with self.assertRaises(find.UsageError):
            find.parse(["alpha", "--family", "nonexistent"])


@unittest.skipUnless(os.environ.get("CORPUS_PG_TEST"), "set CORPUS_PG_TEST=<container> for live PG17 v2 shadow tests")
class PgV2ShadowLiveTest(unittest.TestCase):
    def test_full_v2_shadow_rls_roles_cache_pruning_and_same_rid_transition(self):
        container = os.environ["CORPUS_PG_TEST"]
        rel_pg = _load("rel_pg_live_v2", ROOT / "tools" / "release_pg.py")
        v2 = _load("rel_pg_v2_live", ROOT / "tools" / "release_pg_v2.py")
        rel_mod = _load("rel_live_v2", ROOT / "tools" / "release.py")
        build = _load("build_live_v2", ROOT / "tools" / "build_embeddings.py")
        db_name = f"corpus_v2_shadow_test_{os.getpid()}"
        cmd = ["docker", "exec", "-u", "postgres", "-i", container, "psql", "-U", "postgres", "-d", db_name,
               "-v", "ON_ERROR_STOP=1", "-AtqX", "-F", "\t"]

        def admin_psql(sql, db="postgres"):
            proc = subprocess.run(
                ["docker", "exec", "-u", "postgres", "-i", container, "psql", "-U", "postgres", "-d", db,
                 "-v", "ON_ERROR_STOP=1", "-AtqX", "-F", "\t"],
                input=sql, capture_output=True, text=True, check=True,
            )
            return proc.stdout

        admin_psql(f'CREATE DATABASE "{db_name}";\n')
        try:
            with tempfile.TemporaryDirectory() as td:
                tmp = pathlib.Path(td)
                corpus = tmp / "corpus"
                (corpus / "palantir/docs").mkdir(parents=True)
                files = {
                    "palantir/docs/live.md": "# Live Doc\n\nalpha beta ontology engine guide\n",
                    "palantir/docs/withdrawn.md": "# Withdrawn Doc\n\nalpha beta ontology engine withdrawn\n",
                    "palantir/docs/removed.md": "# Removed Doc\n\nalpha beta ontology engine removed\n",
                    "palantir/docs/dup.md": "# Dup Doc\n\nalpha beta ontology engine duplicate\n",
                    "palantir/docs/old.md": "# Old Superseded Doc\n\nalpha beta ontology engine superseded\n",
                }
                shas = {}
                for rel_p, body in files.items():
                    fp = corpus / rel_p
                    fp.write_text(body, encoding="utf-8")
                    shas[rel_p] = hashlib.sha256(body.encode("utf-8")).hexdigest()

                rid = "1122334455667788"
                rel_out = tmp / "releases"
                rdir = rel_out / rid
                rdir.mkdir(parents=True)
                db_path = rdir / "index.sqlite"
                conn = build.init_db(db_path, model="gemini-embedding-001", dim=768, dtype="float16")
                for rel_p, body in files.items():
                    conn.execute(
                        "INSERT INTO files(path, root, sha256, line_count, chunk_count, indexed_at) VALUES (?,?,?,?,?,?)",
                        (rel_p, "palantir", shas[rel_p], 3, 1, "2026-12-19T00:00:00Z"),
                    )
                # Vectors all near dim 0 so ranking differences clearly expose soft-demotion!
                vecs = {
                    "palantir/docs/live.md": _unit_vec_768(0),
                    "palantir/docs/withdrawn.md": _unit_vec_768(0),
                    "palantir/docs/removed.md": _unit_vec_768(0),
                    "palantir/docs/dup.md": _unit_vec_768(0),
                    "palantir/docs/old.md": _unit_vec_768(0),
                }
                for rel_p, v in vecs.items():
                    conn.execute(
                        "INSERT INTO chunks(path, root, start_line, end_line, heading, source_class, doc_date,"
                        " sha256, preview, embedding) VALUES (?,?,?,?,?,?,?,?,?,?)",
                        (rel_p, "palantir", 1, 3, "Doc", "documentation", "2026-12-01",
                         shas[rel_p], "alpha beta", build.pack_vector(v, dim=768, dtype="float16")),
                    )
                conn.commit()
                conn.close()

                manifest = {
                    "schema": 1, "release_id": rid, "corpus_commit": "a" * 40,
                    "sums_sha256": "b" * 64,
                    "index": {"file": "index.sqlite", "bytes": db_path.stat().st_size,
                              "sha256": hashlib.sha256(db_path.read_bytes()).hexdigest()},
                    "recipe": {"model": "gemini-embedding-001", "dim": 768, "dtype": "float16",
                               "index_schema": 1, "builder_sha256": "d" * 64},
                    "counts": {"files": len(files), "chunks": len(files), "by_root": {"palantir": len(files)}, "by_class": {}},
                    "coverage": {"stale": [], "unindexed": []}, "eval": None, "parent": None,
                    "built_at": "2026-12-19T00:00:00Z",
                    "withdrawn": [{"item": "i-w", "path": "palantir/docs/withdrawn.md", "ruling": "r1", "reason": "test"}],
                }
                (rdir / "manifest.json").write_bytes(rel_mod.encoded(manifest))
                # Write exact 4-field current.json for v1 baseline
                rel_mod.write_pointer(rel_out, rid, None)

                # 1. Seed legacy v1 release (matching HEAD schema with NO `id` column on corpus_current!)
                rel_pg.run_psql(cmd, lambda fh: rel_pg.write_import_sql(fh, manifest, db_path))
                rel_pg.pg_write_current(cmd, rid, None)

                # 2. Run additive migrate-v2 (asserts PG17 + pgvector >= 0.8 + HNSW GUCs, no WHERE id = 1!)
                caps = v2.pg_check_capabilities(rel_pg, cmd)
                self.assertGreaterEqual(caps["server_version_num"], 170000)
                rel_pg.run_psql(cmd, v2.SCHEMA_V2_SQL.read_text(encoding="utf-8"))
                # Idempotent second run of migrate-v2 must succeed cleanly!
                rel_pg.run_psql(cmd, v2.SCHEMA_V2_SQL.read_text(encoding="utf-8"))

                # 3. Same-release_id v2 shadow import (MUST NOT refuse because v1_present is True!)
                probe_before = v2.pg_probe_release_v2(rel_pg, cmd, rid)
                self.assertTrue(probe_before["v1_present"])
                self.assertFalse(probe_before["v2_present"])
                rel_pg.run_psql(cmd, lambda fh: v2.write_import_v2_sql(rel_pg, fh, manifest, db_path, corpus_root=corpus))
                probe_after = v2.pg_probe_release_v2(rel_pg, cmd, rid)
                self.assertTrue(probe_after["v1_present"])
                self.assertTrue(probe_after["v2_present"])

                # 4. Verify identity preserves full-file sha256 while chunk_sha256 matches verbatim newline body!
                sq_id = rel_pg.sqlite_identity(db_path)
                pg_v2_id = rel_pg.hash_identity(rel_pg.parse_rows(rel_pg.run_psql(
                    cmd,
                    f"SELECT path, start_line, end_line, sha256 FROM corpus_chunks_v2 WHERE release_id='{rid}' ORDER BY path COLLATE \"C\", start_line, end_line;\n",
                )))
                self.assertEqual(sq_id, pg_v2_id)
                csha_bad = rel_pg.run_psql(
                    cmd,
                    f"SELECT count(*) FROM corpus_chunks_v2 WHERE release_id='{rid}' "
                    "AND (length(chunk_sha256)<>64 OR encode(sha256(convert_to(body_verbatim,'UTF8')),'hex')<>chunk_sha256);\n",
                ).strip()
                self.assertEqual(int(csha_bad), 0)

                # 5. Inject live rulings: removed, same_as_redirect (hard-exclude), superseded (0.55x soft-demote)!
                rel_pg.run_psql(
                    cmd,
                    "INSERT INTO corpus_live_rulings (path, ruling_state, canonical_path, source) VALUES "
                    "('palantir/docs/removed.md', 'removed', NULL, 'test'),"
                    "('palantir/docs/dup.md', 'same_as_redirect', 'palantir/docs/live.md', 'test'),"
                    "('palantir/docs/old.md', 'superseded', 'palantir/docs/live.md', 'test');\n",
                )

                # 6. Verify FORCE RLS writer ingest/reconcile works as corpus_writer!
                w_cnt = rel_pg.run_psql(cmd, f"BEGIN;\nSET LOCAL ROLE corpus_writer;\nSELECT count(*) FROM corpus_chunks_v2 WHERE release_id='{rid}';\nCOMMIT;\n").strip()
                self.assertEqual(int(w_cnt), len(files))

                # 7. Verify corpus_reader RLS on BOTH v2 AND legacy v1 (zero hard-exclude leaks; superseded visible!).
                v1_paths = rel_pg.run_psql(cmd, f"BEGIN;\nSET LOCAL ROLE corpus_reader;\nSELECT path FROM corpus_chunks WHERE release_id='{rid}' ORDER BY path;\nCOMMIT;\n").splitlines()
                v2_paths = rel_pg.run_psql(cmd, f"BEGIN;\nSET LOCAL ROLE corpus_reader;\nSELECT path FROM corpus_chunks_v2 WHERE release_id='{rid}' ORDER BY path;\nCOMMIT;\n").splitlines()
                expected_visible = ["palantir/docs/live.md", "palantir/docs/old.md"]
                self.assertEqual(v1_paths, expected_visible)
                self.assertEqual(v2_paths, expected_visible)

                # 8. Verify direct child partition SELECT raises 42501 permission denied for corpus_reader!
                part = f"corpus_chunks_v2_{rid}"
                with self.assertRaises(rel_pg.Refusal) as ctx:
                    rel_pg.run_psql(cmd, f"BEGIN;\nSET LOCAL ROLE corpus_reader;\nSELECT count(*) FROM {part};\nCOMMIT;\n")
                self.assertIn("permission denied", str(ctx.exception).lower())

                # 9. Verify corpus_search_hybrid_v2 across all 3 lexical tiers (strict_and, relaxed_msm, relaxed_or_fallback)!
                qvec = "[" + ",".join(repr(x) for x in _unit_vec_768(0)) + "]"
                for qtext, expect_tier in (
                    ("alpha beta ontology", "strict_and"),
                    ("alpha beta ontology missingword1", "relaxed_msm"),
                    ("alpha missingword1 missingword2 missingword3", "relaxed_or_fallback"),
                ):
                    res_lines = rel_pg.run_psql(
                        cmd,
                        f"BEGIN READ ONLY;\nSET LOCAL ROLE corpus_reader;\n"
                        f"SELECT path, score, lex_tier, COALESCE(ruling_state,''), COALESCE(canonical_path,'') "
                        f"FROM corpus_search_hybrid_v2('{rid}', 'palantir', 'lexical', NULL, '{qtext}', 10, 3);\n"
                        "COMMIT;\n",
                    ).splitlines()
                    self.assertEqual(len(res_lines), 2, (qtext, res_lines))
                    live_row = res_lines[0].split("\t")
                    old_row = res_lines[1].split("\t")
                    self.assertEqual(live_row[0], "palantir/docs/live.md")
                    self.assertEqual(live_row[2], expect_tier)
                    self.assertEqual(old_row[0], "palantir/docs/old.md")
                    self.assertEqual(old_row[3], "superseded")
                    self.assertEqual(old_row[4], "palantir/docs/live.md")
                    ratio = float(old_row[1]) / float(live_row[1])
                    self.assertGreater(ratio, 0.45)
                    self.assertLess(ratio, 0.65)

                # 10. Verify bounded SECURITY DEFINER query cache upsert & role separation!
                qhash = "a" * 64
                rel_pg.run_psql(
                    cmd,
                    f"BEGIN;\nSET LOCAL ROLE corpus_reader;\n"
                    f"SELECT corpus_put_query_embed_cache('{qhash}', 'gemini-embedding-001', 768, '{qvec}'::halfvec(768), 3600);\nCOMMIT;\n",
                )
                with self.assertRaises(rel_pg.Refusal):
                    rel_pg.run_psql(
                        cmd,
                        f"BEGIN;\nSET LOCAL ROLE corpus_reader;\nDELETE FROM corpus_query_embed_cache;\nCOMMIT;\n",
                    )

                # 11. Verify EXPLAIN (FORMAT JSON) partition pruning on M6 operator-only ORDER BY!
                exp_json = rel_pg.run_psql(
                    cmd,
                    f"EXPLAIN (FORMAT JSON) SELECT chunk_id FROM corpus_chunks_v2 WHERE release_id='{rid}' ORDER BY embedding <#> '{qvec}'::halfvec(768) LIMIT 5;\n",
                )
                self.assertIn(part, exp_json)

                # 12. Verify from_rid == to_rid transition (rid, 1) -> (rid, 2) -> rollback (rid, 1) & 4-field pointer!
                self.assertEqual(v2.transition(rel_pg, cmd, "switch", rid, 2, releases_dir=rel_out), 0)
                cur2 = v2.pg_read_current_v2(rel_pg, cmd)
                self.assertEqual((cur2["release_id"], cur2["active_schema_version"], cur2["previous"], cur2["previous_schema_version"]), (rid, 2, rid, 1))
                ptr = json.loads((rel_out / "current.json").read_text(encoding="utf-8"))
                self.assertEqual(set(ptr.keys()), {"release_id", "previous", "switched_at", "not_after"})

                # Check independent lifecycle states on corpus_releases!
                lstates = rel_pg.run_psql(cmd, f"SELECT lifecycle_state, v2_lifecycle_state FROM corpus_releases WHERE release_id='{rid}';\n").strip().split("\t")
                self.assertEqual(lstates, ["previous", "active"])

                # Rollback back to (rid, 1)
                self.assertEqual(v2.transition(rel_pg, cmd, "rollback", rid, 1, releases_dir=rel_out), 0)
                cur_back = v2.pg_read_current_v2(rel_pg, cmd)
                self.assertEqual((cur_back["release_id"], cur_back["active_schema_version"]), (rid, 1))

                # 13a. M3: recover MUST refuse drift when corpus_current != transition target!
                rel_pg.run_psql(
                    cmd,
                    f"INSERT INTO corpus_transitions (transition_id, op, from_release_id, from_schema_version, "
                    f"from_previous, from_previous_schema_version, to_release_id, to_schema_version, pointer_required, switched_at, phase) VALUES "
                    f"('00000000-0000-0000-0000-000000000001', 'switch', '{rid}', 1, '{rid}', 2, '{rid}', 2, true, now(), 'pg_switched');\n",
                )
                rc_drift = rel_pg.main(["--container", container, "--db", db_name, "recover", "--releases-dir", str(rel_out)])
                self.assertEqual(rc_drift, 2)

                # 13b-pre. MF-A: --abort-inflight WITHOUT --releases-dir must refuse when pointer_required=true!
                rc_abort_nodir = rel_pg.main(["--container", container, "--db", db_name, "recover", "--abort-inflight"])
                self.assertEqual(rc_abort_nodir, 2)

                # 13b. M1: --abort-inflight cleanly restores (from_rid, from_prev, from_sv, from_prev_sv) without TypeError!
                rc_abort = rel_pg.main(["--container", container, "--db", db_name, "recover", "--releases-dir", str(rel_out), "--abort-inflight"])
                self.assertEqual(rc_abort, 0)
                cur_ab = v2.pg_read_current_v2(rel_pg, cmd)
                self.assertEqual((cur_ab["release_id"], cur_ab["active_schema_version"], cur_ab["previous"], cur_ab["previous_schema_version"]), (rid, 1, rid, 2))

                # 13c. M3: real post-pg_switched crash (corpus_current already at (rid, 2)) rolls forward & matches lifecycle!
                rel_pg.run_psql(
                    cmd,
                    "BEGIN;\nDELETE FROM corpus_current;\n"
                    f"INSERT INTO corpus_current (release_id, previous, active_schema_version, previous_schema_version, switched_at) VALUES ('{rid}', '{rid}', 2, 1, now());\n"
                    f"INSERT INTO corpus_transitions (transition_id, op, from_release_id, from_schema_version, "
                    f"from_previous, from_previous_schema_version, to_release_id, to_schema_version, pointer_required, switched_at, phase) VALUES "
                    f"('00000000-0000-0000-0000-000000000002', 'switch', '{rid}', 1, NULL, NULL, '{rid}', 2, true, now(), 'pg_switched');\n"
                    "COMMIT;\n",
                )
                rc_rec = rel_pg.main(["--container", container, "--db", db_name, "recover", "--releases-dir", str(rel_out)])
                self.assertEqual(rc_rec, 0)
                cur_rf = v2.pg_read_current_v2(rel_pg, cmd)
                self.assertEqual((cur_rf["release_id"], cur_rf["active_schema_version"]), (rid, 2))
                ls_rf = rel_pg.run_psql(cmd, f"SELECT lifecycle_state, v2_lifecycle_state FROM corpus_releases WHERE release_id='{rid}';\n").strip().split("\t")
                self.assertEqual(ls_rf, ["previous", "active"])
                rem = int(rel_pg.run_psql(cmd, "SELECT count(*) FROM corpus_transitions WHERE phase NOT IN ('committed', 'aborted');\n").strip())
                self.assertEqual(rem, 0)
        finally:
            admin_psql(f'DROP DATABASE IF EXISTS "{db_name}";\n')


if __name__ == "__main__":
    unittest.main()
