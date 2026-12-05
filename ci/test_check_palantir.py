"""ci/check_palantir.py on scratch copies of ci/fixtures/palantir/valid: one test for each refusal.

Each test copies the invented fixture tree and the program into a scratch tree, makes one fault,
seals the tree (the manifest's checksums and the two renderings made anew, so that only the
fault remains) and runs the program there.
"""
import hashlib
import importlib.util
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
_spec = importlib.util.spec_from_file_location("check_palantir", ROOT / "ci" / "check_palantir.py")
cp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cp)

DOC = "palantir/docs/widgetry/ledger/overview.md"
RULES = "palantir/docs/widgetry/ledger/rules.md"
BLOG = "palantir/writing/blog/crate-keys.md"
TALK1 = "palantir/talks/fair1/fair1-01.md"
TALK2 = "palantir/talks/fair2/fair2-01.md"
RAW = "palantir/raw/notes.txt"
DOC_FORMER = "docs/widgetry/01-ledger-overview.md"
REFUSAL = re.compile(r"[a-z_]+@[^\s:]+(:[0-9]+)?\Z")
SUMMARY = re.compile(r"palantir: ([0-9]+) files, ([0-9]+) routes, ([0-9]+) errors\Z")


def talk_text(event, body, **keys):
    """A session file with every key of R5 and R45; keys replace or (None) leave out a key."""
    fm = {"event": event, "title": "T", "session_type": "panel", "duration": "1:00",
          "video_id": f"{event}-vid", "url": f"https://video.example.org/watch?v={event}-vid",
          "transcript_source": "asr", "writer_model": "invented-writer-1", "synthesized": "[Summary]"}
    fm.update(keys)
    head = "".join(f"{k}: {v}\n" for k, v in fm.items() if v is not None)
    return f"---\n{head}---\n# T\n\n## Summary\n\n- S.\n\n## Transcript\n\n{body}\n"


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = pathlib.Path(tmp.name)
        self.fresh()

    def fresh(self):
        for p in self.root.iterdir():
            shutil.rmtree(p) if p.is_dir() else p.unlink()
        shutil.copytree(FIXTURE, self.root, dirs_exist_ok=True)
        (self.root / "ci").mkdir()
        shutil.copy2(ROOT / "ci" / "check_palantir.py", self.root / "ci" / "check_palantir.py")

    # -- the tree

    def path(self, rel):
        return self.root / rel

    def write(self, rel, text):
        self.path(rel).parent.mkdir(parents=True, exist_ok=True)
        self.path(rel).write_text(text, encoding="utf-8")

    def rows(self, rel):
        return [json.loads(line) for line in self.path(rel).read_text(encoding="utf-8").splitlines()]

    def put(self, rel, rows, key=None):
        if key is not None:
            rows = sorted(rows, key=key)
        self.write(rel, "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))

    def manifest(self):
        return self.rows(cp.MANIFEST)

    def put_manifest(self, rows):
        self.put(cp.MANIFEST, rows, key=lambda r: r["path"])

    def record(self, path):
        return next(r for r in self.manifest() if r["path"] == path)

    def set_record(self, path, **fields):
        self.put_manifest([dict(r, **fields) if r["path"] == path else r for r in self.manifest()])

    def add_record(self, path, cls, **fields):
        rec = {"path": path, "sha256": "0" * 64, "class": cls, "source": None, "copied": None,
               "title": None, "former": []}
        rec.update(fields)
        self.put_manifest(self.manifest() + [rec])

    def routes(self):
        return self.rows(cp.ROUTES)

    def put_routes(self, rows):
        self.put(cp.ROUTES, rows, key=lambda r: (r["decision"], r["path"], r["lines"]))

    def add_route(self, **route):
        self.put_routes(self.routes() + [route])

    def decisions(self):
        return self.rows(cp.DECISIONS)

    def seal(self):
        """The renderings and the manifest's checksums made anew from the tree as it is."""
        s = cp.check(self.root, rendering=True)
        for rel, text in cp.render(s).items():
            self.path(rel).write_bytes(text.encode("utf-8"))
        out = []
        for line in self.path(cp.MANIFEST).read_text(encoding="utf-8").splitlines():
            try:
                rec = json.loads(line)
            except ValueError:
                rec = None
            if (isinstance(rec, dict) and isinstance(rec.get("sha256"), str)
                    and isinstance(rec.get("path"), str) and self.path(rec["path"]).is_file()):
                rec["sha256"] = hashlib.sha256(self.path(rec["path"]).read_bytes()).hexdigest()
                line = json.dumps(rec, ensure_ascii=False)
            out.append(line + "\n")
        self.write(cp.MANIFEST, "".join(out))

    # -- the program

    def run_program(self, *args):
        r = subprocess.run([sys.executable, "-I", "-B", "ci/check_palantir.py", *args],
                           cwd=self.root, capture_output=True, text=True)
        return r.returncode, r.stdout, r.stderr

    def codes(self, *args):
        code, out, err = self.run_program(*args)
        lines = out.strip().splitlines()
        m = SUMMARY.match(lines[-1]) if lines else None
        self.assertIsNotNone(m, out + err)
        refusals = lines[:-1]
        for line in refusals:
            self.assertRegex(line, REFUSAL)
        self.assertEqual(int(m.group(3)), len(refusals), out)
        self.assertEqual(code, 1 if refusals else 0, out)
        return {line.split("@", 1)[0] for line in refusals}, refusals

    def refused(self, code, seal=True):
        if seal:
            self.seal()
        got, lines = self.codes()
        self.assertEqual(got, {code}, "\n".join(lines))
        return lines


class Passing(Base):
    def test_valid_fixture_passes(self):
        got, _ = self.codes()
        self.assertEqual(got, set())
        _, out, _ = self.run_program()
        self.assertEqual(out.strip().splitlines()[-1], "palantir: 19 files, 7 routes, 0 errors")

    def test_sealed_fixture_is_unchanged(self):
        before = {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        self.seal()
        after = {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        self.assertEqual(before, after)

    def test_no_root(self):
        self.path(cp.MANIFEST).unlink()
        self.write("docs/palantir/a.md", "a page outside the root\n")
        self.write("palantir/stray.md", "a file in no place\n")
        code, out, _ = self.run_program()
        self.assertEqual((code, out), (0, "palantir: no root\n"))
        code, out, _ = self.run_program("--render")
        self.assertEqual((code, out), (0, "palantir: no root\n"))
        self.assertEqual(self.run_program("--former", DOC_FORMER)[0], 1)

    def test_quote_compares_white_space_runs_as_one_space(self):
        self.add_route(decision="rule-before-write", role="also", path=DOC, lines=[3, 4],
                       quote="every crate  that leaves\tthe yard.\n  Each row carries a crate key,")
        self.seal()
        self.assertEqual(self.codes()[0], set())

    def test_bounds_inside(self):
        self.add_route(decision="rule-before-write", role="also", path=RULES, lines=[1, 81],
                       quote="A rule of the ledger is checked")
        self.add_route(decision="rule-before-write", role="also", path=BLOG, lines=[3, 4],
                       quote="A note from the yard: we learned that a crate key must outlive the"
                             " crate itself, because the buyers search the ledger by key long"
                             " after the crate is gone.")
        self.put(cp.DECISIONS, [dict(d, question="é" * 80) if d["id"] == "crate-color" else d
                                for d in self.decisions()])
        self.seal()
        self.assertEqual(self.codes()[0], set())

    def test_latest_said_is_the_greatest_event_then_date(self):
        index = self.path(cp.INDEX).read_text(encoding="utf-8")
        row = next(line for line in index.splitlines() if line.startswith("| `crate-key`"))
        self.assertTrue(row.endswith(f"| {TALK2}:22-22 |"), row)
        said = lambda e, d, n: {"event": e, "date": d, "path": "p", "lines": [n, n]}
        self.assertEqual(cp.latest([said("e1", "2025-01-01", 1), said("e1", None, 2)])["lines"], [1, 1])
        self.assertEqual(cp.latest([said("e1", None, 1), said("e1", "2025-01-02", 2),
                                    said("e1", "2025-01-01", 3)])["lines"], [2, 2])
        self.assertEqual(cp.latest([said("e7", None, 1), said("e6", "2025-01-01", 2)])["lines"], [1, 1])

    def test_trends_by_event_in_descending_byte_order(self):
        self.write("palantir/talks/fair10/fair10-01.md", talk_text("fair10", "Text."))
        self.add_record("palantir/talks/fair10/fair10-01.md", "talk")
        self.seal()
        self.assertEqual(self.codes()[0], set())
        heads = [line for line in self.path(cp.TRENDS).read_text(encoding="utf-8").splitlines()
                 if line.startswith("## ")]
        self.assertEqual(heads, ["## fair2", "## fair10", "## fair1"])
        heads = [line for line in self.path(cp.TALKS_INDEX).read_text(encoding="utf-8").splitlines()
                 if line.startswith("## ")]
        self.assertEqual(heads, ["## fair2 (1 session)", "## fair10 (1 session)", "## fair1 (1 session)"])

    def test_talks_index_is_rendered_from_front_matter(self):
        rows = [line for line in self.path(cp.TALKS_INDEX).read_text(encoding="utf-8").splitlines()
                if line.startswith("| palantir/talks/")]
        self.assertEqual(rows, [
            f"| {TALK2} | Stamps and rules | demo | 8:05 | https://video.example.org/watch?v=fair2-01-vid"
            " | asr | invented-writer-1 | TL;DR |",
            f"| {TALK1} | Keys \\| the first fair | keynote | 12:30 |"
            " https://video.example.org/watch?v=fair1-01-vid | youtube-captions | invented-writer-1"
            " | Summary |"])

    def test_route_beside_a_synthesized_section_passes(self):
        self.add_route(decision="rule-before-write", role="said", path=TALK2, lines=[18, 20],
                       quote="a rule is checked before the row is written,", event="fair2", date=None,
                       confirms="not_documented")
        self.seal()
        self.assertEqual(self.codes()[0], set())

    def test_same_as_names_the_primary_of_a_duplicate_body(self):
        twin = "palantir/docs/widgetry/ledger/overview-again.md"
        third = "palantir/writing/blog/ledger-overview.md"
        body = self.path(DOC).read_text(encoding="utf-8")
        self.write(twin, "---\ntitle: Ledger overview, again\n---\n" + body.replace("\n", "\n\n", 1))
        self.write(third, body)
        self.add_record(twin, "documentation", source="https://docs.example.org/widgetry/ledger/again/",
                        same_as=DOC)
        self.add_record(third, "writing", source="https://www.example.org/blog/ledger-overview/",
                        same_as=twin)
        self.seal()
        self.assertEqual(self.codes()[0], set())

    def test_relative_and_url_front_matter_values_pass(self):
        text = self.path(TALK1).read_text(encoding="utf-8")
        self.write(TALK1, text.replace("synthesized:", "source: palantir/raw/notes.txt\nsynthesized:", 1))
        self.put_routes([dict(r, lines=[a + 1 for a in r["lines"]]) if r["path"] == TALK1 else r
                         for r in self.routes()])
        self.seal()
        self.assertEqual(self.codes()[0], set())

    def test_rendered_files_say_so_on_their_first_line(self):
        for rel in cp.RENDERED:
            first = self.path(rel).read_text(encoding="utf-8").splitlines()[0]
            self.assertTrue(first.startswith("Rendered by `python3 -I -B ci/check_palantir.py"
                                             " --render` from "), first)

    def test_sources_rendering_order(self):
        rows = self.rows(cp.SOURCES_INDEX) + [
            {"url": "https://www.example.org/assets/older.pdf", "kind": "whitepaper",
             "title": "Older", "date_published": "2025-05-01", "path": None},
            {"url": "https://www.example.org/assets/undated.pdf", "kind": "whitepaper",
             "title": "Undated", "date_published": None, "path": None},
            {"url": "https://www.example.org/assets/newer.pdf", "kind": "whitepaper",
             "title": "Newer", "date_published": "2026-06-01", "path": None},
        ]
        self.put(cp.SOURCES_INDEX, rows, key=lambda r: r["url"])
        self.seal()
        self.assertEqual(self.codes()[0], set())
        text = self.path(cp.SOURCES).read_text(encoding="utf-8")
        wp_sec = text.split("### whitepaper", 1)[1]
        self.assertLess(wp_sec.index("Newer"), wp_sec.index("Widgetry Crate Guide"))
        self.assertLess(wp_sec.index("Widgetry Crate Guide"), wp_sec.index("Older"))
        self.assertLess(wp_sec.index("Older"), wp_sec.index("Undated"))

    def test_render_writes_the_indexes_and_their_sums(self):
        want = {rel: self.path(rel).read_bytes() for rel in cp.RENDERED}
        for rel in cp.RENDERED:
            self.path(rel).unlink()
        self.write("SHA256SUMS", f"{'a' * 64}  a.md\n{'b' * 64}  palantir/INDEX.md\n"
                                 f"{'c' * 64}  palantir/raw/notes.txt\n{'d' * 64}  z.md\n")
        got, _ = self.codes("--render")
        self.assertEqual(got, set())
        for rel, data in want.items():
            self.assertEqual(self.path(rel).read_bytes(), data)
        sha = {rel: hashlib.sha256(data).hexdigest() for rel, data in want.items()}
        self.assertEqual(self.path("SHA256SUMS").read_text(encoding="utf-8"),
                         f"{'a' * 64}  a.md\n{sha[cp.INDEX]}  palantir/INDEX.md\n"
                         f"{sha[cp.SOURCES]}  palantir/SOURCES.md\n"
                         f"{sha[cp.TRENDS]}  palantir/TRENDS.md\n"
                         f"{'c' * 64}  palantir/raw/notes.txt\n"
                         f"{sha[cp.TALKS_INDEX]}  palantir/talks/INDEX.md\n{'d' * 64}  z.md\n")

    def test_render_refuses_to_write_on_an_error(self):
        self.put(cp.DECISIONS, [dict(d, cell="nowhere") if d["id"] == "crate-key" else d
                                for d in self.decisions()])
        self.seal()
        self.write(cp.INDEX, "by hand\n")
        got, _ = self.codes("--render")
        self.assertIn("cell_unknown", got)
        self.assertEqual(self.path(cp.INDEX).read_text(encoding="utf-8"), "by hand\n")

    def test_former_resolves_to_the_present_path(self):
        self.assertEqual(self.run_program("--former", DOC_FORMER)[:2], (0, DOC + "\n"))
        self.assertEqual(self.run_program("--former", DOC)[:2], (0, DOC + "\n"))
        self.assertEqual(self.run_program("--former", "docs/widgetry/02-none.md")[:2], (1, ""))

    def test_manifest_markdown_sha256_on_documentation_passes_and_resolves_former(self):
        self.set_record(DOC, markdown_sha256="a" * 64)
        self.seal()
        self.assertEqual(self.codes()[0], set())
        self.assertEqual(self.run_program("--former", DOC_FORMER)[:2], (0, DOC + "\n"))

    def test_files_outside_that_do_not_name_the_root_pass(self):
        self.write("sources/10-a.html", "x\n")
        self.write("docs/other/11-b.md", "x\n")
        self.write("text/20-c.txt", "x\n")
        self.assertEqual(self.codes()[0], set())


class Refusals(Base):
    """One test for each refusal of specs/palantir.md."""

    # R1: places and front matter

    def test_place_unknown(self):
        for rel in ("palantir/stray.md", "palantir/other/a.md"):
            with self.subTest(rel):
                self.fresh()
                self.write(rel, "a file in no place\n")
                self.add_record(rel, "index")
                self.refused("place_unknown")

    def test_talk_front_matter_missing(self):
        rel = "palantir/talks/fair1/fair1-03.md"
        for key, value in (("video_id", None), ("url", ""), ("transcript_source", "whisper"),
                           ("transcript_source", None), ("writer_model", None), ("synthesized", None),
                           ("synthesized", "[]"), ("synthesized", "Summary")):
            with self.subTest((key, value)):
                self.fresh()
                self.write(rel, talk_text("fair1", "Said.", **{key: value}))
                self.add_record(rel, "talk")
                self.refused("talk_front_matter_missing")
        variants = {
            TALK1: "---\nevent: fair1\ntitle: T\nsession_type: keynote\n---\nThe speaker said\n",
            "palantir/talks/fair1/_work/terms.md": "Working terms, no front matter.\n",
            "palantir/talks/fair1/fair1-02.md": "---\nevent: fair1\ntitle: T\nsession_type: x\n"
                                                "duration:\nNo closing line.\n",
        }
        for rel, text in variants.items():
            with self.subTest(rel):
                self.fresh()
                if rel != TALK1:
                    self.add_record(rel, "talk")
                    self.write(rel, text)
                else:
                    self.write(rel, text + "\n" * 9 + "x\n")
                    self.put_routes([r for r in self.routes() if r["path"] != TALK1])
                self.refused("talk_front_matter_missing")

    # R2: the manifest

    def test_record_invalid(self):
        url = "https://docs.example.org/widgetry/ledger/zz/"
        variants = [
            json.dumps({"url": url, "section": "ledger", "title": 5, "path": None}),
            json.dumps({"url": url, "section": "ledger", "title": "T", "path": None, "x": 1}),
            json.dumps({"url": url, "section": "ledger", "title": "T"}),
            "{not json",
            "",
        ]
        for line in variants:
            with self.subTest(line):
                self.fresh()
                self.write(cp.PAGES, self.path(cp.PAGES).read_text(encoding="utf-8") + line + "\n")
                self.refused("record_invalid")
        with self.subTest("a route of role decides with the fields of said"):
            self.fresh()
            self.add_route(decision="crate-key", role="decides", path=RULES, lines=[3, 3],
                           quote="A rule of the ledger is checked", event="fair1", date=None,
                           confirms="not_documented")
            self.refused("record_invalid")
        with self.subTest("a decision silent true"):
            self.fresh()
            rows = self.decisions() + [{"id": "zz", "cell": "why", "question": "Q?", "silent": True}]
            self.put(cp.DECISIONS, rows)
            self.refused("record_invalid")
        with self.subTest("sources record invalid"):
            self.fresh()
            bad = json.dumps({"url": "https://www.example.org/z", "kind": "blog", "title": "Z"})
            self.write(cp.SOURCES_INDEX, self.path(cp.SOURCES_INDEX).read_text(encoding="utf-8") + bad + "\n")
            self.refused("record_invalid")
        for path, val in ((RAW, DOC), (TALK1, DOC), (cp.INDEX, DOC), (DOC, None), (DOC, ""), (BLOG, 5)):
            with self.subTest(("same_as", path, val)):
                self.fresh()
                self.set_record(path, same_as=val)
                self.seal()
                got, _ = self.codes()
                self.assertIn("record_invalid", got)
        for name, rows in (
                ("search on a decision that is not silent",
                 [dict(d, search=["key"]) if d["id"] == "crate-key" else d for d in self.decisions()]),
                ("search empty", [dict(d, search=[]) if d["id"] == "crate-color" else d
                                  for d in self.decisions()]),
                ("search a string", [dict(d, search="color") if d["id"] == "crate-color" else d
                                     for d in self.decisions()])):
            with self.subTest(name):
                self.fresh()
                self.put(cp.DECISIONS, rows)
                self.seal()
                got, lines = self.codes()
                self.assertEqual(got, {"record_invalid", "route_decision_unknown"}, lines)
        for path, val in ((BLOG, "a" * 64), (RAW, "a" * 64), (TALK1, "a" * 64),
                          (DOC, None), (DOC, 5)):
            with self.subTest(("markdown_sha256", path, val)):
                self.fresh()
                self.set_record(path, markdown_sha256=val)
                self.seal()
                got, _ = self.codes()
                self.assertIn("record_invalid", got)

    def test_unsorted_manifest(self):
        rows = self.manifest()
        rows[3], rows[4] = rows[4], rows[3]
        self.put(cp.MANIFEST, rows)
        self.refused("unsorted")

    def test_unsorted_pages(self):
        rows = self.rows(cp.PAGES)
        self.put(cp.PAGES, rows[::-1])
        self.refused("unsorted")

    def test_unsorted_sources(self):
        rows = self.rows(cp.SOURCES_INDEX)
        self.put(cp.SOURCES_INDEX, rows[::-1])
        self.refused("unsorted")

    def test_unsorted_decisions(self):
        self.put(cp.DECISIONS, self.decisions()[::-1])
        self.refused("unsorted")

    def test_unsorted_routes(self):
        rows = self.routes()
        rows[0], rows[1] = rows[1], rows[0]
        self.put(cp.ROUTES, rows)
        self.refused("unsorted")

    def test_manifest_record_missing(self):
        self.write("palantir/raw/extra.txt", "more working notes\n")
        lines = self.refused("manifest_record_missing")
        self.assertEqual(lines, ["manifest_record_missing@palantir/raw/extra.txt"])

    def test_manifest_file_missing(self):
        self.add_record("palantir/raw/ghost.txt", "raw")
        self.refused("manifest_file_missing")

    def test_checksum_differs(self):
        self.write(RAW, "changed\n")
        lines = self.refused("checksum_differs", seal=False)
        self.assertEqual(lines, [f"checksum_differs@{RAW}"])

    def test_sha256_invalid(self):
        for path, value in ((cp.INDEX, "0" * 64), (cp.SOURCES, "0" * 64), (cp.TALKS_INDEX, "0" * 64),
                            (RAW, None), (RAW, "XYZ"), (RAW, "A" * 64)):
            with self.subTest((path, value)):
                self.fresh()
                self.set_record(path, sha256=value)
                self.refused("sha256_invalid", seal=False)
        for value in ("XYZ", "A" * 64, ""):
            with self.subTest(("markdown_sha256", value)):
                self.fresh()
                self.set_record(DOC, markdown_sha256=value)
                self.refused("sha256_invalid", seal=False)

    def test_class_differs(self):
        for path, cls in ((RAW, "writing"), (RAW, "blob"), (BLOG, "documentation"),
                          ("palantir/talks/README.md", "talk"), (DOC, "index")):
            with self.subTest((path, cls)):
                self.fresh()
                self.set_record(path, **{"class": cls})
                self.refused("class_differs")

    def test_source_duplicate(self):
        self.set_record(BLOG, source=self.record(DOC)["source"])
        self.put(cp.SOURCES_INDEX, [dict(r, path=None) if r["path"] == BLOG else r
                                    for r in self.rows(cp.SOURCES_INDEX)])
        self.refused("source_duplicate")

    def test_source_shared_outside_documentation_and_writing_passes(self):
        self.set_record(TALK1, source="https://video.example.org/1")
        self.set_record(TALK2, source="https://video.example.org/1")
        self.seal()
        self.assertEqual(self.codes()[0], set())

    def test_former_duplicate(self):
        for rows in ([RULES], [DOC]):
            with self.subTest(rows):
                self.fresh()
                former = [DOC_FORMER] if rows == [RULES] else [DOC_FORMER, DOC_FORMER]
                self.set_record(rows[0], former=former)
                self.refused("former_duplicate")

    def test_former_exists(self):
        for former in ("docs/other/a.md", RULES):
            with self.subTest(former):
                self.fresh()
                self.set_record(BLOG, former=[former])
                self.refused("former_exists")

    def test_date_invalid(self):
        for copied in ("2026-13-01", "15.01.2026", "2026-1-5", "2026-02-30"):
            with self.subTest(copied):
                self.fresh()
                self.set_record(DOC, copied=copied)
                self.refused("date_invalid")
        with self.subTest("a route's date"):
            self.fresh()
            self.put_routes([dict(r, date="2025/03/01") if r["path"] == TALK1 else r
                             for r in self.routes()])
            self.refused("date_invalid")

    # R3: the pages

    def test_page_path_invalid(self):
        for url_end, path in (("rules/", BLOG), ("stamps/", "palantir/docs/widgetry/ledger/none.md"),
                              ("overview/", RULES)):
            with self.subTest(path):
                self.fresh()
                rows = [dict(r, path=path) if r["url"].endswith(url_end) else r
                        for r in self.rows(cp.PAGES)]
                self.put(cp.PAGES, rows)
                self.refused("page_path_invalid")

    def test_source_kind_unknown(self):
        rows = [dict(r, kind="podcast") if r["kind"] == "whitepaper" else r
                for r in self.rows(cp.SOURCES_INDEX)]
        self.put(cp.SOURCES_INDEX, rows)
        self.refused("source_kind_unknown")

    def test_source_path_invalid(self):
        for url_end, path in (("crate-keys/", DOC), ("widgetry-guide.pdf", "palantir/writing/whitepapers/none.md"),
                              ("widgetry-guide.pdf", BLOG)):
            with self.subTest((url_end, path)):
                self.fresh()
                rows = [dict(r, path=path) if r["url"].endswith(url_end) else r
                        for r in self.rows(cp.SOURCES_INDEX)]
                self.put(cp.SOURCES_INDEX, rows)
                self.refused("source_path_invalid")

    # R4: the concepts

    def test_concepts_invalid(self):
        cells = json.loads(self.path(cp.CONCEPTS).read_text(encoding="utf-8"))
        variants = {
            "a cell missing": [c for c in cells if c["id"] != "agents"],
            "a cell twice": cells + [cells[-1]],
            "a cell unknown": cells + [{"id": "extra", "title": "T", "definition": "D"}],
            "a field more": [dict(c, note="x") if c["id"] == "agents" else c for c in cells],
            "an empty title": [dict(c, title="") if c["id"] == "agents" else c for c in cells],
        }
        for name, data in variants.items():
            with self.subTest(name):
                self.fresh()
                self.write(cp.CONCEPTS, json.dumps(data))
                self.refused("concepts_invalid")
        for name, text in (("not JSON", "[{"), ("not a list", json.dumps({"cells": cells}))):
            with self.subTest(name):
                self.fresh()
                self.write(cp.CONCEPTS, text)
                self.seal()
                got, _ = self.codes()
                self.assertEqual(got, {"concepts_invalid", "cell_unknown"})

    def test_index_file_missing(self):
        for rel in (cp.PAGES, cp.SOURCES_INDEX, cp.CONCEPTS, cp.ROUTES, cp.DECISIONS, "palantir/README.md"):
            with self.subTest(rel):
                self.fresh()
                self.path(rel).unlink()
                self.put_manifest([r for r in self.manifest() if r["path"] != rel])
                if rel == cp.DECISIONS:
                    self.seal()
                    got, lines = self.codes()
                    self.assertIn("index_file_missing", got)
                    self.assertIn(f"index_file_missing@{rel}", lines)
                    continue
                if rel == cp.CONCEPTS:
                    self.put(cp.DECISIONS, [])
                    self.put(cp.ROUTES, [])
                lines = self.refused("index_file_missing")
                self.assertEqual(lines, [f"index_file_missing@{rel}"])

    # R5: the decisions and the routes

    def test_index_directory(self):
        self.path("palantir/index/more").mkdir()
        lines = self.refused("index_directory", seal=False)
        self.assertEqual(lines, ["index_directory@palantir/index/more"])

    def test_index_file_unknown(self):
        for rel in ("palantir/index/more-routes.jsonl", "palantir/index/README.md"):
            with self.subTest(rel):
                self.fresh()
                self.write(rel, self.path(cp.ROUTES).read_text(encoding="utf-8").splitlines()[0] + "\n")
                self.add_record(rel, "index")
                lines = self.refused("index_file_unknown")
                self.assertEqual(lines, [f"index_file_unknown@{rel}"])

    def test_cell_unknown(self):
        self.put(cp.DECISIONS, [dict(d, cell="language-nothing") if d["id"] == "crate-key" else d
                                for d in self.decisions()])
        self.refused("cell_unknown")

    def test_question_too_long(self):
        self.put(cp.DECISIONS, [dict(d, question="é" * 81) if d["id"] == "crate-color" else d
                                for d in self.decisions()])
        self.refused("question_too_long")

    def test_decision_undecided(self):
        with self.subTest("its decides route made also"):
            self.put_routes([dict(r, role="also") if r["role"] == "decides" and r["path"] == DOC
                             else r for r in self.routes()])
            self.refused("decision_undecided")
        with self.subTest("decided only on writing"):
            self.fresh()
            rows = [r for r in self.routes() if not (r["role"] == "decides" and r["path"] == RULES)]
            rows.append({"decision": "rule-before-write", "role": "decides", "path": BLOG,
                         "lines": [3, 4], "quote": "a crate key must outlive the crate itself,"})
            self.put_routes(rows)
            self.refused("decision_undecided")

    def test_silent_decided(self):
        self.add_route(decision="crate-color", role="decides", path=RULES, lines=[3, 3],
                       quote="A rule of the ledger is checked")
        self.refused("silent_decided")

    def test_decision_duplicate(self):
        rows = self.decisions()
        self.put(cp.DECISIONS, rows[:2] + [rows[1]] + rows[2:])
        self.refused("decision_duplicate")

    def test_route_decision_unknown(self):
        self.add_route(decision="zz-unknown", role="also", path=DOC, lines=[3, 4],
                       quote="the key is chosen once and never reused")
        self.refused("route_decision_unknown")

    def test_route_path_unknown(self):
        self.add_route(decision="crate-key", role="also",
                       path="palantir/docs/widgetry/ledger/none.md", lines=[1, 1],
                       quote="one two three four five six")
        self.refused("route_path_unknown")

    def test_route_class_refused(self):
        for path in (RAW, "palantir/talks/README.md", cp.INDEX, cp.CONCEPTS):
            with self.subTest(path):
                self.fresh()
                self.add_route(decision="crate-key", role="also", path=path, lines=[1, 1],
                               quote="one two three four five six")
                self.refused("route_class_refused")

    def test_role_unknown(self):
        self.put_routes([dict(r, role="maybe") if r["role"] == "also" else r for r in self.routes()])
        self.refused("role_unknown")

    def test_role_requires_copy(self):
        for role in ("decides", "also"):
            with self.subTest(role):
                self.fresh()
                self.add_route(decision="rule-before-write", role=role, path=TALK2, lines=[20, 21],
                               quote="a rule is checked before the row")
                self.refused("role_requires_copy")

    def test_role_requires_talk(self):
        for path, lines, quote in ((BLOG, [3, 3], "we learned that a crate key must"),
                                   (DOC, [4, 4], "the key is chosen once and never")):
            with self.subTest(path):
                self.fresh()
                self.add_route(decision="crate-key", role="said", path=path, lines=lines,
                               quote=quote, event="fair1", date=None, confirms="not_documented")
                self.refused("role_requires_talk")

    def test_lines_too_long(self):
        self.add_route(decision="rule-before-write", role="also", path=RULES, lines=[1, 82],
                       quote="A rule of the ledger is checked")
        self.refused("lines_too_long")

    def test_lines_out_of_range(self):
        for lines in ([95, 120], [4, 3], [0, 3], [101, 101]):
            with self.subTest(lines):
                self.fresh()
                self.add_route(decision="rule-before-write", role="also", path=RULES, lines=lines,
                               quote="A rule of the ledger is checked")
                self.refused("lines_out_of_range")

    def test_quote_length(self):
        for quote in ("a key outlives its crate",
                      " ".join(["word"] * 31)):
            with self.subTest(quote):
                self.fresh()
                self.add_route(decision="crate-key", role="said", path=TALK2, lines=[21, 22],
                               quote=quote, event="fair2", date=None, confirms="not_documented")
                self.refused("quote_length")
        with self.subTest("six words pass"):
            self.fresh()
            self.add_route(decision="crate-key", role="said", path=TALK2, lines=[21, 22],
                           quote="a key outlives its crate in", event="fair2", date=None,
                           confirms="not_documented")
            self.seal()
            self.assertEqual(self.codes()[0], set())

    def test_quote_not_found(self):
        with self.subTest("a word changed"):
            self.put_routes([dict(r, quote=r["quote"].replace("once", "twice"))
                             if r["role"] == "decides" and r["path"] == DOC else r
                             for r in self.routes()])
            self.refused("quote_not_found")
        with self.subTest("outside the lines"):
            self.fresh()
            self.put_routes([dict(r, lines=[5, 7]) if r["role"] == "decides" and r["path"] == DOC
                             else r for r in self.routes()])
            self.refused("quote_not_found")

    def test_confirms_invalid(self):
        for confirms in (BLOG, "palantir/docs/widgetry/ledger/none.md", "undocumented", RAW):
            with self.subTest(confirms):
                self.fresh()
                self.put_routes([dict(r, confirms=confirms) if r["path"] == TALK1 else r
                                 for r in self.routes()])
                self.refused("confirms_invalid")

    def test_said_event_differs(self):
        self.put_routes([dict(r, event="fair9") if r["path"] == TALK1 else r for r in self.routes()])
        self.refused("said_event_differs")

    # R45 to R47 and R53: agent use

    def test_foreign_path(self):
        variants = (
            (TALK1, "synthesized:", "source: /home/someone/work/fair1-01.md\nsynthesized:"),
            (TALK2, "synthesized:", "source: '~/work/fair2-01.md'\nsynthesized:"),
            (TALK1, "synthesized:", "source: \"C:\\\\work\\\\fair1-01.md\"\nsynthesized:"),
        )
        for rel, old, new in variants:
            with self.subTest(new):
                self.fresh()
                self.write(rel, self.path(rel).read_text(encoding="utf-8").replace(old, new, 1))
                self.put_routes([r for r in self.routes() if r["path"] != rel])
                lines = self.refused("foreign_path")
                self.assertEqual(lines, [f"foreign_path@{rel}"])
        with self.subTest("a copy's front matter"):
            self.fresh()
            rel = "palantir/docs/widgetry/ledger/stamps.md"
            self.write(rel, "---\ntitle: Stamps\nraw_html: /srv/pages/stamps.html\n---\n# Stamps\n")
            self.add_record(rel, "documentation", source="https://docs.example.org/widgetry/ledger/stamps/")
            self.refused("foreign_path")

    def test_route_into_synthesis(self):
        for lines in ([14, 16], [16, 20], [12, 22]):
            with self.subTest(lines):
                self.fresh()
                self.add_route(decision="rule-before-write", role="said", path=TALK2, lines=lines,
                               quote="A rule is checked before the row is written,",
                               event="fair2", date=None, confirms="not_documented")
                self.refused("route_into_synthesis")

    def test_same_as_routed(self):
        twin = "palantir/docs/widgetry/ledger/overview-again.md"
        self.write(twin, self.path(DOC).read_text(encoding="utf-8"))
        self.add_record(twin, "documentation", source="https://docs.example.org/widgetry/ledger/again/",
                        same_as=DOC)
        self.add_route(decision="crate-key", role="also", path=twin, lines=[3, 4],
                       quote="the key is chosen once and never reused for another crate.")
        lines = self.refused("same_as_routed")
        self.assertEqual(len(lines), 1)

    def test_duplicate_body(self):
        twin = "palantir/docs/widgetry/ledger/overview-again.md"
        blog = "palantir/writing/blog/crate-keys-again.md"
        variants = {
            "no same_as": ({twin: None}, f"duplicate_body@{DOC}"),
            "same_as elsewhere": ({twin: RULES}, f"duplicate_body@{DOC}"),
        }
        for name, (same, want) in variants.items():
            with self.subTest(name):
                self.fresh()
                self.write(twin, "---\ntitle: Again\n---\n" + self.path(DOC).read_text(encoding="utf-8"))
                extra = {} if same[twin] is None else {"same_as": same[twin]}
                self.add_record(twin, "documentation",
                                source="https://docs.example.org/widgetry/ledger/again/", **extra)
                lines = self.refused("duplicate_body")
                self.assertEqual(lines, [want])
        with self.subTest("writing too"):
            self.fresh()
            self.write(blog, self.path(BLOG).read_text(encoding="utf-8").replace(" ", "  "))
            self.add_record(blog, "writing", source="https://www.example.org/blog/crate-keys-again/")
            self.refused("duplicate_body")

    def test_hand_index(self):
        for rel in ("palantir/talks/GLOSSARY.md", "palantir/talks/notes.txt"):
            with self.subTest(rel):
                self.fresh()
                self.write(rel, "Hand-written.\n")
                self.add_record(rel, "index")
                lines = self.refused("hand_index")
                self.assertEqual(lines, [f"hand_index@{rel}"])

    # R6: the rendering

    def test_render_differs(self):
        for rel in cp.RENDERED:
            with self.subTest(rel):
                self.fresh()
                self.write(rel, self.path(rel).read_text(encoding="utf-8") + "by hand\n")
                lines = self.refused("render_differs", seal=False)
                self.assertEqual(lines, [f"render_differs@{rel}"])

    # R8: outside the root

    def test_outside_root(self):
        for rel in ("docs/palantir/a.md", "docs/other/PALANTIR-notes.md", "sources/13-x.html",
                    "text/sub/19-y.txt", "sources/palantir/devcon/a.html", "text/11-a.txt"):
            with self.subTest(rel):
                self.fresh()
                self.write(rel, "x\n")
                lines = self.refused("outside_root", seal=False)
                self.assertEqual(lines, [f"outside_root@{rel}"])


if __name__ == "__main__":
    unittest.main()
