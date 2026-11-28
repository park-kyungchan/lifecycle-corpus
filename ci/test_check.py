"""./check on a scratch copy: each fault makes it exit non-zero without `check: ok`."""
import hashlib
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
        (self.root / "ci" / "test_ok.py").write_text(
            "import unittest\n\nclass T(unittest.TestCase):\n    def test(self):\n        pass\n",
            encoding="utf-8")
        sums(self.root)

    def test_passes(self):
        code, out = run(self.root)
        self.assertEqual(code, 0, out)
        self.assertEqual(out.strip().splitlines()[-1], "check: ok")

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
