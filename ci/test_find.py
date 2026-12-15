"""tools/find.py on scratch copies of ci/fixtures/palantir/valid (specs/palantir.md R54).

Each test copies the invented fixture tree and the program into a scratch tree, adds the files it
needs and runs the program there, as an agent would from the corpus root.
"""
import contextlib
import importlib.util
import io
import json
import math
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIXTURE = ROOT / "ci" / "fixtures" / "palantir" / "valid"
DOC = "palantir/docs/widgetry/ledger/overview.md"
RULES = "palantir/docs/widgetry/ledger/rules.md"
API = "palantir/docs/widgetry/api/v2/get-crate.md"
BLOG = "palantir/writing/blog/crate-keys.md"
TALK2 = "palantir/talks/fair2/fair2-01.md"
MANIFEST = "palantir/index/manifest.jsonl"
SEARCHED = 9  # 8 under palantir/ and docs/other/a.md: the default call reads every root
ANN = "palantir/docs/widgetry/announcements/2026-01.md"
NOTES = "palantir/docs/widgetry/release-notes/2026.md"
QUALIFIERS = ("re-read each cited range: copy every qualifier (scope, exception, limit type, 'only', 'except',"
              " 'not') into the answer")
HIT = re.compile(r"((?:palantir|docs|youtube|anthropic)/\S+):([0-9]+)-([0-9]+) · ([0-9]+) lines · (documentation|writing|community|talk transcript|docs|synthesis|transcript|writing: [a-z/-]+)"
                 r" · ([^·]+) · (.+)\Z")
LINE = re.compile(r"  ([0-9]+): (.*)\Z")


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
        r = subprocess.run([sys.executable, "-I", "-B", "tools/find.py", "--releases", str(self.root / "releases"), *args], cwd=self.root,
                           capture_output=True)
        return r.returncode, r.stdout.decode("utf-8"), r.stderr.decode("utf-8")

    def blocks(self, *args):
        """The blocks of a run with hits, each a dict: path, a, b, count (the file's lines), cls, date,
        head, n (the matching line), text, notes (the indented lines under it); self.registry holds
        the lines of the registry block."""
        code, out, err = self.run_find(*args)
        self.assertEqual(code, 0, out + err)
        lines = out.splitlines()
        self.assertTrue(lines[0].startswith("find: "), out)
        k, self.registry = 1, []
        if len(lines) > 1 and lines[1].startswith("registry: "):
            k = 2
            while k < len(lines) and lines[k].startswith("  "):
                self.registry.append(lines[k][2:])
                k += 1
        got = []
        while k < len(lines):
            if lines[k].startswith("... "):
                self.assertTrue(lines[k + 1].startswith("answer checklist: "), out)
                k += 1
            if lines[k].startswith("answer checklist: "):
                self.checklist = [x[4:] for x in lines[k + 1:]]
                self.assertTrue(all(x.startswith("  - ") for x in lines[k + 1:]), out)
                self.assertLessEqual(len(lines) - k, 12, out)
                break
            m, n = HIT.match(lines[k]), LINE.match(lines[k + 1]) if k + 1 < len(lines) else None
            self.assertIsNotNone(m, lines[k])
            self.assertIsNotNone(n, lines[k:k + 2])
            path, a, b, count, cls, date, head = m.groups()
            notes, k = [], k + 2
            while k < len(lines) and lines[k].startswith("    "):
                notes.append(lines[k][4:])
                k += 1
            self.assertLessEqual(len(notes), 4, out)
            got.append({"path": path, "a": int(a), "b": int(b), "count": int(count), "cls": cls, "date": date,
                        "head": head, "n": int(n.group(1)), "text": n.group(2), "notes": notes})
        return got

    def hits(self, *args):
        """The blocks of a run with hits, each (path, a, b, class, date, heading path, line, text)."""
        return [(h["path"], h["a"], h["b"], h["cls"], h["date"], h["head"], h["n"], h["text"])
                for h in self.blocks(*args)]

    def notes(self, path, *args):
        """The notes of each block of path, in order."""
        return [h["notes"] for h in self.blocks(*args) if h["path"] == path]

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
        self.assertEqual([h["count"] for h in self.blocks("stamp", "clerk")][:2], [len(
            (self.root / TALK2).read_text(encoding="utf-8").splitlines()), 9])
        self.write("palantir/writing/community/stamps.md",
                   "---\ntitle: Stamps\ndate_copied: \"2026-03-04\"\n---\n# Stamps\n\nThe clerk keeps the stamp.\n")
        got = self.hits("stamp", "clerk")
        self.assertIn(("palantir/writing/community/stamps.md", 5, 7, "community", "copied 2026-03-04", "Stamps", 7,
                       "The clerk keeps the stamp."), got)

    def test_case_insensitive_and_a_word_begins_a_word(self):
        self.assertEqual([h[0] for h in self.hits("LEDGER", "Rules")][:1], [RULES])
        self.assertIn(BLOG, [h[0] for h in self.hits("outlive")])
        self.no_hits("utlive")

    def test_a_section_with_any_word_is_a_hit_ranked_by_bm25(self):
        self.write("palantir/docs/widgetry/ledger/window.md",
                   "# Window\n\nalpha here\n\n## Far\n\nbeta far\n\n## Both\n\ngamma near\n\ndelta near\n")
        self.add_record("palantir/docs/widgetry/ledger/window.md", "documentation")
        # OR: a section holding one word is a hit; at equal scores, path then line
        self.assertEqual([(h[1], h[6]) for h in self.hits("alpha", "beta")], [(1, 3), (5, 7)])
        # two "near" in a section beat one "beta" (both words in one section each)
        self.assertEqual([(h[1], h[6]) for h in self.hits("beta", "near")], [(9, 11), (5, 7)])
        self.assertEqual([(h[1], h[2], h[6]) for h in self.hits("gamma", "delta")], [(9, 13, 11)])
        # the rarer word weighs more: one "zander" beats one "yard" (in many sections)
        self.write("palantir/docs/widgetry/ledger/fish.md", "# Fish\n\nA zander here.\n\n## Other\n\nA yard here.\n")
        self.assertEqual(self.hits("zander", "yard")[0][:3], ("palantir/docs/widgetry/ledger/fish.md", 1, 3))
        # a word of the stop list is dropped; a phrase keeps its words
        self.assertEqual(self.hits("the", "zander"), self.hits("zander"))
        self.assertEqual(self.no_hits("the", "of"), f"no hits for the of; searched {SEARCHED + 2} files\n")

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
                   f"## Transcript\n\n### Yard\n\n{line}\n\n## Key facts\n\n- wombat\n")
        self.write("palantir/writing/blog/wombat.md", f"# Yard\n\n{line}\n")
        self.write("palantir/docs/widgetry/ledger/wombat.md", f"# Yard\n\n{line}\n")
        self.write("docs/other/wombat.md", f"# Yard\n\n{line}\n")
        got = [(h["path"], h["cls"], h["n"]) for h in self.blocks("wombat")]
        self.assertEqual(got, [("docs/other/wombat.md", "docs", 3),
                               ("palantir/docs/widgetry/ledger/wombat.md", "documentation", 3),
                               ("palantir/writing/blog/wombat.md", "writing", 3),
                               ("palantir/talks/fair3/fair3-01.md", "talk transcript", 16)])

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

    def test_a_hit_line_gives_the_line_count_of_its_file(self):
        self.write("palantir/docs/widgetry/ledger/count.md", "# Count\n\nOne ibis here.\n\nlast line without newline")
        self.write("palantir/docs/widgetry/ledger/count2.md", "# Count\n\nTwo ibis here.\n")
        got = {h["path"].rsplit("/", 1)[1]: h["count"] for h in self.blocks("ibis")}
        self.assertEqual(got, {"count.md": 5, "count2.md": 3})

    def test_a_conflict_on_the_hit_names_every_passage_and_the_current_value(self):
        full = ("conflict language-data.crate-key-name: What the key of a crate is called. Current: yard key"
                " (since 2026-01-20). Why: The dated announcement renames the crate key; the overview, copied"
                f" 2026-01-15, predates it. Passages: {DOC}:4-4 (undated) \"crate key\"{{mark}};"
                f" {ANN}:6-10 (2026-01-20) \"yard key, renamed from crate key\"")
        (notes,) = self.notes(DOC, "reused")
        self.assertEqual(notes, [full.format(mark=" [this hit]"),
                                 f"also known as: yard key (formerly crate key; {ANN}:6-10)"])
        # a hit elsewhere on the page names the conflict too, without the mark; then in short
        self.assertEqual(self.notes(DOC, "stamp", "clerk"), [
            [full.format(mark="")],
            ["conflict language-data.crate-key-name (in full above): this passage says \"crate key\"; current: yard key"
             " (since 2026-01-20)"]])

    def test_a_conflict_elsewhere_in_a_changes_copy_is_left_out_and_its_entry_date_is_given(self):
        notes = self.notes(ANN, "stamp service", "every yard")[0]
        self.assertEqual(notes, [f"published: 2026-01-05 (entry {ANN}:14-24: Stamp service now generally"
                                 " available [GA])"])
        (notes,) = self.notes(ANN, "keeps its crate key")
        self.assertTrue(notes[0].startswith("conflict language-data.crate-key-name: "), notes)
        self.assertIn(f"{ANN}:6-10 (2026-01-20) \"yard key, renamed from crate key\" [this hit]", notes[0])
        self.assertEqual(notes[1], f"published: 2026-01-20 (entry {ANN}:6-10: Crate keys renamed to yard keys)")
        (notes,) = self.notes(NOTES, "half the time")
        self.assertEqual(notes, [f"published: 2026-01-12 (entry {NOTES}:14-18: Faster ledger search)"])

    def test_announcements_that_link_to_a_page_give_its_newest_and_oldest_dates(self):
        self.write("palantir/docs/widgetry/announcements/2025-11.md",
                   "# Announcements\n\n## Rules arrive [Beta]\n\nDate published: 2025-11-03\n\n"
                   "See [rules](/widgetry/ledger/rules/#top).\n\n***\n\n## Additional highlights\n\n"
                   "### Rule lines\n\nMore [rules](https://docs.example.org/widgetry/ledger/rules/).\n")
        self.write("palantir/docs/widgetry/announcements/2025-12.md",
                   "# Announcements\n\n## Rules beta ends\n\nDate published: 2025-12-09\n\n"
                   "Read [the rules](/widgetry/ledger/rules/).\n")
        self.write("palantir/docs/widgetry/announcements/2026-02.md",
                   "# Announcements\n\n## Rules are generally available [GA]\n\nDate published: 2026-02-02\n\n"
                   "Read [the rules](../ledger/rules.md).\n")
        self.write("palantir/docs/widgetry/release-notes/twin.md",
                   "# Twin\n\n## Rules are generally available\n\n- Date: February 2, 2026 | Type: GA\n\n"
                   "[Rules](../ledger/rules.md) and [more](/widgetry/ledger/rules/) are GA.\n\n"
                   "## Rules in the future\n\n- Date: March 9, 2026 | Type: FEATURE\n\nNo link here.\n")
        self.write("palantir/docs/widgetry/announcements/copy.md",
                   "# Copy\n\n## Rules later\n\nDate published: 2026-06-01\n\n[rules](../ledger/rules.md)\n")
        self.add_record("palantir/docs/widgetry/announcements/copy.md", "documentation", same_as=ANN)
        notes = self.notes(RULES, "ledger", "rules")
        self.assertEqual(notes[0], [
            "announced: palantir/docs/widgetry/announcements/2026-02.md:3-7 (2026-02-02, newest) Rules are"
            " generally available [GA]",
            "announced: palantir/docs/widgetry/announcements/2025-11.md:13-15 (2025-11, oldest) Additional"
            " highlights › Rule lines · +3 more in palantir/maps/changes/2026-02.md, palantir/maps/changes/2025-12.md,"
            " palantir/maps/changes/2025-11.md"])
        for later in notes[1:]:
            self.assertEqual(later, ["announced: as above for this page (5 entries, newest 2026-02-02, oldest"
                                     " 2025-11)"])
        self.assertFalse([n for n in self.notes(DOC, "chosen once")[0] if n.startswith("announced")])
        self.write("palantir/docs/widgetry/announcements/2026-03.md",
                   "# Announcements\n\n## Overview moves\n\nDate published: 2026-03-02\n\n[o](/widgetry/ledger/overview/)\n")
        flat = [n for ns in self.notes(DOC, "stamp", "--max", "20") for n in ns if n.startswith("announced")]
        self.assertEqual(flat, ["announced: palantir/docs/widgetry/announcements/2026-03.md:3-7 (2026-03-02) Overview moves",
                                "announced: as above for this page (1 entry, 2026-03-02)"])
        self.assertFalse([n for ns in self.notes(BLOG, "outlive") for n in ns if n.startswith("announced")])
        (twin,) = self.notes("palantir/docs/widgetry/release-notes/twin.md", "no link here")
        self.assertEqual(twin, ["published: 2026-03-09 (entry palantir/docs/widgetry/release-notes/twin.md:9-13:"
                                " Rules in the future)"])

    def test_an_alias_name_on_the_hit_gives_the_other_name(self):
        for name in ("p1", "p2"):
            self.write(f"palantir/docs/widgetry/ledger/{name}.md", "# Pallets\n\nThe walrus reads the Crate  Key.\n")
        notes = [h["notes"] for h in self.blocks("walrus")]
        self.assertEqual(notes, [[f"also known as: yard key (formerly crate key; {ANN}:6-10)"],
                                 ["also known as: yard key (formerly crate key)"]])
        # a one-word name is not looked for, and a name inside a longer name found there is left out
        self.write("palantir/index/aliases.jsonl", "".join(json.dumps(r) + "\n" for r in [
            {"old": "crate", "new": "box", "path": ANN, "lines": [6, 10], "basis": []},
            {"old": "crate key", "new": "yard key", "path": ANN, "lines": [6, 10], "basis": []},
            {"old": "carries a crate", "new": "carries a box", "path": ANN, "lines": [6, 10], "basis": []},
            {"old": "a crate key", "new": "a yard key", "path": ANN, "lines": [6, 10], "basis": []}]))
        (notes,) = self.notes(DOC, "reused")
        self.assertEqual(notes[1], f"also known as: a yard key (formerly a crate key; {ANN}:6-10)"
                                   f" · carries a box (formerly carries a crate; {ANN}:6-10)")

    def test_the_registry_names_matching_conflicts_and_aliases_once_at_the_top(self):
        got = self.blocks("crate key")
        self.assertEqual(len(self.registry), 2, self.registry)
        self.assertTrue(self.registry[0].startswith("conflict language-data.crate-key-name: What the key of a crate"
                                                    " is called. Current: yard key"), self.registry)
        self.assertEqual(self.registry[1], f"alias: yard key (formerly crate key; {ANN}:6-10)")
        notes = [n for h in got for n in h["notes"]]
        self.assertIn("conflict language-data.crate-key-name (in full above): this passage says \"crate key\";"
                      " current: yard key (since 2026-01-20)", notes)
        self.assertIn("also known as: yard key (formerly crate key)", notes)
        self.assertFalse(any("Passages:" in n or n.endswith(ANN + ":6-10)") for n in notes), notes)
        self.blocks("stamp")
        self.assertEqual(self.registry, [])

    def test_notes_are_at_most_four_a_hit(self):
        rows = [json.loads(line) for line in (self.root / "palantir/index/conflicts.jsonl").read_text(
            encoding="utf-8").splitlines()]
        for k in range(4):
            rows.append(dict(rows[0], id=f"language-data.extra-{k}", fact=f"Extra fact {k}."))
        self.write("palantir/index/conflicts.jsonl", "".join(json.dumps(r) + "\n" for r in rows))
        (notes,) = self.notes(DOC, "chosen once")
        self.assertEqual([n.split(":", 1)[0] for n in notes],
                         ["conflict language-data.crate-key-name", "conflict language-data.extra-0", "also known as"])
        self.assertTrue(notes[1].endswith("(+3 more conflicts on this page: palantir/START.md, Known conflicts)"))
        self.write("palantir/docs/widgetry/announcements/2025-12.md",
                   "# Announcements\n\n## One\n\nDate published: 2025-12-01\n\n[o](../ledger/overview.md)\n\n"
                   "## Two\n\nDate published: 2025-12-02\n\n[o](../ledger/overview.md)\n")
        (notes,) = self.notes(DOC, "chosen once")
        self.assertEqual([n.split(":", 1)[0] for n in notes],
                         ["conflict language-data.crate-key-name", "announced", "announced", "also known as"])
        self.assertTrue(notes[0].endswith("(+4 more conflicts on this page: palantir/START.md, Known conflicts)"))

    def test_output_is_bounded_ranked_and_deterministic_and_writes_nothing(self):
        rows = "".join(f"## Part {k}\n\nThe heron {k} " + "x" * 300 + "\n\n" for k in range(400))
        for n in range(5):
            self.write(f"palantir/docs/widgetry/herons/h{n}.md", "# Birds\n\n" + rows)
        before = {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        code, out, _ = self.run_find("heron", "--max", "1000")
        self.assertEqual(code, 0)
        self.assertEqual({p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}, before)
        self.assertLessEqual(len(out.encode("utf-8")), 20480)
        tail = out.splitlines()[-3:]
        self.assertRegex(tail[0], r"\A\.\.\. [0-9]+ more hits not shown")
        self.assertEqual(tail[1:], ["answer checklist: the answer form of palantir/START.md, from what this output"
                                    " showed:", "  - " + QUALIFIERS])
        self.assertEqual(out.splitlines()[0][:40], "find: 2000 hits for heron in 5 of 14 fil")
        self.assertEqual(self.run_find("heron", "--max", "1000")[1], out)
        got = self.hits("heron", "--max", "4")
        self.assertEqual(len(got), 4)
        self.assertEqual([h[0][-5:] for h in got], ["h0.md", "h0.md", "h0.md", "h1.md"])

    def test_no_hits_and_usage(self):
        self.assertEqual(self.no_hits("nothing-like-this", "zyzzyva"),
                         f"no hits for nothing-like-this zyzzyva; searched {SEARCHED} files\n")
        for args in ([], ["--max", "0"], ["--max"], ["crate", "--max", "x"], ["--bogus", "crate"]):
            with self.subTest(args):
                code, out, err = self.run_find(*args)
                self.assertEqual((code, out), (2, ""))
                self.assertIn("usage: python3 -I -B tools/find.py", err)


class Checklist(Base):
    """The "answer checklist:" footer (R54): built only from what the output showed."""

    def test_the_checklist_ends_every_output_with_hits_and_always_holds_the_qualifiers(self):
        code, out, _ = self.run_find("chosen", "once")
        lines = out.splitlines()
        k = lines.index("answer checklist: the answer form of palantir/START.md, from what this output showed:")
        self.assertEqual(lines[-1], "  - " + QUALIFIERS)
        self.assertTrue(all(x.startswith("  - ") for x in lines[k + 1:]), out)
        self.blocks("stamp", "rules")
        self.assertEqual(self.checklist[-1], QUALIFIERS)
        self.assertNotIn("answer checklist", self.no_hits("nothing-like-this"))
        self.assertEqual(self.run_find("chosen", "once")[1], out)

    def test_a_conflict_shown_gives_a_line_naming_both_values_and_the_current_one(self):
        self.blocks("crate key")
        self.assertEqual(self.checklist[0], "conflict language-data.crate-key-name: name both values, which is current"
                                            " (yard key (since 2026-01-20)), and cite both passages; call the other one"
                                            " out of date (passage dates: 2026-01-20, undated)")
        self.blocks("outlive")
        self.assertFalse([x for x in self.checklist if x.startswith("conflict ")], self.checklist)

    def test_the_checklist_is_at_most_twelve_lines_and_counts_the_conflicts_left_out(self):
        rows = [json.loads(line) for line in (self.root / "palantir/index/conflicts.jsonl").read_text(
            encoding="utf-8").splitlines()]
        for k in range(14):
            page = f"palantir/docs/widgetry/ledger/w{k:02d}.md"
            self.write(page, "# Walruses\n\nThe walrus counts crates.\n")
            rows.append(dict(rows[0], id=f"language-data.walrus-{k:02d}", fact=f"Pinniped fact {k}.",
                             values=[dict(rows[0]["values"][0], path=page, lines=[3, 3]), rows[0]["values"][1]]))
        self.write("palantir/index/conflicts.jsonl", "".join(json.dumps(r) + "\n" for r in rows))
        self.blocks("walrus", "--max", "20")
        self.assertEqual(len(self.checklist), 11, self.checklist)
        self.assertEqual([x.split(":", 1)[0] for x in self.checklist[:3]],
                         ["conflict language-data.walrus-00", "conflict language-data.walrus-01",
                          "conflict language-data.walrus-02"])
        self.assertTrue(self.checklist[9].endswith("(+4 more conflicts above: the same for each)"), self.checklist)
        self.assertEqual(self.checklist[10], QUALIFIERS)
        # only what the output showed: with --max 2, two conflicts and no more
        self.blocks("walrus", "--max", "2")
        self.assertEqual([x for x in self.checklist if x.startswith("conflict ")][2:], [])

    def test_announced_and_published_dates_give_the_ga_line(self):
        self.write("palantir/docs/widgetry/announcements/2025-11.md",
                   "# Announcements\n\n## Rules arrive [Beta]\n\nDate published: 2025-11-03\n\n"
                   "See [rules](/widgetry/ledger/rules/).\n")
        self.write("palantir/docs/widgetry/announcements/2026-02.md",
                   "# Announcements\n\n## Rules are generally available [GA]\n\nDate published: 2026-02-02\n\n"
                   "Read [the rules](../ledger/rules.md).\n")
        self.blocks("ledger", "rules")
        (line,) = [x for x in self.checklist if x.startswith("give the date")]
        self.assertEqual(line, "give the date it became GA/available: palantir/docs/widgetry/announcements/2026-02.md:3-7"
                               f" (2026-02-02), newest announced for {RULES}; oldest"
                               " palantir/docs/widgetry/announcements/2025-11.md:3-7 (2025-11-03); if an older"
                               " announcement or page says beta/preview/unsupported, name it as out of date")
        self.blocks("generally available", "yard")
        (line,) = [x for x in self.checklist if x.startswith("give the date")]
        self.assertEqual(line, f"give the date it became GA/available: {ANN}:14-24 (2026-01-05, published); if an"
                               " older announcement or page says beta/preview/unsupported, name it as out of date")
        self.blocks("clerk")
        self.assertFalse([x for x in self.checklist if x.startswith("give the date")], self.checklist)

    def test_classes_line_when_hits_span_docs_and_other_classes_or_hold_no_docs(self):
        self.blocks("clerk")
        self.assertIn("classes here: documentation, talk transcript: say which class each claim comes from; for a"
                      " talk/writing/community-only claim also state what the docs say on it", self.checklist)
        self.blocks("outlive")
        self.assertIn("classes here: writing, talk transcript only, no documentation hit: say which class each claim comes from;"
                      " search again with other or fewer words for what the docs say on it, and state it (or that"
                      " the docs are silent)", self.checklist)
        self.blocks("reused")
        self.assertFalse([x for x in self.checklist if x.startswith("classes here")], self.checklist)

    def test_an_alias_shown_gives_both_names(self):
        self.write("palantir/docs/widgetry/ledger/p1.md", "# Pallets\n\nThe walrus reads the Crate  Key.\n")
        self.blocks("walrus")
        self.assertEqual(self.checklist, ["give both names: yard key (formerly crate key)", QUALIFIERS])
        self.blocks("clerk")
        self.assertFalse([x for x in self.checklist if x.startswith("give both names")], self.checklist)
        self.blocks("crate key")
        self.assertIn("give both names: yard key (formerly crate key)", self.checklist)


class OfflineAllRoots(Base):
    """The default call (no --hybrid): every root, BM25 over sections, OR; the harness scores it."""

    YT = "youtube/demo/2026-02-05-abc123.md"

    def setUp(self):
        super().setUp()
        shutil.copytree(ROOT / "ci" / "fixtures" / "anthropic" / "valid", self.root, dirs_exist_ok=True)
        self.write("docs/other/kiwi.md", "# Kiwi notes\n\nThe kiwi pecks at the gate.\n")
        self.write(self.YT, "---\ntitle: Kiwi Demo\nchannel: DemoChan\nupload_date: \"2026-02-05\"\n---\n"
                            "# Kiwi Demo\n\n[00:00] A kiwi talk about the gate.\n")
        self.write("youtube/README.md", "# Kiwi readme\n\nkiwi\n")

    def load(self, name):
        spec = importlib.util.spec_from_file_location(f"offline_{name}", ROOT / "tools" / f"{name}.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod

    def files_searched(self, *args):
        code, out, err = self.run_find(*args)
        self.assertIn(code, (0, 1), err)
        m = re.search(r"(?:of|searched) ([0-9]+) files", out.splitlines()[0])
        return int(m.group(1))

    def test_offline_all_roots_is_the_default_and_root_narrows_it(self):
        # palantir 8 files, anthropic 4, docs 2 (other/a.md, other/kiwi.md), youtube 1 (no README.md)
        counts = {r: self.files_searched("--root", r, "kiwi") for r in ("palantir", "anthropic", "docs", "youtube")}
        self.assertEqual(counts, {"palantir": SEARCHED - 1, "anthropic": 4, "docs": 2, "youtube": 1})
        self.assertEqual(self.files_searched("kiwi"), sum(counts.values()))
        self.assertEqual(self.files_searched("--root", "all", "kiwi"), sum(counts.values()))
        self.assertEqual({h["path"] for h in self.blocks("kiwi")}, {"docs/other/kiwi.md", self.YT})
        got = {h["path"].split("/", 1)[0] for h in self.blocks("crate", "kiwi", "--max", "50")}
        self.assertEqual(got, {"palantir", "anthropic", "docs", "youtube"})
        self.assertEqual({h["path"] for h in self.blocks("--root", "youtube", "kiwi")}, {self.YT})
        (yt,) = self.blocks("--root", "youtube", "kiwi")
        self.assertEqual((yt["a"], yt["b"], yt["cls"], yt["date"], yt["head"]),
                         (6, 8, "transcript", "DemoChan, 2026-02-05", "Kiwi Demo"))
        for args in (["--root", "nowhere", "kiwi"], ["--root"], ["kiwi", "--root="]):
            code, out, err = self.run_find(*args)
            self.assertEqual((code, out), (2, ""), args)
            self.assertIn("usage: python3 -I -B tools/find.py", err)

    def test_offline_all_roots_ranks_sections_by_bm25_with_or(self):
        find = self.load("find")
        # the formula: k1 1.2, b 0.75, idf log(1 + (N - df + 0.5) / (df + 0.5)), boosts times idf
        hits = [{"tf": {0: 2}, "dl": 10, "in_title": [], "in_head": [0]},
                {"tf": {0: 1, 1: 1}, "dl": 30, "in_title": [1], "in_head": []}]
        find.bm25(hits, 4, 80, 2)
        idf0, idf1 = math.log(1 + (4 - 2 + 0.5) / 2.5), math.log(1 + (4 - 1 + 0.5) / 1.5)
        part = lambda f, dl: f * 2.2 / (f + 1.2 * (0.25 + 0.75 * dl / 20))
        self.assertAlmostEqual(hits[0]["score"], idf0 * part(2, 10) + idf0 * find.HEAD_BOOST, places=6)
        self.assertAlmostEqual(hits[1]["score"], idf0 * part(1, 30) + idf1 * part(1, 30) + idf1 * find.TITLE_BOOST,
                               places=6)
        # a unit is the section of the hit line; a section with any word is a hit (OR)
        self.write("palantir/docs/widgetry/ledger/ibex.md",
                   "# Ibex\n\nOne ibex here.\n\n## Goats\n\nA goat and an ibex, an ibex.\n\n## Only goats\n\nA goat.\n")
        got = [(h["path"].rsplit("/", 1)[1], h["a"], h["b"], h["n"]) for h in self.blocks("ibex", "goat")]
        # both words first; then "Only goats", whose heading path "Ibex › Only goats" holds both words
        self.assertEqual(got, [("ibex.md", 5, 7, 7), ("ibex.md", 9, 11, 11), ("ibex.md", 1, 3, 3)])
        # the stop list drops a word; a phrase keeps its words, stop words included, as one term
        self.assertEqual(self.hits("the", "ibex", "of"), self.hits("ibex"))
        self.assertEqual([(h[0].rsplit("/", 1)[1], h[1]) for h in self.hits("an ibex")], [("ibex.md", 5)])
        # a section longer than 40 lines is cut into pieces of at most 40 lines
        self.write("docs/other/long.md", "# Long\n\n" + "".join(f"line {k} of the yak\n" for k in range(100)))
        got = [(h["a"], h["b"]) for h in self.blocks("--root", "docs", "yak", "--max", "10")]
        self.assertEqual(sorted(got), [(1, 35), (36, 70), (71, 102)])
        # aliases still expand a term
        self.assertIn("palantir/docs/widgetry/announcements/2026-01.md",
                      {h[0] for h in self.hits("--root", "palantir", "crate key")})

    def test_offline_all_roots_phrase_boundary_counts_for_no_unit(self):
        # a quoted phrase whose match crosses the end of a unit of ranking counts for neither unit (R38)
        body = [f"filler {k} of the yak" for k in range(100)]
        body[32], body[33] = "alpha", "beta"
        self.write("docs/other/span.md", "# Span\n\n" + "".join(x + "\n" for x in body))
        span = lambda *w: [(h["a"], h["b"]) for h in self.blocks("--root", "docs", *w)]
        self.assertEqual(span("alpha"), [(1, 35)])
        self.assertEqual(span("beta"), [(36, 70)])
        code, out, err = self.run_find("--root", "docs", "alpha beta")
        self.assertEqual(code, 1, out)
        self.assertNotIn("docs/other/span.md", out)

    def test_offline_all_roots_opens_no_socket_and_starts_no_process(self):
        find = self.load("find")
        boom = mock.Mock(side_effect=AssertionError("network or process"))
        out = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
        with mock.patch("socket.socket", boom), mock.patch("socket.create_connection", boom), \
                mock.patch("subprocess.Popen", boom), mock.patch("subprocess.run", boom), \
                contextlib.redirect_stdout(out):
            code = find.main(["kiwi", "gate"], root=self.root, releases=self.root / "releases")
        out.flush()
        self.assertEqual(code, 0)
        self.assertIn(self.YT + ":", out.buffer.getvalue().decode("utf-8"))
        boom.assert_not_called()

    def test_offline_all_roots_is_the_call_the_harness_scores(self):
        ev = self.load("eval_retrieval")
        find = ev.load_find()
        calls, real = [], find.main

        def spy(argv, **kw):
            calls.append(list(argv))
            return real(argv, **kw)
        find.main = spy
        gold = self.root / "gold.jsonl"
        gold.write_text(json.dumps({"id": "yt", "question": "what pecks at the gate", "class": "transcript",
                                    "deciding": [{"path": self.YT, "lines": [8, 8]}], "from": "a test"}) + "\n")
        err = io.StringIO()
        with mock.patch.object(ev, "load_find", lambda: find), contextlib.redirect_stdout(io.StringIO()) as out, \
                contextlib.redirect_stderr(err):
            self.assertEqual(ev.main(["--gold", str(gold), "--releases", str(self.root / "releases")],
                                     root=self.root), 0, err.getvalue())
        self.assertEqual(calls, [["pecks", "gate", "--max", "10"]])
        r = json.loads(out.getvalue())
        self.assertEqual((r["searched"], r["unsearched"], r["by_class"]["transcript"]["hit_at"]["3"]), (1, [], 1.0))


if __name__ == "__main__":
    unittest.main()
