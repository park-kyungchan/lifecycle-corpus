"""ci/check_theory.py on scratch trees of invented notes: one test for each requirement of specs/theory.md."""
import ast
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
NOTE = """---
title: "Invented theory of kiwis"
class: "theory-note"
author_model: "Invented Model 1"
written: "2026-01-02"
reference: "Bird, K. (1999). On kiwis. Journal of Invented Birds, 1(2), 3-4."
reference_confirmed: "named blind and alike by models of two families, 2026-01-02"
asked_by: [2, 7]
---

## Claim
A kiwi counts its eggs.
It does so slowly.

## Concepts
- Egg: what is counted.

## Misconceptions it explains
- An egg is counted twice.

## On items of grade 3
- Question 2: the item shows two eggs.
- Question 7: the item shows seven eggs.

## Limits
Kiwis only.
"""
README = """# theory/

| File | Theory | Questions |
| --- | --- | --- |
| [kiwi.md](kiwi.md) | Invented theory of kiwis | 2, 7 |

After the table.
"""


class CheckTheory(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = pathlib.Path(tmp.name)
        (self.root / "ci").mkdir()
        shutil.copy2(ROOT / "ci" / "check_theory.py", self.root / "ci" / "check_theory.py")

    def write(self, rel, text):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")

    def run_check(self, note=NOTE, readme=README):
        self.write("theory/kiwi.md", note)
        self.write("theory/README.md", readme)
        return self.run_only()

    def run_only(self):
        r = subprocess.run([sys.executable, "-I", "-B", "ci/check_theory.py"], cwd=self.root, capture_output=True,
                           text=True)
        return r.returncode, r.stdout.splitlines()

    def refused(self, code, note=NOTE, readme=README):
        got, out = self.run_check(note, readme)
        self.assertEqual((got, out[:-1]), (1, [code]), out)
        self.assertEqual(out[-1], "theory: 1 notes, 1 errors")

    def test_no_root(self):
        self.assertEqual(self.run_only(), (0, ["theory: no root"]))

    def test_a_true_tree_passes(self):
        self.assertEqual(self.run_check(), (0, ["theory: 1 notes, 0 errors"]))

    def test_file_unexpected(self):
        for name in ("Kiwi.md", "kiwi.txt", "sub/kiwi.md"):
            with self.subTest(name):
                self.write("theory/" + name, NOTE)
                self.refused(f"file_unexpected@theory/{name}")
                (self.root / "theory" / name).unlink()

    def test_front_matter_invalid(self):
        for old, new in (('class: "theory-note"', 'class: "note"'), ('written: "2026-01-02"', 'written: "2026-02-30"'),
                         ('author_model: "Invented Model 1"\n', ""), ('"Invented Model 1"', '" "'),
                         ("On kiwis. Journal of Invented Birds, 1(2), 3-4.", ""), ("(1999)", "(no year)"),
                         ("named blind and alike by models of two families, 2026-01-02", "checked by a model"),
                         ("families, 2026-01-02", "families, 2026-13-02"),
                         ("[2, 7]", "[7, 2]"), ("[2, 7]", "[]"), ("[2, 7]", '"2, 7"'), ("[2, 7]", "[2, 2, 7]")):
            with self.subTest(new or old):
                self.refused("front_matter_invalid@theory/kiwi.md", NOTE.replace(old, new, 1))

    def test_sections_invalid(self):
        swapped = NOTE.replace("## Concepts", "## X").replace("## Claim", "## Concepts").replace("## X", "## Claim")
        for note in (NOTE.replace("## Limits", "## Bounds"), swapped, NOTE.replace("Kiwis only.\n", "\n"),
                     NOTE.replace("## Claim\n", "## Claim\n### More\n")):
            with self.subTest():
                self.refused("sections_invalid@theory/kiwi.md", note)

    def test_length_invalid(self):
        self.refused("length_invalid@theory/kiwi.md", NOTE.replace("It does so slowly.\n", "It does.\n" * 21))
        self.refused("length_invalid@theory/kiwi.md",
                     NOTE.replace("It does so slowly.\n", "").replace("\n\n## ", "\n## "))

    def test_questions_differ(self):
        self.refused("questions_differ@theory/kiwi.md", NOTE.replace("- Question 7:", "- Question 8:"))
        self.refused("questions_differ@theory/kiwi.md", NOTE.replace("- Question 7: the item shows seven eggs.\n", ""))

    def test_quotation_too_long(self):
        eight, nine = " ".join("abcdefgh"), " ".join("abcdefghi")
        self.assertEqual(self.run_check(NOTE.replace("Kiwis only.", f'Kiwis "{eight}" only.'))[0], 0)
        for q in (f'"{nine}"', f"\u201c{nine}\u201d"):
            self.refused("quotation_too_long@theory/kiwi.md:26", NOTE.replace("Kiwis only.", f"Kiwis {q} only."))

    def test_the_table_and_the_files_are_the_same(self):
        row = "| [kiwi.md](kiwi.md) | Invented theory of kiwis | 2, 7 |\n"
        self.refused("row_missing@theory/kiwi.md", readme=README.replace(row, ""))
        self.refused("row_without_file@theory/README.md:6",
                     readme=README.replace(row, row + row.replace("kiwi.md", "emu.md")))
        self.refused("row_without_file@theory/README.md:6", readme=README.replace(row, row + row))
        self.refused("row_differs@theory/README.md:5", readme=README.replace("2, 7 |", "2 |"))
        self.refused("row_differs@theory/README.md:5", readme=README.replace("theory of kiwis", "theory of emus"))
        code, out = self.run_check(readme=README.replace("| 2, 7 |", "| two |"))
        self.assertEqual((code, out[:-1]), (1, ["row_invalid@theory/README.md:5", "row_missing@theory/kiwi.md"]))

    def test_imports_only_the_standard_library_and_opens_no_network(self):
        tree = ast.parse((ROOT / "ci" / "check_theory.py").read_text(encoding="utf-8"))
        names = {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
        self.assertEqual(names, {"datetime", "json", "pathlib", "re", "sys"})
        self.assertFalse([n for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)])


if __name__ == "__main__":
    unittest.main()
