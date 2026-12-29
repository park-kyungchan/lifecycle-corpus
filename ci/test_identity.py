"""The identity members of a copy's manifest record (specs/palantir.md R59 to R61, specs/anthropic.md R21).

Each test runs ci/check_palantir.py or ci/check_anthropic.py (and tools/find.py) on a scratch copy of the
invented fixture tree of its root, sealed by the helpers of ci/test_check_palantir.py and
ci/test_check_anthropic.py, so that only the case made remains.
"""
import importlib.util
import json
import pathlib
import shutil
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load(name):
    spec = importlib.util.spec_from_file_location(f"identity_{name}", ROOT / "ci" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


TP = load("test_check_palantir")
TA = load("test_check_anthropic")
cp = TP.cp

DOC, RULES, BLOG, RAW = TP.DOC, TP.RULES, TP.BLOG, TP.RAW
TALK1, TALK2, ANNOUNCE = TP.TALK1, TP.TALK2, TP.ANNOUNCE
AGAIN = "palantir/docs/widgetry/ledger/again.md"
TWIN = "palantir/docs/widgetry/ledger/twin.md"
ROW_KEYS = ["item", "area", "class", "path", "source", "title", "sha256", "aliases", "publisher_state",
            "duplicate_of", "time"]
CODES = ("item_duplicate", "publisher_state_unknown", "duplicate_of_invalid")


class Finding:
    """tools/find.py run in the scratch tree, reading no release of this host."""

    def find(self, *args):
        (self.root / "tools").mkdir(exist_ok=True)
        shutil.copy2(ROOT / "tools" / "find.py", self.root / "tools" / "find.py")
        r = subprocess.run([sys.executable, "-I", "-B", "tools/find.py", "--rows", "--releases",
                            str(self.root / "no-releases"), *args], cwd=self.root, capture_output=True)
        return r.returncode, r.stdout.decode("utf-8")

    def rendered_texts(self, prefix, top):
        """Every rendered navigation file of the root: its top files and those under maps/."""
        out = {rel: self.read(rel) for rel in top if self.path(rel).is_file()}
        for p in sorted(self.path(prefix + "maps").rglob("*")):
            if p.is_file():
                out[p.relative_to(self.root).as_posix()] = p.read_text(encoding="utf-8")
        return out

    def items(self, rel):
        return {r["path"]: r for r in (json.loads(line) for line in self.read(rel).splitlines())}


class Palantir(TP.Base, Finding):
    def add_copy(self, rel, body, **fields):
        self.write(rel, body)
        self.add_record(rel, "documentation", source="https://docs.example.org/widgetry/ledger/"
                        + rel.rsplit("/", 1)[-1][:-3] + "/", copied="2026-02-01", **fields)

    # R59

    def test_members_are_rendered_into_items(self):
        before = self.read(cp.ITEMS).splitlines()
        self.set_record(DOC, item="work:ledger-overview", aliases=["https://old.example.org/ledger/overview"],
                        publisher_state="listed")
        self.set_record(RULES, duplicate_of=DOC)
        self.set_record(TALK1, publisher_state="unlisted")
        got, lines = self.codes("--render")
        self.assertEqual(got, set(), lines)
        self.assertEqual(self.codes()[0], set())
        rows = self.items(cp.ITEMS)
        self.assertEqual(list(rows[DOC]), ROW_KEYS)
        self.assertEqual((rows[DOC]["item"], rows[DOC]["aliases"], rows[DOC]["publisher_state"]),
                         ("work:ledger-overview", ["https://old.example.org/ledger/overview"], "listed"))
        self.assertEqual((rows[RULES]["item"], rows[RULES]["duplicate_of"], rows[RULES]["publisher_state"]),
                         ("https://docs.example.org/widgetry/ledger/rules/", "work:ledger-overview", None))
        self.assertEqual(rows[TALK1]["publisher_state"], "unlisted")
        # a record without members renders byte for byte as before
        after = self.read(cp.ITEMS).splitlines()
        untouched = [line for line in before if json.loads(line)["path"] not in (DOC, RULES, TALK1)]
        self.assertTrue(untouched)
        self.assertTrue(set(untouched) <= set(after))
        # the items file is sorted by item in byte order
        keys = [json.loads(line)["item"].encode("utf-8") for line in after]
        self.assertEqual(keys, sorted(keys))

    def test_a_same_as_chain_ends_at_the_given_item(self):
        self.add_copy(TWIN, self.read(DOC), same_as=DOC)
        self.set_record(DOC, item="work:ledger-overview")
        self.seal()
        self.assertEqual(self.codes()[0], set())
        self.assertEqual(self.items(cp.ITEMS)[TWIN]["duplicate_of"], "work:ledger-overview")

    def test_record_invalid(self):
        cases = [(DOC, {"item": ""}), (DOC, {"item": 5}), (DOC, {"item": None}), (DOC, {"aliases": "x"}),
                 (DOC, {"aliases": [""]}), (DOC, {"aliases": ["https://a", "https://a"]}),
                 (DOC, {"aliases": ["https://docs.example.org/widgetry/ledger/overview/"]}),
                 (DOC, {"item": "w:1", "aliases": ["w:1"]}),
                 (DOC, {"publisher_state": None}), (DOC, {"publisher_state": 1}),
                 (DOC, {"duplicate_of": ""}), (DOC, {"duplicate_of": None}), (DOC, {"duplicate_of": [RULES]}),
                 (RAW, {"item": "raw:notes"}), (RAW, {"publisher_state": "removed"}),
                 (RAW, {"duplicate_of": DOC}), (cp.INDEX, {"aliases": []}),
                 ("palantir/README.md", {"publisher_state": "listed"})]
        for path, fields in cases:
            with self.subTest((path, fields)):
                self.fresh()
                self.set_record(path, **fields)
                lines = self.refused("record_invalid")
                n = [r["path"] for r in self.manifest()].index(path) + 1
                self.assertEqual(lines, [f"record_invalid@{cp.MANIFEST}:{n}"])

    def test_class_differs_alone(self):
        for path, fields in ((RAW, {"class": "writing", "item": 5, "publisher_state": "gone",
                                    "duplicate_of": "nowhere"}),
                             (BLOG, {"class": "documentation", "aliases": [self.record(DOC)["source"]]}),
                             (DOC, {"class": "index", "publisher_state": "listed"})):
            with self.subTest(path):
                self.fresh()
                self.set_record(path, **fields)
                self.refused("class_differs")

    # R60

    def test_item_duplicate(self):
        doc = self.record(DOC)["source"]
        cases = {
            "an item equal to another's computed item": [(BLOG, {"item": doc})],
            "an alias equal to another's computed item": [(BLOG, {"aliases": [doc]})],
            "an alias equal to another's alias": [(DOC, {"aliases": ["https://x"]}), (BLOG, {"aliases": ["https://x"]})],
            "an alias equal to another's given item": [(DOC, {"item": "w:1"}), (BLOG, {"aliases": ["w:1"]})],
            "an item equal to another's alias": [(DOC, {"aliases": ["w:2"]}), (BLOG, {"item": "w:2"})],
            "two talks of one item": [(TALK1, {"item": "path:" + TALK2})],
        }
        for name, changes in cases.items():
            with self.subTest(name):
                self.fresh()
                for path, fields in changes:
                    self.set_record(path, **fields)
                lines = self.refused("item_duplicate")
                self.assertEqual(len(lines), 1, lines)

    def test_publisher_state_unknown(self):
        for value in ("gone", "Removed", "", "deleted"):
            with self.subTest(value):
                self.fresh()
                self.set_record(BLOG, publisher_state=value)
                lines = self.refused("publisher_state_unknown")
                n = [r["path"] for r in self.manifest()].index(BLOG) + 1
                self.assertEqual(lines, [f"publisher_state_unknown@{cp.MANIFEST}:{n}"])
        for value in ("listed", "unlisted", "removed"):
            with self.subTest(value):
                self.fresh()
                self.set_record(BLOG, publisher_state=value)
                self.seal()
                self.assertEqual(self.codes()[0], set())

    def test_duplicate_of_invalid(self):
        body = "# Again\n\nAnother invented page of the ledger.\n"
        cases = {
            "beside same_as": lambda: self.add_copy(AGAIN, body, duplicate_of=DOC, same_as=DOC),
            "no record": lambda: self.add_copy(AGAIN, body, duplicate_of="palantir/docs/widgetry/ledger/none.md"),
            "a raw record": lambda: self.add_copy(AGAIN, body, duplicate_of=RAW),
            "an index record": lambda: self.add_copy(AGAIN, body, duplicate_of=cp.INDEX),
            "itself": lambda: self.add_copy(AGAIN, body, duplicate_of=AGAIN),
            "a target with same_as": lambda: (self.add_copy(TWIN, self.read(DOC), same_as=DOC),
                                              self.add_copy(AGAIN, body, duplicate_of=TWIN)),
            "a target with duplicate_of": lambda: (self.add_copy(TWIN, "# Twin\n\nA third page.\n", duplicate_of=DOC),
                                                   self.add_copy(AGAIN, body, duplicate_of=TWIN)),
            "a target of another class than its path's": lambda: (
                self.set_record(BLOG, **{"class": "documentation"}),
                self.add_copy(AGAIN, body, duplicate_of=BLOG)),
        }
        for name, make in cases.items():
            with self.subTest(name):
                self.fresh()
                make()
                self.seal()
                got, lines = self.codes()
                want = {"duplicate_of_invalid", "class_differs"} if "another class" in name else {"duplicate_of_invalid"}
                self.assertEqual(got, want, lines)
                n = [r["path"] for r in self.manifest()].index(AGAIN) + 1
                self.assertIn(f"duplicate_of_invalid@{cp.MANIFEST}:{n}", lines)
                self.assertEqual(sum(line.startswith("duplicate_of_invalid") for line in lines), 1)
        with self.subTest("a writing or a talk names a copy of another class"):
            self.fresh()
            self.set_record(BLOG, duplicate_of=DOC)
            self.set_record(TALK2, duplicate_of=TALK1)
            self.seal()
            self.assertEqual(self.codes()[0], set())
            rows = self.items(cp.ITEMS)
            self.assertEqual(rows[BLOG]["duplicate_of"], self.record(DOC)["source"])
            self.assertEqual(rows[TALK2]["duplicate_of"], "path:" + self.record(TALK1)["former"][0])

    # R61

    def test_removed_copy_leaves_search_and_navigation(self):
        top = [cp.START, cp.INDEX, cp.TRENDS, cp.SOURCES, cp.TALKS_INDEX]
        for path, words in ((BLOG, ["outlive", "crate"]), (DOC, ["key"]), (ANNOUNCE, ["ledger"]),
                            (TALK1, ["key"])):
            with self.subTest(path):
                self.fresh()
                code, out = self.find(*words)
                self.assertEqual(code, 0, out)
                self.assertIn(path + ":", out)
                self.assertTrue(any(path in t for t in self.rendered_texts(cp.P, top).values()))
                self.set_record(path, publisher_state="removed")
                self.seal()
                got, lines = self.codes()
                self.assertEqual(got, set(), lines)  # not orphan, nothing else refused
                for rel, text in self.rendered_texts(cp.P, top).items():
                    self.assertNotIn(path, text, rel)
                code, out = self.find(*words)
                self.assertNotIn(path, out)  # no hit, and no conflict or alias note names its passage
                self.assertTrue(self.path(path).is_file())
                self.assertIn(path, [r["path"] for r in self.manifest()])
                self.assertEqual(self.items(cp.ITEMS)[path]["publisher_state"], "removed")


    def test_no_note_of_find_names_a_removed_copy(self):
        """R61: a conflict value and an alias record on a removed copy leave the notes and the registry
        block of tools/find.py; a conflict left with no value leaves them whole."""
        for words in (["yard key"], ["crate key"], ["ledger"], ["key"]):
            with self.subTest(words):
                self.fresh()
                code, out = self.find(*words)
                self.assertIn(DOC + ":4-4", out)  # the conflict names the overview's passage
                self.set_record(DOC, publisher_state="removed")
                self.seal()
                self.assertEqual(self.codes()[0], set())
                code, out = self.find(*words)
                self.assertNotIn(DOC, out)
        with self.subTest("every passage of a conflict and an alias removed"):
            self.fresh()
            self.set_record(DOC, publisher_state="removed")
            self.set_record(ANNOUNCE, publisher_state="removed")
            self.seal()
            self.assertEqual(self.codes()[0], set())
            code, out = self.find("yard key")
            self.assertNotIn(DOC, out)
            self.assertNotIn(ANNOUNCE, out)
            self.assertNotIn("conflict language-data.crate-key-name", out)


class Anthropic(TA.Base, Finding):
    def fresh(self):
        for p in self.root.iterdir():
            shutil.rmtree(p) if p.is_dir() else p.unlink()
        shutil.copytree(TA.FIXTURE, self.root, dirs_exist_ok=True)
        (self.root / "ci").mkdir()
        for name in ("check_palantir.py", "check_anthropic.py"):
            shutil.copy2(ROOT / "ci" / name, self.root / "ci" / name)

    def test_anthropic_members_and_refusals(self):
        self.set_record(TA.NEWS, item="work:widget-launch", aliases=["https://old.example.org/widget"],
                        publisher_state="unlisted")
        self.set_record(TA.ENG, duplicate_of=TA.NEWS)
        self.refused()
        rows = self.items("anthropic/index/items.jsonl")
        self.assertEqual(list(rows[TA.NEWS]), ROW_KEYS)
        self.assertEqual((rows[TA.NEWS]["item"], rows[TA.NEWS]["area"], rows[TA.NEWS]["aliases"],
                          rows[TA.NEWS]["publisher_state"]),
                         ("work:widget-launch", "anthropic", ["https://old.example.org/widget"], "unlisted"))
        self.assertEqual(rows[TA.ENG]["duplicate_of"], "work:widget-launch")
        source = next(r["source"] for r in self.rows(TA.MANIFEST) if r["path"] == TA.ACME)
        for code, path, fields in (("record_invalid", TA.RAW, {"item": "raw:notes"}),
                                   ("record_invalid", TA.START, {"publisher_state": "listed"}),
                                   ("record_invalid", TA.INTRO, {"aliases": [5]}),
                                   ("publisher_state_unknown", TA.INTRO, {"publisher_state": "gone"}),
                                   ("item_duplicate", TA.INTRO, {"aliases": [source]}),
                                   ("duplicate_of_invalid", TA.INTRO, {"duplicate_of": TA.RAW}),
                                   ("duplicate_of_invalid", TA.INTRO, {"duplicate_of": TA.START}),
                                   ("class_differs", TA.RAW, {"class": "writing", "item": 5})):
            with self.subTest((code, path, fields)):
                self.fresh()
                self.set_record(path, **fields)
                self.refused(code)

    def test_anthropic_removed_copy_leaves_search_and_navigation(self):
        code, out = self.find("--root", "anthropic", "ledger")
        self.assertEqual(code, 0, out)
        self.assertIn(TA.ACME + ":", out)
        self.set_record(TA.ACME, publisher_state="removed")
        self.refused()
        for rel, text in self.rendered_texts("anthropic/", [TA.START]).items():
            self.assertNotIn(TA.ACME, text, rel)
        code, out = self.find("--root", "anthropic", "ledger")
        self.assertEqual(code, 1, out)
        self.assertTrue(self.path(TA.ACME).is_file())
        self.assertEqual(self.items("anthropic/index/items.jsonl")[TA.ACME]["publisher_state"], "removed")


class Codes(unittest.TestCase):
    def test_both_programs_and_specifications_name_the_codes(self):
        for code in CODES:
            self.assertIn(code, (ROOT / "ci/check_palantir.py").read_text(encoding="utf-8"))
            self.assertIn(code, (ROOT / "specs/palantir.md").read_text(encoding="utf-8"))
        self.assertIn("R21", (ROOT / "specs/anthropic.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
