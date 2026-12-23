"""./check on a scratch copy: each fault makes it exit non-zero without `check: ok`."""
import hashlib
import importlib.util
import json
import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


def sums(root):
    lines = []
    for p in sorted(q for q in root.rglob("*") if q.is_file() and q.name != "SHA256SUMS"
                    and "__pycache__" not in q.parts):
        rel = p.relative_to(root).as_posix()
        lines.append(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {rel}\n")
    (root / "SHA256SUMS").write_text("".join(lines), encoding="utf-8")


def run(root):
    r = subprocess.run(["./check"], cwd=root, capture_output=True, text=True)
    return r.returncode, r.stdout


class CheckTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = pathlib.Path(tmp.name)
        for name in ("check", "check-routes.py"):
            shutil.copy2(ROOT / name, self.root / name)
        (self.root / "docs").mkdir()
        (self.root / "docs" / "a.md").write_text("one\ntwo\nthree\n", encoding="utf-8")
        (self.root / "ROUTES.md").write_text("- Q: docs/a.md:1-3\n", encoding="utf-8")
        (self.root / "ci").mkdir()
        for name in ("check_palantir.py", "check_anthropic.py", "check_official.py", "check_youtube.py",
                     "check_transcripts.py", "check_theory.py"):
            shutil.copy2(ROOT / "ci" / name, self.root / "ci" / name)
        (self.root / "ci" / "test_ok.py").write_text(
            "import unittest\n\nclass T(unittest.TestCase):\n    def test(self):\n        pass\n",
            encoding="utf-8")
        sums(self.root)

    def test_passes(self):
        code, out = run(self.root)
        self.assertEqual(code, 0, out)
        self.assertEqual(out.strip().splitlines()[-1], "check: ok")
        self.assertIn("palantir: no root", out)
        self.assertIn("anthropic: no root", out)
        self.assertIn("official: no root", out)
        self.assertIn("youtube: no root", out)
        self.assertIn("theory: no root", out)

    def test_wrong_checksum(self):
        (self.root / "docs" / "a.md").write_text("one\ntwo\nthree\nfour\n", encoding="utf-8")
        code, out = run(self.root)
        self.assertNotEqual(code, 0)
        self.assertNotIn("check: ok", out)

    def test_route_out_of_range(self):
        (self.root / "ROUTES.md").write_text("- Q: docs/a.md:1-9\n", encoding="utf-8")
        sums(self.root)
        code, out = run(self.root)
        self.assertNotEqual(code, 0)
        self.assertNotIn("check: ok", out)
        self.assertIn("route_out_of_range", out)

    def test_route_into_palantir(self):
        (self.root / "palantir").mkdir()
        (self.root / "palantir" / "b.md").write_text("one\ntwo\n", encoding="utf-8")
        (self.root / "ROUTES.md").write_text("- Q: docs/a.md:1-3\n- R: palantir/b.md:1-2\n",
                                             encoding="utf-8")
        sums(self.root)
        code, out = run(self.root)
        self.assertEqual(code, 0, out)
        self.assertIn("routes: 2 ranges, 0 errors", out)
        (self.root / "ROUTES.md").write_text("- R: palantir/b.md:1-3\n", encoding="utf-8")
        sums(self.root)
        code, out = run(self.root)
        self.assertNotEqual(code, 0)
        self.assertIn("route_out_of_range@ROUTES.md:1 palantir/b.md:1-3", out)

    def test_route_into_anthropic(self):
        (self.root / "anthropic").mkdir()
        (self.root / "anthropic" / "b.md").write_text("one\ntwo\n", encoding="utf-8")
        (self.root / "ROUTES.md").write_text("- Q: docs/a.md:1-3\n- R: anthropic/b.md:1-2; :2\n",
                                             encoding="utf-8")
        sums(self.root)
        code, out = run(self.root)
        self.assertEqual(code, 0, out)
        self.assertIn("routes: 3 ranges, 0 errors", out)
        (self.root / "ROUTES.md").write_text("- R: anthropic/b.md:1-2; :3\n", encoding="utf-8")
        sums(self.root)
        code, out = run(self.root)
        self.assertNotEqual(code, 0)
        self.assertIn("route_out_of_range@ROUTES.md:1 anthropic/b.md:3-3", out)

    def test_order_palantir_anthropic_official(self):
        (self.root / "anthropic" / "index").mkdir(parents=True)
        (self.root / "anthropic" / "index" / "manifest.jsonl").write_text("", encoding="utf-8")
        (self.root / "ci" / "test_bad.py").write_text(
            "import unittest\n\nclass T(unittest.TestCase):\n    def test(self):\n"
            "        print('test ran')\n", encoding="utf-8")
        sums(self.root)
        code, out = run(self.root)
        self.assertNotEqual(code, 0)
        self.assertIn("index_file_missing@anthropic/README.md", out)
        self.assertLess(out.index("palantir: no root"), out.index("anthropic: 1 files, 0 routes,"))
        self.assertNotIn("official:", out)
        self.assertNotIn("test ran", out)

    def test_palantir_root_refused(self):
        (self.root / "palantir" / "index").mkdir(parents=True)
        (self.root / "palantir" / "index" / "manifest.jsonl").write_text("", encoding="utf-8")
        sums(self.root)
        code, out = run(self.root)
        self.assertNotEqual(code, 0)
        self.assertNotIn("check: ok", out)
        self.assertIn("index_file_missing@palantir/README.md", out)
        self.assertRegex(out.strip().splitlines()[-1], r"^palantir: 1 files, 0 routes, [0-9]+ errors$")

    def test_order_checksums_palantir_tests(self):
        (self.root / "palantir" / "index").mkdir(parents=True)
        (self.root / "palantir" / "index" / "manifest.jsonl").write_text("", encoding="utf-8")
        (self.root / "ci" / "test_bad.py").write_text(
            "import unittest\n\nclass T(unittest.TestCase):\n    def test(self):\n"
            "        print('test ran')\n", encoding="utf-8")
        sums(self.root)
        code, out = run(self.root)
        self.assertNotEqual(code, 0)
        self.assertIn("palantir:", out)
        self.assertNotIn("test ran", out)
        (self.root / "docs" / "a.md").write_text("changed\n", encoding="utf-8")
        code, out = run(self.root)
        self.assertNotEqual(code, 0)
        self.assertNotIn("palantir:", out)

    def test_order_palantir_official_tests(self):
        (self.root / "official" / "x").mkdir(parents=True)
        (self.root / "official" / "README.md").write_text(
            "| Vendor | File | Source URL | Fetched (UTC) | Bytes | sha256 |\n| --- | --- | --- | --- | --- | --- |\n"
            f"| x | `official/x/llms.txt` | https://x.example.org/llms.txt | 2026-01-02 | 1 | {'0' * 64} |\n",
            encoding="utf-8")
        (self.root / "ci" / "test_bad.py").write_text(
            "import unittest\n\nclass T(unittest.TestCase):\n    def test(self):\n"
            "        print('test ran')\n", encoding="utf-8")
        sums(self.root)
        code, out = run(self.root)
        self.assertNotEqual(code, 0)
        self.assertIn("file_missing@official/x/llms.txt", out)
        self.assertLess(out.index("palantir: no root"), out.index("official: 1 files, 1 errors"))
        self.assertNotIn("test ran", out)

    def test_order_official_youtube_tests(self):
        (self.root / "youtube").mkdir()
        (self.root / "youtube" / "README.md").write_text("# youtube/\n", encoding="utf-8")
        (self.root / "youtube" / "notes.txt").write_text("x\n", encoding="utf-8")
        (self.root / "ci" / "test_bad.py").write_text(
            "import unittest\n\nclass T(unittest.TestCase):\n    def test(self):\n"
            "        print('test ran')\n", encoding="utf-8")
        sums(self.root)
        code, out = run(self.root)
        self.assertNotEqual(code, 0)
        self.assertIn("file_unexpected@youtube/notes.txt", out)
        self.assertLess(out.index("official: no root"), out.index("youtube: 2 files, 1 errors"))
        self.assertNotIn("test ran", out)

    def test_order_youtube_transcripts_tests(self):
        spec = importlib.util.spec_from_file_location("cy", ROOT / "ci" / "check_youtube.py")
        cy = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cy)
        fm = {"title": "x", "channel": "Cloud X Berry", "video_id": "aaaaaaaaaaa",
              "url": "https://www.youtube.com/watch?v=aaaaaaaaaaa", "upload_date": "2026-12-05", "duration": "1:40",
              "captions": "gemini-vertex", "track": "en", "fetched": "2026-12-08", "text": cy.TEXTS[1],
              "prompt_version": "v1", "fps": "1", "resolution": "low", "chunk_seconds": "60", "covered_seconds": "100"}
        name = "2026-12-05-aaaaaaaaaaa.md"
        folder = self.root / "youtube" / "cloudxberry"
        folder.mkdir(parents=True)
        (self.root / "youtube" / "README.md").write_text("# youtube/\n", encoding="utf-8")
        head = "".join(f"{k}: {json.dumps(v)}\n" for k, v in fm.items())
        (folder / name).write_text(f"---\n{head}---\n# x\n\n[00:30] a\n\n[00:10] b\n", encoding="utf-8")
        (folder / "INDEX.md").write_text(cy.render_index("cloudxberry", [
            {"date": "2026-12-05", "id": "aaaaaaaaaaa", "title": "x", "length": "1:40", "file": name}]), encoding="utf-8")
        (self.root / "ci" / "test_bad.py").write_text(
            "import unittest\n\nclass T(unittest.TestCase):\n    def test(self):\n"
            "        print('test ran')\n", encoding="utf-8")
        sums(self.root)
        code, out = run(self.root)
        self.assertNotEqual(code, 0)
        self.assertIn("youtube: 3 files, 0 errors", out)
        self.assertLess(out.index("youtube: 3 files, 0 errors"), out.index(f"youtube/cloudxberry/{name} timestamps"))
        self.assertIn("transcripts: 1 files, 0 captions, 0 legacy, 1 multimodal, 1 failing", out)
        self.assertNotIn("test ran", out)

    def test_order_transcripts_theory_tests(self):
        (self.root / "theory").mkdir()
        (self.root / "theory" / "README.md").write_text("# theory/\n", encoding="utf-8")
        (self.root / "theory" / "notes.txt").write_text("x\n", encoding="utf-8")
        (self.root / "ci" / "test_bad.py").write_text(
            "import unittest\n\nclass T(unittest.TestCase):\n    def test(self):\n"
            "        print('test ran')\n", encoding="utf-8")
        sums(self.root)
        code, out = run(self.root)
        self.assertNotEqual(code, 0)
        self.assertIn("file_unexpected@theory/notes.txt", out)
        self.assertLess(out.index("transcripts: 0 files"), out.index("theory: 0 notes, 1 errors"))
        self.assertNotIn("test ran", out)

    def test_failing_test(self):
        (self.root / "ci" / "test_bad.py").write_text(
            "import unittest\n\nclass T(unittest.TestCase):\n    def test(self):\n        self.fail('x')\n",
            encoding="utf-8")
        sums(self.root)
        code, out = run(self.root)
        self.assertNotEqual(code, 0)
        self.assertNotIn("check: ok", out)


if __name__ == "__main__":
    unittest.main()
