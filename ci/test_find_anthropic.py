"""tools/find.py --root anthropic on scratch copies of ci/fixtures/anthropic/valid (specs/anthropic.md R16)."""
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIXTURE = ROOT / "ci" / "fixtures" / "anthropic" / "valid"
HIT = re.compile(r"(anthropic/writing/\S+):([0-9]+)-([0-9]+) · ([0-9]+) lines · (writing: [a-z/-]+) · ([^·]+) · (.+)\Z")


class FindAnthropic(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = pathlib.Path(tmp.name)
        shutil.copytree(FIXTURE, self.root, dirs_exist_ok=True)
        (self.root / "tools").mkdir()
        shutil.copy2(ROOT / "tools" / "find.py", self.root / "tools" / "find.py")

    def run_find(self, *args):
        r = subprocess.run([sys.executable, "-I", "-B", "tools/find.py", "--rows", "--releases", str(self.root / "releases"), *args], cwd=self.root, capture_output=True)
        return r.returncode, r.stdout.decode("utf-8"), r.stderr.decode("utf-8")

    def hits(self, *args):
        code, out, err = self.run_find(*args)
        self.assertEqual(code, 0, out + err)
        return [HIT.match(line).groups() for line in out.splitlines() if HIT.match(line)], out

    def test_a_hit_names_its_kind_its_published_and_copy_dates(self):
        hits, out = self.hits("--root", "anthropic", "batch", "price")
        self.assertTrue(out.startswith("find: 1 hits for batch price in 1 of 4 files searched;"), out)
        self.assertEqual(hits, [("anthropic/writing/news/widget-launch.md", "14", "16", "20", "writing: news",
                                 "published 2026-02-10, copied 2026-03-01", "Introducing Widget Seven › Pricing")])

    def test_an_undated_copy_says_undated(self):
        hits, _ = self.hits("--root=anthropic", "ledger")
        self.assertEqual([(h[4], h[5]) for h in hits],
                         [("writing: resources/customer-stories", "undated, copied 2026-03-01")])
        hits, _ = self.hits("--root", "anthropic", "keeper names")
        self.assertEqual([(h[0], h[5]) for h in hits],
                         [("anthropic/writing/academy/intro.md", "undated, copy date not recorded")])

    def test_raw_index_maps_and_same_as_copies_are_left_out(self):
        twin = self.root / "anthropic/writing/news/widget-launch-twin.md"
        twin.write_bytes((self.root / "anthropic/writing/news/widget-launch.md").read_bytes())
        man = self.root / "anthropic/index/manifest.jsonl"
        rows = [json.loads(x) for x in man.read_text(encoding="utf-8").splitlines()]
        rows.append({"path": "anthropic/writing/news/widget-launch-twin.md", "sha256": "0" * 64, "class": "writing",
                     "source": None, "copied": None, "title": None, "former": [],
                     "same_as": "anthropic/writing/news/widget-launch.md"})
        man.write_text("".join(json.dumps(r) + "\n" for r in sorted(rows, key=lambda r: r["path"])), encoding="utf-8")
        hits, out = self.hits("--root", "anthropic", "Widget", "Seven")
        self.assertNotIn("twin", out)
        self.assertTrue(all(h[0].startswith("anthropic/writing/") for h in hits))
        code, out, _ = self.run_find("--root", "anthropic", "Provenance", "notes")
        self.assertEqual(code, 1)
        self.assertEqual(out, "no hits for provenance notes; searched 4 files\nsearch: scan\n")

    def test_the_checklist_holds_only_the_qualifiers_without_records(self):
        _, out = self.hits("--root", "anthropic", "batch", "price")
        tail = out[out.index("answer checklist:"):].splitlines()
        self.assertEqual(tail[0], "answer checklist: the answer form of anthropic/START.md, from what this output showed:")
        self.assertEqual(len(tail), 2)
        self.assertTrue(tail[1].startswith("  - re-read each cited range: copy every qualifier"))

    def test_the_default_call_reads_every_root_and_root_narrows_it(self):
        hits, out = self.hits("crate")
        self.assertTrue(out.startswith("find: 6 hits for crate in 4 of 5 files searched;"), out)
        self.assertEqual(hits, self.hits("--root", "anthropic", "crate")[0])
        self.assertIn("answer checklist: the answer form of anthropic/START.md", out)
        for root, n in (("palantir", 0), ("docs", 1), ("youtube", 0)):
            code, out, _ = self.run_find("--root", root, "crate")
            self.assertEqual((code, out), (1, f"no hits for crate; searched {n} files\nsearch: scan\n"), root)
        code, out, _ = self.run_find("outside")
        self.assertEqual(code, 0, out)
        self.assertIn("\ndocs/other/a.md:1-1 · 1 lines · docs · undated · (no heading)\n", out)

    def test_an_unknown_root_is_a_usage_error(self):
        for args in (["--root", "nowhere", "crate"], ["--root"], ["crate", "--root="]):
            code, out, err = self.run_find(*args)
            self.assertEqual(code, 2, args)
            self.assertIn("usage: python3 -I -B tools/find.py", err)


if __name__ == "__main__":
    unittest.main()
