"""Tests for PR 1: stdlib ADC token cache, CLI contract, and post-eligibility 3-tier lexical relaxation."""
import io
import json
import pathlib
import tempfile
import unittest
from unittest import mock
import urllib.error
import importlib.util

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _load_find():
    spec = importlib.util.spec_from_file_location("find_relax_mod", ROOT / "tools" / "find.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class _FakeResp:
    def __init__(self, obj):
        self._data = json.dumps(obj).encode("utf-8")

    def read(self):
        return self._data

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


class AdcTokenCacheAndCliTest(unittest.TestCase):
    def setUp(self):
        self.find = _load_find()
        self.find._clear_adc_token_cache()

    def tearDown(self):
        self.find._clear_adc_token_cache()

    def test_authorized_user_adc_cached_in_ram_and_refreshed_within_300s_margin(self):
        with tempfile.TemporaryDirectory() as tmp:
            adc = pathlib.Path(tmp) / "adc.json"
            adc.write_text(json.dumps({
                "type": "authorized_user",
                "client_id": "cid-fake",
                "client_secret": "csecret-never-log",
                "refresh_token": "rtok-never-log",
            }), encoding="utf-8")
            calls = []
            now = [1000.0]

            def fake_urlopen(req, timeout=15):
                calls.append(req.full_url)
                return _FakeResp({"access_token": f"tok-{len(calls)}", "expires_in": 3600})

            with mock.patch.object(self.find, "_adc_credential_paths", return_value=[adc]), \
                 mock.patch.object(self.find.urllib.request, "urlopen", side_effect=fake_urlopen), \
                 mock.patch.object(self.find.time, "monotonic", side_effect=lambda: now[0]), \
                 mock.patch.object(self.find.subprocess, "run", side_effect=AssertionError("gcloud must not run")):
                t1 = self.find._gcloud_access_token()
                now[0] += 3200.0  # 400s remaining (> 300s margin) -> cache hit
                t2 = self.find._gcloud_access_token()
                now[0] += 150.0   # 250s remaining (< 300s margin) -> refresh
                t3 = self.find._gcloud_access_token()

            self.assertEqual((t1, t2, t3), ("tok-1", "tok-1", "tok-2"))
            self.assertEqual(len(calls), 2)

    def test_adc_error_never_leaks_secret_values(self):
        with tempfile.TemporaryDirectory() as tmp:
            adc = pathlib.Path(tmp) / "adc.json"
            adc.write_text(json.dumps({
                "type": "authorized_user",
                "client_id": "cid-fake",
                "client_secret": "SUPER_SECRET_VALUE",
                "refresh_token": "SUPER_REFRESH_VALUE",
            }), encoding="utf-8")
            err = urllib.error.HTTPError(
                "https://oauth2.googleapis.com/token", 400, "Bad Request", {},
                io.BytesIO(b"SUPER_SECRET_VALUE leaked body"),
            )
            with mock.patch.object(self.find, "_adc_credential_paths", return_value=[adc]), \
                 mock.patch.object(self.find.urllib.request, "urlopen", side_effect=err):
                with self.assertRaises(RuntimeError) as ctx:
                    self.find._gcloud_access_token()
            msg = str(ctx.exception)
            self.assertNotIn("SUPER_SECRET_VALUE", msg)
            self.assertNotIn("SUPER_REFRESH_VALUE", msg)
            self.assertIn("HTTP 400", msg)

    def test_embed_query_retries_once_on_401(self):
        tokens = iter(["expired-tok", "fresh-tok"])
        auth_headers = []

        def fake_token(force_refresh=False):
            return next(tokens)

        def fake_urlopen(req, timeout=30):
            auth_headers.append(req.get_header("Authorization"))
            if len(auth_headers) == 1:
                raise urllib.error.HTTPError(req.full_url, 401, "Unauthorized", {}, io.BytesIO(b"unauthorized"))
            return _FakeResp({"predictions": [{"embeddings": {"values": [3.0, 4.0]}}]})

        with mock.patch.object(self.find, "_gcloud_access_token", side_effect=fake_token), \
             mock.patch.object(self.find.urllib.request, "urlopen", side_effect=fake_urlopen):
            vec = self.find.embed_query("hello world")

        self.assertEqual(auth_headers, ["Bearer expired-tok", "Bearer fresh-tok"])
        self.assertAlmostEqual(vec[0], 0.6, places=5)
        self.assertAlmostEqual(vec[1], 0.8, places=5)

    def test_cli_compatibility_pr1(self):
        parsed = self.find.parse(["alpha", "--no-cache"])
        self.assertTrue(parsed[13])
        self.assertEqual(parsed[3], False)  # bare query stays offline lexical
        self.assertEqual(parsed[10], "sqlite")  # --hybrid default stays sqlite until PR 3
        parsed_fam = self.find.parse(["alpha", "--family", "ontology"])
        self.assertEqual(parsed_fam[2], "palantir")
        with self.assertRaises(self.find.UsageError):
            self.find.parse(["alpha", "--family", "unknown-family"])


class LexicalRelaxationTest(unittest.TestCase):
    def setUp(self):
        self.find = _load_find()
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = pathlib.Path(tmp.name)
        (self.root / "docs").mkdir()
        (self.root / "docs/withdrawn.md").write_text("# W\n\nalpha beta gamma delta\n", encoding="utf-8")
        (self.root / "docs/msm.md").write_text("# M\n\nalpha beta gamma\n", encoding="utf-8")
        (self.root / "docs/single.md").write_text("# S\n\nonly alpha appears here\n", encoding="utf-8")
        (self.root / "docs/ident.md").write_text("# I\n\nuse hnsw.iterative_scan flag\n", encoding="utf-8")

    def test_withdrawn_strict_hit_relaxes_to_msm_post_eligibility(self):
        tier = {}
        terms = [["alpha"], ["beta"], ["gamma"], ["delta"]]
        hits, _ = self.find._collect_hybrid_lexical(
            self.root, ["docs"], {}, terms, terms, terms,
            withdrawn={"docs/withdrawn.md"}, tier_out=tier,
        )
        self.assertEqual(tier["tier"], "relaxed_msm")
        eligible = [h for h in hits if h["rel"] != "docs/withdrawn.md"]
        self.assertTrue(any(h["rel"] == "docs/msm.md" for h in eligible))

    def test_tier3_or_fallback_prevents_false_zero(self):
        tier = {}
        terms = [["alpha"], ["nonexistent1"], ["nonexistent2"]]
        hits, _ = self.find._collect_hybrid_lexical(
            self.root, ["docs"], {}, terms, terms, terms,
            withdrawn=set(), tier_out=tier,
        )
        self.assertEqual(tier["tier"], "relaxed_or_fallback")
        self.assertTrue(any(h["rel"] == "docs/single.md" for h in hits))

    def test_dotted_identifier_and_alias_dedupe(self):
        tier = {}
        terms = [["hnsw.iterative_scan"], ["hnsw.iterative_scan"], ["otherword"]]
        hits, _ = self.find._collect_hybrid_lexical(
            self.root, ["docs"], {}, terms, terms, terms,
            withdrawn=set(), tier_out=tier,
        )
        self.assertIn(tier["tier"], ("relaxed_msm", "relaxed_or_fallback"))
        self.assertTrue(any(h["rel"] == "docs/ident.md" for h in hits))

    def test_stopword_only_query_falls_back_to_word_terms(self):
        tier = {}
        terms = [["the"], ["of"]]
        (self.root / "docs/stop.md").write_text("# S\n\nthe theory of constraints\n", encoding="utf-8")
        hits, _ = self.find._collect_hybrid_lexical(
            self.root, ["docs"], {}, terms, terms, [],
            withdrawn=set(), tier_out=tier,
        )
        self.assertTrue(len(hits) >= 1)


if __name__ == "__main__":
    unittest.main()
