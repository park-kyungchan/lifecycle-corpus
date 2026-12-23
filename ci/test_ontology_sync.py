"""PR 3 tests: Ontology reconcile/ruling sync, offline TTL, MF-06 cache keys, and MF-07 @PalantirDev allowlist."""
import datetime as dt
import importlib.util
import json
import os
import pathlib
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class _FakeWC:
    def __init__(self, files, texts):
        self._files = files
        self._texts = texts

    def file(self, path):
        return self._files[path]

    def passage(self, c):
        return self._texts[(c["path"], c["start_line"], c["end_line"])]


class OntologySyncUnitTest(unittest.TestCase):
    def test_reconcile_diff_filters_raw_and_detects_missing_and_drift(self):
        osync = _load("osync_u1", ROOT / "tools" / "ontology_sync.py")
        manifest = {
            "palantir/docs/a.md": {"sha256": "aaa"},
            "palantir/docs/b.md": {"sha256": "bbb"},
            "palantir/docs/new.md": {"sha256": "ccc"},
        }
        onto = {
            "palantir/docs/a.md": ("aaa", "", False),
            "palantir/docs/b.md": ("zzz", "", False),
        }
        rep = osync.reconcile_diff(manifest, onto)
        self.assertFalse(rep["ok"])
        self.assertEqual(rep["missing_paths"], ["palantir/docs/new.md"])
        self.assertEqual(rep["drifted_paths"], ["palantir/docs/b.md"])
        self.assertEqual(rep["manifest_published"], 3)
        self.assertEqual(rep["ontology_publications"], 2)

    def test_offline_ruling_snapshot_sha_and_ttl_fail_closed(self):
        osync = _load("osync_u2", ROOT / "tools" / "ontology_sync.py")
        with tempfile.TemporaryDirectory() as td:
            snap_p = pathlib.Path(td) / "rulings.json"
            t0 = dt.datetime(2026, 12, 19, 12, 0, 0, tzinfo=dt.timezone.utc)
            rulings = [{"path": "palantir/docs/x.md", "ruling_state": "withdrawn", "canonical_path": None, "source": "test"}]
            osync.write_snapshot(snap_p, rulings, ttl_hours=24, now_ts=t0)

            ok1, _ = osync.verify_snapshot(snap_p, now_ts=t0 + dt.timedelta(hours=12))
            self.assertTrue(ok1)

            ok2, r2 = osync.verify_snapshot(snap_p, now_ts=t0 + dt.timedelta(hours=25))
            self.assertFalse(ok2)
            self.assertEqual(r2["reason"], "snapshot_expired")

            ok3, r3 = osync.verify_snapshot(snap_p, expired_ok=True, now_ts=t0 + dt.timedelta(hours=25))
            self.assertTrue(ok3)
            self.assertTrue(r3["expired"])

            # Tamper check fails closed even with --expired-ok
            data = json.loads(snap_p.read_text(encoding="utf-8"))
            data["rulings"].append({"path": "palantir/docs/y.md", "ruling_state": "removed", "canonical_path": None, "source": "bad"})
            snap_p.write_text(json.dumps(data), encoding="utf-8")
            ok4, r4 = osync.verify_snapshot(snap_p, expired_ok=True, now_ts=t0)
            self.assertFalse(ok4)
            self.assertEqual(r4["reason"], "snapshot_sha256_mismatch")

    def test_mf06_context_and_embed_cache_keys_invalidate_on_doc_edit_and_questions(self):
        cc = _load("cc_mf06", ROOT / "tools" / "chunk_context.py")
        ce = _load("ce_mf06", ROOT / "tools" / "context_embed.py")
        c1 = {"path": "palantir/docs/a.md", "root": "palantir", "start_line": 1, "end_line": 5,
              "heading": "H", "source_class": "documentation", "doc_date": "2026-12-01", "sha256": "1" * 64}
        c2 = dict(c1, start_line=10, end_line=14)
        txt = {("palantir/docs/a.md", 1, 5): "identical text", ("palantir/docs/a.md", 10, 14): "identical text"}
        wc1 = _FakeWC({"palantir/docs/a.md": {"title": "Doc A", "sha256": "1" * 64, "lines": ["identical text"] * 20}}, txt)
        wc_edited = _FakeWC({"palantir/docs/a.md": {"title": "Doc A", "sha256": "2" * 64, "lines": ["identical text"] * 20}}, txt)

        k1 = cc.context_cache_key(c1, wc1)
        k2 = cc.context_cache_key(c2, wc1)
        k_edited = cc.context_cache_key(c1, wc_edited)
        self.assertNotEqual(k1, k2)       # identical text at different lines never collides
        self.assertNotEqual(k1, k_edited) # parent-doc edit anywhere invalidates cache key

        ek1 = ce.embed_cache_key(c1, wc1, ("ctx", "Q1?"))
        ek2 = ce.embed_cache_key(c1, wc1, ("ctx", "Q2?"))
        self.assertNotEqual(ek1, ek2)     # generated questions included in embed cache key

    def test_mf07_channels_yaml_pins_real_uc_ids_and_tier_order(self):
        text = (ROOT / "youtube" / "channels.yaml").read_text(encoding="utf-8")
        for needle in (
            "UCa4bTXWVuhtMJh6bQXAK38A",
            "UCLKPca3kwwd-B59HNr-_lvA",
            "UCQRc3PMlCsoodxbR4IsglKQ",
            "@palantirdevelopers",
            "authority_tier: 3",
            "authority_tier: 4",
        ):
            self.assertIn(needle, text)
        rel_pg_v2 = _load("rp_v2_tier", ROOT / "tools" / "release_pg_v2.py")
        self.assertEqual(rel_pg_v2.authority_tier_for("palantir/docs/a.md", "documentation"), 1)
        self.assertEqual(rel_pg_v2.authority_tier_for("youtube/palantirdev/2026-12-01-abcdefghijk.md", "transcript"), 3)
        self.assertEqual(rel_pg_v2.authority_tier_for("youtube/cloudxberry/2026-12-01-abcdefghijk.md", "transcript"), 4)
        self.assertEqual(rel_pg_v2.authority_tier_for("theory/whole-number-bias.md", "theory note"), 3)


@unittest.skipUnless(os.environ.get("CORPUS_PG_TEST"), "set CORPUS_PG_TEST=<container> for live PG17 ruling sync test")
class OntologySyncLiveTest(unittest.TestCase):
    def test_live_ontology_ruling_sync_enforces_hard_exclude_in_pg(self):
        container = os.environ["CORPUS_PG_TEST"]
        osync = _load("osync_live", ROOT / "tools" / "ontology_sync.py")
        rel_pg = _load("rp_osync_live", ROOT / "tools" / "release_pg.py")
        v2 = _load("rpv2_osync_live", ROOT / "tools" / "release_pg_v2.py")
        db_name = f"corpus_osync_test_{os.getpid()}"
        cmd = ["docker", "exec", "-u", "postgres", "-i", container, "psql", "-U", "postgres", "-d", db_name,
               "-v", "ON_ERROR_STOP=1", "-AtqX", "-F", "\t"]

        def admin(sql, target="postgres"):
            return subprocess.run(
                ["docker", "exec", "-u", "postgres", "-i", container, "psql", "-U", "postgres", "-d", target,
                 "-v", "ON_ERROR_STOP=1", "-AtqX"],
                input=sql, text=True, capture_output=True, check=True,
            ).stdout

        admin(f'CREATE DATABASE "{db_name}";\n')
        try:
            rel_pg.run_psql(cmd, "CREATE EXTENSION IF NOT EXISTS vector;\n")
            rel_pg.run_psql(cmd, v2.SCHEMA_V2_SQL.read_text(encoding="utf-8"))
            # Seed minimal Ontology views matching live corpus.object_publication / object_publication_ruling
            admin(
                "CREATE SCHEMA corpus;\n"
                "CREATE TABLE corpus.object_publication (_key text PRIMARY KEY, path text, sha256 text, publisher_state text, duplicate_of jsonb);\n"
                "CREATE TABLE corpus.object_publication_ruling (_key text PRIMARY KEY, publication jsonb, reason text, status text);\n"
                "INSERT INTO corpus.object_publication VALUES "
                "('k_canon','palantir/docs/canon.md','s0',NULL,NULL),"
                "('k1','palantir/docs/w.md','s1',NULL,NULL),"
                "('k2','palantir/docs/rem.md','s2','removed',NULL),"
                "('k_badnull','palantir/docs/keep.md','s4',NULL,'null'::jsonb),"
                "('k3','palantir/docs/dup.md','s3',NULL,'{\"native_key\":\"k_canon\"}'::jsonb);\n"
                "INSERT INTO corpus.object_publication_ruling VALUES "
                "('r1','{\"native_key\":\"k1\"}'::jsonb,'test_withdraw','open');\n"
                "INSERT INTO public.corpus_live_rulings (path, ruling_state, canonical_path, source) VALUES "
                "('palantir/docs/old.md', 'superseded', 'palantir/docs/canon.md', 'manual_ruling'),"
                "('palantir/docs/dup.md', 'withdrawn', NULL, 'manual_ruling');\n",
                target=db_name,
            )
            rulings = osync.fetch_live_rulings(cmd)
            self.assertEqual([r["path"] for r in rulings], ["palantir/docs/dup.md", "palantir/docs/rem.md", "palantir/docs/w.md"])
            dup_r = next(r for r in rulings if r["path"] == "palantir/docs/dup.md")
            self.assertEqual(dup_r["canonical_path"], "palantir/docs/canon.md")
            osync._run_psql(cmd, osync.build_sync_rulings_sql(rulings))
            # Manual ruling on overlapping dup.md MUST keep source='manual_ruling' and state='withdrawn' (not overwritten!)
            synced = admin("SELECT path, ruling_state, COALESCE(canonical_path,''), source FROM public.corpus_live_rulings ORDER BY path;\n", target=db_name).splitlines()
            self.assertEqual(synced, [
                "palantir/docs/dup.md|withdrawn||manual_ruling",
                "palantir/docs/old.md|superseded|palantir/docs/canon.md|manual_ruling",
                "palantir/docs/rem.md|removed||ontology_sync",
                "palantir/docs/w.md|withdrawn||ontology_sync",
            ])
        finally:
            admin(f'DROP DATABASE IF EXISTS "{db_name}";\n')


if __name__ == "__main__":
    unittest.main()
