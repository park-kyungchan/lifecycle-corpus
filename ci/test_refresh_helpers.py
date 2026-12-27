"""Tests for tools/compare_words.py and tools/talk_validate.py."""
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


class TestCompareWords(unittest.TestCase):
    def run_tool(self, *args):
        return subprocess.run(
            [sys.executable, "-I", "-B", str(ROOT / "tools" / "compare_words.py"), *args],
            capture_output=True, text=True,
        )

    def test_strips_yaml_front_matter_before_diffing(self):
        with tempfile.TemporaryDirectory() as tmp:
            a = pathlib.Path(tmp) / "a.md"
            b = pathlib.Path(tmp) / "b.md"
            a.write_text("---\ntitle: \"One\"\ndate_copied: 2026-12-01\n---\n\nHello world from [docs](https://a.example).\n", encoding="utf-8")
            b.write_text("---\ntitle: \"Two\"\nsource: https://b.example\n---\n\nHello world from [docs](https://b.example).\n", encoding="utf-8")
            r = self.run_tool(str(a), str(b))
            self.assertEqual(r.returncode, 0, r.stderr)
            lines = r.stdout.strip().splitlines()
            self.assertEqual(lines, ["4 4"])

    def test_reports_word_difference_and_bad_usage(self):
        with tempfile.TemporaryDirectory() as tmp:
            a = pathlib.Path(tmp) / "a.md"
            b = pathlib.Path(tmp) / "b.md"
            a.write_text("alpha beta gamma\n", encoding="utf-8")
            b.write_text("alpha delta gamma\n", encoding="utf-8")
            r = self.run_tool(str(a), str(b))
            self.assertEqual(r.returncode, 0)
            self.assertIn("replace", r.stdout)
        self.assertEqual(self.run_tool().returncode, 2)


class TestTalkValidate(unittest.TestCase):
    def make_session(self, body_words, heading="## Corrections log"):
        fm_keys = [
            "event", "index", "video_id", "title", "url", "duration", "session_type",
            "speakers", "products", "organizations", "summary", "keywords", "source", "corrections",
        ]
        fm = "\n".join(f"{k}: x" for k in fm_keys)
        tr = "[00:00] " + " ".join(f"word{i}" for i in range(body_words))
        return f"---\n{fm}\n---\n\n## TL;DR\nx\n\n## Outline\nx\n\n## Transcript\n{tr}\n\n## Key facts\nx\n\n{heading}\nx\n"

    def run_tool(self, *args):
        return subprocess.run(
            [sys.executable, "-I", "-B", str(ROOT / "tools" / "talk_validate.py"), *args],
            capture_output=True, text=True,
        )

    def test_ratio_threshold_90_percent_and_exact_corrections_log_heading(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = pathlib.Path(tmp) / "raw.txt"
            src.write_text("[00:00] " + " ".join(f"word{i}" for i in range(100)) + "\n", encoding="utf-8")

            s87 = pathlib.Path(tmp) / "s87.md"
            s87.write_text(self.make_session(87), encoding="utf-8")
            r87 = self.run_tool(str(s87), str(src))
            self.assertEqual(r87.returncode, 1)
            self.assertFalse(json.loads(r87.stdout)["ok"])

            s90_bad = pathlib.Path(tmp) / "s90_bad.md"
            s90_bad.write_text(self.make_session(90, heading="## Corrections"), encoding="utf-8")
            r90_bad = self.run_tool(str(s90_bad), str(src))
            self.assertEqual(r90_bad.returncode, 1)
            self.assertFalse(json.loads(r90_bad.stdout)["sections"])

            s90 = pathlib.Path(tmp) / "s90.md"
            s90.write_text(self.make_session(90), encoding="utf-8")
            r90 = self.run_tool(str(s90), str(src))
            self.assertEqual(r90.returncode, 0, r90.stdout + r90.stderr)
            self.assertTrue(json.loads(r90.stdout)["ok"])

        self.assertEqual(self.run_tool().returncode, 2)


if __name__ == "__main__":
    unittest.main()
