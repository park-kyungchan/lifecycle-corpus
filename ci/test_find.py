"""tools/find.py on scratch copies of ci/fixtures/palantir/valid (specs/palantir.md R54).

Each test copies the invented fixture tree and the program into a scratch tree, adds the files it
needs and runs the program there, as an agent would from the corpus root.
"""
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIXTURE = ROOT / "ci" / "fixtures" / "palantir" / "valid"
DOC = "palantir/docs/widgetry/ledger/overview.md"
RULES = "palantir/docs/widgetry/ledger/rules.md"
API = "palantir/docs/widgetry/api/v2/get-crate.md"
BLOG = "palantir/writing/blog/crate-keys.md"
TALK2 = "palantir/talks/fair2/fair2-01.md"
MANIFEST = "palantir/index/manifest.jsonl"
SEARCHED = 8
BLOCK = re.compile(r"(palantir/\S+):([0-9]+)-([0-9]+) · (documentation|writing|community|talk transcript)"
                   r" · ([^·]+) · (.+)\n  ([0-9]+): (.*)\Z")


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = pathlib.Path(tmp.name)
        shutil.copytree(FIXTURE, self.root, dirs_exist_ok=True)
        (self.root / "tools").mkdir()
        shutil.copy2(ROOT / "tools" / "find.py", self.root / "tools" / "find.py")

    def write(self, rel, text):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(text.encode("utf-8"))

    def add_record(self, path, cls, **fields):
        rows = [json.loads(line) for line in (self.root / MANIFEST).read_text(encoding="utf-8").splitlines()]
        rec = {"path": path, "sha256": "0" * 64, "class": cls, "source": None, "copied": None,
               "title": None, "former": []}
        rec.update(fields)
        rows = sorted(rows + [rec], key=lambda r: r["path"])
        self.write(MANIFEST, "".join(json.dumps(r) + "\n" for r in rows))

    def run_find(self, *args):
        r = subprocess.run([sys.executable, "-I", "-B", "tools/find.py", *args], cwd=self.root,
                           capture_output=True)
        return r.returncode, r.stdout.decode("utf-8"), r.stderr.decode("utf-8")

    def hits(self, *args):
        """The blocks of a run with hits, each (path, a, b, class, date, heading path, line, text)."""
        code, out, err = self.run_find(*args)
        self.assertEqual(code, 0, out + err)
        lines = out.splitlines()
        self.assertTrue(lines[0].startswith("find: "), out)
        body = lines[1:]
        if body and body[-1].startswith("... "):
            body = body[:-1]
        self.assertEqual(len(body) % 2, 0, out)
        out_hits = []
        for k in range(0, len(body), 2):
            m = BLOCK.match(body[k] + "\n" + body[k + 1])
            self.assertIsNotNone(m, body[k:k + 2])
            path, a, b, cls, date, head, n, text = m.groups()
            out_hits.append((path, int(a), int(b), cls, date, head, int(n), text))
        return out_hits

    def no_hits(self, *args):
        code, out, err = self.run_find(*args)
        self.assertEqual(code, 1, out + err)
        return out


class Find(Base):
    def test_a_hit_names_its_section_class_date_heading_and_line(self):
        got = self.hits("stamp", "clerk")  # the talk's title "Stamps and rules" holds a word: it ranks first
        self.assertEqual(got[1], (DOC, 7, 9, "documentation", "copied 2026-01-15", "Ledger overview › Fields", 9,
                                  "The stamp is written by the yard clerk at the gate, never by the buyer."))
        self.assertEqual(got[0], (TALK2, 20, 22, "talk transcript", "fair2, date not recorded",
                                  "Stamps and rules at the second fair › Transcript", 21,
                                  "and that the clerk at the gate writes the stamp."))
        self.assertEqual(len(got), 2, got)
        self.write("palantir/writing/community/stamps.md",
                   "---\ntitle: Stamps\ndate_copied: \"2026-03-04\"\n---\n# Stamps\n\nThe clerk keeps the stamp.\n")
        got = self.hits("stamp", "clerk")
        self.assertIn(("palantir/writing/community/stamps.md", 5, 7, "community", "copied 2026-03-04", "Stamps", 7,
                       "The clerk keeps the stamp."), got)

    def test_case_insensitive_and_a_word_begins_a_word(self):
        self.assertEqual([h[0] for h in self.hits("LEDGER", "Rules")][:1], [RULES])
        self.assertIn(BLOG, [h[0] for h in self.hits("outlive")])
        self.no_hits("utlive")

    def test_words_are_anded_within_a_window_of_lines(self):
        self.write("palantir/docs/widgetry/ledger/window.md",
                   "# Window\n\nalpha here\n\n\n\nbeta far\n\n\n\n\n\n\n\n\n\ngamma near\n\n\ndelta near\n")
        self.add_record("palantir/docs/widgetry/ledger/window.md", "documentation")
        self.no_hits("alpha", "beta")
        self.assertEqual([h[6] for h in self.hits("gamma", "delta")], [17])

    def test_a_quoted_argument_is_a_phrase(self):
        self.assertEqual([(h[0], h[6]) for h in self.hits("a row is written")], [(RULES, 3)])
        self.assertIn(TALK2, [h[0] for h in self.hits("row", "written")])
        self.no_hits("written row")

    def test_the_section_is_at_most_40_lines(self):
        ((path, a, b, _, _, head, n, text),) = self.hits("rule line 70")
        self.assertEqual((path, n, head, text), (RULES, 70, "Ledger rules", "Rule line 70 of the invented ledger page says nothing new."))
        self.assertTrue(a <= 70 <= b and b - a + 1 <= 40, (a, b))

    def test_title_and_heading_matches_rank_first(self):
        body = "# Notes\n\nA quokka quokka quokka quokka here.\n"
        self.write("palantir/docs/widgetry/ledger/dense.md", body)
        self.write("palantir/docs/widgetry/ledger/heading.md", "# Notes\n\n## Quokka\n\nOne quokka.\n")
        self.write("palantir/docs/widgetry/ledger/titled.md", "# Notes\n\nOne quokka.\n")
        self.add_record("palantir/docs/widgetry/ledger/titled.md", "documentation", title="The quokka")
        got = [h[0].rsplit("/", 1)[1] for h in self.hits("quokka")]
        self.assertEqual(got, ["titled.md", "heading.md", "dense.md"])

    def test_docs_before_writing_before_talks_for_equal_scores(self):
        line = "The wombat crossed the yard."
        self.write("palantir/talks/fair3/fair3-01.md",
                   f"---\nevent: fair3\ntitle: T\nsynthesized: [Summary]\n---\n# T\n\n## Summary\n\n- wombat\n\n"
                   f"## Transcript\n\n{line}\n\n## Key facts\n\n- wombat\n")
        self.write("palantir/writing/blog/wombat.md", f"# Yard\n\n{line}\n")
        self.write("palantir/docs/widgetry/ledger/wombat.md", f"# Yard\n\n{line}\n")
        got = [(h[0], h[3], h[6]) for h in self.hits("wombat")]
        self.assertEqual(got, [("palantir/docs/widgetry/ledger/wombat.md", "documentation", 3),
                               ("palantir/writing/blog/wombat.md", "writing", 3),
                               ("palantir/talks/fair3/fair3-01.md", "talk transcript", 14)])

    def test_left_out_raw_index_maps_same_as_api_json_and_synthesized_sections(self):
        word = "zebrafinch"
        for rel in ("palantir/raw/zebra.md", "palantir/index/zebra.md", "palantir/maps/cells/zebra.md",
                    "palantir/talks/README.md", "palantir/talks/fair1/README.md", "palantir/talks/INDEX.md",
                    "palantir/docs/widgetry/ledger/twin.md"):
            self.write(rel, f"# Z\n\nA {word} line.\n")
        self.add_record("palantir/docs/widgetry/ledger/twin.md", "documentation", same_as=DOC)
        self.write(API, (self.root / API).read_text(encoding="utf-8") + f"\n\"{word}\": 1\n")
        self.write(TALK2, (self.root / TALK2).read_text(encoding="utf-8").replace(
            "- A rule is checked", f"- A {word} rule is checked"))
        out = self.no_hits(word)
        self.assertEqual(out, f"no hits for {word}; searched {SEARCHED} files\n")
        self.assertEqual([h[0] for h in self.hits("one crate by its key")], [API])

    def test_aliases_find_the_old_and_the_new_name(self):
        (self.root / "palantir/index/aliases.jsonl").unlink(missing_ok=True)
        self.assertEqual({h[0] for h in self.hits("yard key")}, {"palantir/docs/widgetry/announcements/2026-01.md"})
        self.write("palantir/index/aliases.jsonl", json.dumps(
            {"old": "crate key", "new": "yard key", "path": "palantir/docs/widgetry/announcements/2026-01.md",
             "lines": [10, 10], "basis": []}) + "\n")
        for args in (["yard key"], ["yard", "key"], ["Crate Key"]):
            with self.subTest(args):
                got = {h[0] for h in self.hits(*args)}
                self.assertTrue({DOC, BLOG, "palantir/docs/widgetry/announcements/2026-01.md"} <= got, got)

    def test_output_is_bounded_ranked_and_deterministic_and_writes_nothing(self):
        rows = "".join(f"## Part {k}\n\nThe heron {k} " + "x" * 300 + "\n\n" for k in range(400))
        for n in range(5):
            self.write(f"palantir/docs/widgetry/herons/h{n}.md", "# Birds\n\n" + rows)
        before = {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        code, out, _ = self.run_find("heron", "--max", "1000")
        self.assertEqual(code, 0)
        self.assertEqual({p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}, before)
        self.assertLessEqual(len(out.encode("utf-8")), 20480)
        self.assertRegex(out.splitlines()[-1], r"\A\.\.\. [0-9]+ more hits not shown")
        self.assertEqual(out.splitlines()[0][:40], "find: 2000 hits for heron in 5 of 13 fil")
        self.assertEqual(self.run_find("heron", "--max", "1000")[1], out)
        got = self.hits("heron", "--max", "4")
        self.assertEqual(len(got), 4)
        self.assertEqual([h[0][-5:] for h in got], ["h0.md", "h0.md", "h0.md", "h1.md"])

    def test_no_hits_and_usage(self):
        self.assertEqual(self.no_hits("nothing-like-this", "ever"),
                         f"no hits for nothing-like-this ever; searched {SEARCHED} files\n")
        for args in ([], ["--max", "0"], ["--max"], ["crate", "--max", "x"], ["--bogus", "crate"]):
            with self.subTest(args):
                code, out, err = self.run_find(*args)
                self.assertEqual((code, out), (2, ""))
                self.assertIn("usage: python3 -I -B tools/find.py", err)


if __name__ == "__main__":
    unittest.main()
