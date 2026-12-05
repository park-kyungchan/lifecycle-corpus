"""ci/check_official.py and tools/refresh_official.py on scratch trees: one test for each refusal and outcome.

Each test writes an invented root official/ into a scratch tree beside copies of the two programs,
makes one fault and runs the check there; the refresh is run with a stand-in for the network.
"""
import hashlib
import importlib.util
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
HEADER = "| Vendor | File | Source URL | Fetched (UTC) | Bytes | sha256 |\n| --- | --- | --- | --- | --- | --- |\n"
FILES = {
    "official/alpha/llms.txt": ("https://alpha.example.org/llms.txt", b"# Alpha\n\n- [Start](https://alpha.example.org/start.md)\n"),
    "official/beta/guide.md": ("https://beta.example.org/guide.md", b"# Beta guide\n"),
}


def row(path, url, data, date="2026-01-02"):
    vendor = path.split("/")[1]
    return f"| {vendor} | \x60{path}\x60 | {url} | {date} | {len(data)} | {hashlib.sha256(data).hexdigest()} |\n"


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = pathlib.Path(tmp.name)
        for rel in ("ci/check_official.py", "tools/refresh_official.py"):
            (self.root / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / rel, self.root / rel)
        for path, (_, data) in FILES.items():
            self.put(path, data)
        self.readme("".join(row(p, u, d) for p, (u, d) in FILES.items()))

    def put(self, rel, data):
        (self.root / rel).parent.mkdir(parents=True, exist_ok=True)
        (self.root / rel).write_bytes(data)

    def readme(self, rows, header=HEADER):
        self.put("official/README.md", ("# official/\n\nText.\n\n## Files\n\n" + header + rows).encode())

    def run_check(self):
        r = subprocess.run([sys.executable, "-I", "-B", "ci/check_official.py"], cwd=self.root,
                           capture_output=True, text=True)
        return r.returncode, r.stdout.strip().splitlines()


class CheckTest(Base):
    def assertRefused(self, refusal):
        code, out = self.run_check()
        self.assertEqual(code, 1, out)
        self.assertIn(refusal, out)
        self.assertRegex(out[-1], r"^official: [0-9]+ files, [1-9][0-9]* errors$")

    def test_valid(self):
        code, out = self.run_check()
        self.assertEqual((code, out), (0, ["official: 3 files, 0 errors"]))

    def test_no_root(self):
        shutil.rmtree(self.root / "official")
        self.assertEqual(self.run_check(), (0, ["official: no root"]))

    def test_table_missing(self):
        self.readme("", header="| Vendor | File |\n| --- | --- |\n")
        self.assertRefused("table_missing@official/README.md")

    def test_row_invalid(self):
        url, data = FILES["official/alpha/llms.txt"]
        good = row("official/beta/guide.md", *FILES["official/beta/guide.md"])
        bad = [
            row("official/alpha/llms.txt", url, data).replace("| alpha |", "| gamma |"),
            row("official/alpha/llms.txt", "http://alpha.example.org/llms.txt", data),
            row("official/alpha/llms.txt", url, data, date="2026-1-2"),
            row("official/alpha/llms.txt", url, data).replace(hashlib.sha256(data).hexdigest(), "f" * 63),
            row("official/alpha/llms.txt", url, data).replace(" | 2026-01-02 |", " |"),
            row("official/alpha/../llms.txt", url, data).replace("| .. |", "| alpha |"),
            row("official/README.md", url, data).replace("| README.md |", "| alpha |"),
        ]
        for line in bad:
            with self.subTest(line=line):
                self.readme(line + good)
                self.assertRefused("row_invalid@official/README.md:9")

    def test_row_duplicate(self):
        rows = [row(p, u, d) for p, (u, d) in FILES.items()]
        self.readme(rows[0] + rows[0] + rows[1])
        self.assertRefused("row_duplicate@official/README.md:10")

    def test_rows_unsorted(self):
        rows = [row(p, u, d) for p, (u, d) in FILES.items()]
        self.readme(rows[1] + rows[0])
        self.assertRefused("rows_unsorted@official/README.md:10")

    def test_file_missing(self):
        (self.root / "official/beta/guide.md").unlink()
        self.assertRefused("file_missing@official/beta/guide.md")

    def test_bytes_mismatch(self):
        self.put("official/beta/guide.md", b"# Beta guide, longer\n")
        self.assertRefused("bytes_mismatch@official/beta/guide.md")

    def test_sha256_mismatch(self):
        self.put("official/beta/guide.md", b"# Beta GUIDE\n")
        code, out = self.run_check()
        self.assertIn("sha256_mismatch@official/beta/guide.md", out)
        self.assertNotIn("bytes_mismatch@official/beta/guide.md", out)
        self.assertEqual(code, 1)

    def test_file_unlisted(self):
        self.put("official/alpha/analysis.md", b"# A summary written here\n")
        self.assertRefused("file_unlisted@official/alpha/analysis.md")


class RefreshTest(Base):
    def setUp(self):
        super().setUp()
        spec = importlib.util.spec_from_file_location("refresh_official", self.root / "tools" / "refresh_official.py")
        self.tool = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.tool)
        self.served = {u: (d, "text/plain; charset=utf-8", u) for u, d in FILES.values()}
        sums = sorted(p.relative_to(self.root).as_posix() for p in self.root.rglob("*") if p.is_file())
        self.put("SHA256SUMS", "".join(f"{hashlib.sha256((self.root / n).read_bytes()).hexdigest()}  {n}\n"
                                       for n in sums).encode())

    def get(self, url):
        if url not in self.served:
            raise OSError(f"no route to {url}")
        return self.served[url]

    def refresh(self):
        return self.tool.refresh(self.root, get=self.get, today="2026-02-03")

    def readme_text(self):
        return (self.root / "official/README.md").read_text(encoding="utf-8")

    def test_unchanged_writes_nothing(self):
        before = self.readme_text()
        report, failed = self.refresh()
        self.assertEqual(failed, 0)
        self.assertEqual(report, ["unchanged official/alpha/llms.txt", "unchanged official/beta/guide.md",
                                  "refresh: 0 changed, 2 unchanged, 0 failed"])
        self.assertEqual(self.readme_text(), before)

    def test_changed_rewrites_file_row_and_sums(self):
        new = b"# Alpha\n\n- [Start](https://alpha.example.org/start.md)\n- [More](https://alpha.example.org/more.md)\n"
        url = FILES["official/alpha/llms.txt"][0]
        self.served[url] = (new, "text/plain", url)
        report, failed = self.refresh()
        self.assertEqual(failed, 0)
        self.assertIn(f"changed official/alpha/llms.txt {len(FILES['official/alpha/llms.txt'][1])} -> {len(new)}", report)
        self.assertEqual((self.root / "official/alpha/llms.txt").read_bytes(), new)
        self.assertIn(row("official/alpha/llms.txt", url, new, date="2026-02-03"), self.readme_text())
        self.assertEqual(self.run_check()[0], 0)
        r = subprocess.run(["sha256sum", "-c", "--quiet", "SHA256SUMS"], cwd=self.root, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_moved_url_is_recorded(self):
        url = FILES["official/beta/guide.md"][0]
        self.served[url] = (b"# Beta guide, moved\n", "text/markdown", "https://docs.beta.example.org/guide.md")
        report, _ = self.refresh()
        self.assertIn(f"moved {url} -> https://docs.beta.example.org/guide.md", report)
        self.assertIn("| beta | \x60official/beta/guide.md\x60 | https://docs.beta.example.org/guide.md | 2026-02-03 |",
                      self.readme_text())

    def test_refuses_html_empty_and_bad_json(self):
        url = FILES["official/beta/guide.md"][0]
        cases = [
            ((b"<!DOCTYPE html><html><body>Not found</body></html>", "text/html; charset=utf-8", url), "an HTML page"),
            ((b"# Looks like text\n", "text/html", url), "an HTML page"),
            ((b"\n  <html lang=\"en\"><head></head></html>", "text/plain", url), "an HTML page"),
            ((b"", "text/plain", url), "empty body"),
            ((b" \n", "text/plain", url), "empty body"),
        ]
        before = (self.root / "official/beta/guide.md").read_bytes()
        for served, why in cases:
            with self.subTest(why=why, body=served[0]):
                self.served[url] = served
                report, failed = self.refresh()
                self.assertEqual(failed, 1)
                self.assertTrue(any(line.startswith("failed official/beta/guide.md: " + why) for line in report), report)
                self.assertEqual((self.root / "official/beta/guide.md").read_bytes(), before)
        self.put("official/beta/spec.json", b"{}\n")
        self.readme(row("official/alpha/llms.txt", *FILES["official/alpha/llms.txt"])
                    + row("official/beta/spec.json", "https://beta.example.org/spec.json", b"{}\n"))
        self.served["https://beta.example.org/spec.json"] = (b"{not json", "application/json", "https://beta.example.org/spec.json")
        report, failed = self.refresh()
        self.assertEqual(failed, 1)
        self.assertIn("failed official/beta/spec.json: not JSON", report)

    def test_a_failed_fetch_goes_on(self):
        del self.served[FILES["official/alpha/llms.txt"][0]]
        report, failed = self.refresh()
        self.assertEqual(failed, 1)
        self.assertTrue(report[0].startswith("failed official/alpha/llms.txt: OSError"), report)
        self.assertEqual(report[-1], "refresh: 0 changed, 1 unchanged, 1 failed")

    def test_the_tool_imports_only_the_standard_library(self):
        text = (ROOT / "tools" / "refresh_official.py").read_text(encoding="utf-8")
        imported = {line.split()[1].split(".")[0] for line in text.splitlines() if line.startswith(("import ", "from "))}
        self.assertLessEqual(imported, set(sys.stdlib_module_names))


if __name__ == "__main__":
    unittest.main()
