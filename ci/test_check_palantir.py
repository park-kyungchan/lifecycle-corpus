"""ci/check_palantir.py on scratch copies of ci/fixtures/palantir/valid: one test for each refusal.

Each test copies the invented fixture tree and the program into a scratch tree, makes one fault,
seals the tree (the manifest's checksums and the renderings made anew, so that only the fault
remains) and runs the program there.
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
ANNOUNCE = "palantir/docs/widgetry/announcements/2026-01.md"
NOTES = "palantir/docs/widgetry/release-notes/2026.md"
API = "palantir/docs/widgetry/api/v2/get-crate.md"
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
        self.path(rel).write_bytes(text.encode("utf-8"))

    def read(self, rel):
        return self.path(rel).read_text(encoding="utf-8")

    def maps(self):
        return sorted(p.relative_to(self.root).as_posix() for p in self.path(cp.MAPS).rglob("*")
                      if p.is_file())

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

    def rebasis(self):
        """Every basis made anew from the copies as they are: a decision's names the copies of its routes of
        role decides, a route of role decides its copy, a conflict the copies of its values, an alias its
        copy, each beside the paths it named before (a judgement confirmed again)."""
        def sha(path):
            f = self.path(path)
            return hashlib.sha256(f.read_bytes()).hexdigest() if f.is_file() else "0" * 64

        def fresh(obj, paths):
            old = obj.get("basis") if isinstance(obj.get("basis"), list) else []
            keep = {b["path"] for b in old if isinstance(b, dict) and isinstance(b.get("path"), str)}
            obj["basis"] = [{"path": p, "sha256": sha(p)} for p in sorted(keep | set(paths))]

        def rows(rel):
            out = []
            for line in self.read(rel).splitlines():
                try:
                    out.append(json.loads(line))
                except ValueError:
                    out.append(line)
            return out

        def put(rel, rows):
            self.write(rel, "".join((r if isinstance(r, str) else json.dumps(r, ensure_ascii=False)) + "\n"
                                    for r in rows))

        rests = {}
        if self.path(cp.ROUTES).is_file():
            routes = rows(cp.ROUTES)
            for r in routes:
                if isinstance(r, dict) and r.get("role") == "decides" and isinstance(r.get("path"), str):
                    fresh(r, [r["path"]])
                    rests.setdefault(r.get("decision"), set()).add(r["path"])
            put(cp.ROUTES, routes)
        if self.path(cp.DECISIONS).is_file():
            decisions = rows(cp.DECISIONS)
            for d in decisions:
                if isinstance(d, dict) and ("basis" in d or d.get("id") in rests):
                    fresh(d, rests.get(d.get("id"), ()))
            put(cp.DECISIONS, decisions)
        for rel in (cp.CONFLICTS, cp.ALIASES):
            if self.path(rel).is_file():
                records = rows(rel)
                for c in records:
                    if isinstance(c, dict) and "basis" in c:
                        paths = [c["path"]] if rel == cp.ALIASES else [
                            v["path"] for v in c.get("values") or [] if isinstance(v, dict) and "path" in v]
                        fresh(c, [p for p in paths if isinstance(p, str)])
                put(rel, records)

    def seal(self, basis=True):
        """The renderings and the manifest's checksums made anew from the tree as it is, and, unless
        basis is false, every basis (rebasis)."""
        if basis:
            self.rebasis()
        s = cp.check(self.root, rendering=True)
        texts = cp.render(s)
        for rel, text in texts.items():
            self.write(rel, text)
        for p in sorted(self.path(cp.MAPS).rglob("*")):
            if p.is_file() and p.relative_to(self.root).as_posix() not in texts:
                p.unlink()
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
        s = cp.check(self.root, rendering=True)
        self.write(cp.ITEMS, cp.render_items(s))

    # -- the program

    def run_program(self, *args):
        r = subprocess.run([sys.executable, "-I", "-B", "ci/check_palantir.py", *args],
                           cwd=self.root, capture_output=True, text=True)
        return r.returncode, r.stdout, r.stderr

    def tool(self, name, *args):
        """Run tools/<name> of this repository in the scratch tree."""
        (self.root / "tools").mkdir(exist_ok=True)
        shutil.copy2(ROOT / "tools" / name, self.root / "tools" / name)
        r = subprocess.run([sys.executable, "-I", "-B", f"tools/{name}", *args], cwd=self.root,
                           capture_output=True, text=True)
        return r.returncode, r.stdout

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

    def refused(self, code, seal=True, basis=True):
        if seal:
            self.seal(basis)
        got, lines = self.codes()
        self.assertEqual(got, {code}, "\n".join(lines))
        return lines


class Passing(Base):
    def test_valid_fixture_passes(self):
        got, _ = self.codes()
        self.assertEqual(got, set())
        _, out, _ = self.run_program()
        self.assertEqual(out.strip().splitlines()[-1], "palantir: 56 files, 7 routes, 0 errors")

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
        cell = self.read("palantir/maps/cells/language-data.md")
        said = [line for line in cell.splitlines() if line.startswith("- said")]
        self.assertTrue(said[0].startswith(f"- said (latest): {TALK2}:22-22 · talk transcript, fair2"), said)
        self.assertTrue(said[1].startswith(f"- said: {TALK1}:20-21 · talk transcript, fair1, 2025-03-01"), said)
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
                 if line.startswith("### ")]
        self.assertEqual(heads, ["### fair2 (1 session)", "### fair10 (1 session)", "### fair1 (1 session)"])
        trends = self.read(cp.TRENDS)
        self.assertIn("- palantir/talks/fair10/fair10-01.md · T · panel · 1:00\n\nNo route of role said yet.",
                      trends)
        self.assertIn("Said, by cell (3 routes): palantir/maps/talks/fair2.md", trends)
        self.assertIn("- 2026-02: 0 announcements, 1 release-note entry, 1 marked:"
                      " palantir/maps/changes/2026-02.md\n- 2026-01:", trends)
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
        for rel in cp.RENDERED + tuple(self.maps()):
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
        self.assertIn("- `whitepaper` (publisher writing): 0 of 4 copied: palantir/maps/sources/whitepaper.md",
                      self.read(cp.SOURCES))
        wp_sec = self.read("palantir/maps/sources/whitepaper.md")
        self.assertLess(wp_sec.index("Newer"), wp_sec.index("Widgetry Crate Guide"))
        self.assertLess(wp_sec.index("Widgetry Crate Guide"), wp_sec.index("Older"))
        self.assertLess(wp_sec.index("Older"), wp_sec.index("Undated"))

    def test_render_writes_the_indexes_and_their_sums(self):
        written = list(cp.RENDERED) + [cp.ITEMS] + self.maps()
        want = {rel: self.path(rel).read_bytes() for rel in written}
        for rel in written:
            self.path(rel).unlink()
        self.write("palantir/maps/cells/gone.md", "a map no longer rendered\n")
        self.write("SHA256SUMS", f"{'a' * 64}  a.md\n{'b' * 64}  palantir/INDEX.md\n"
                                 f"{'e' * 64}  palantir/maps/cells/gone.md\n"
                                 f"{'c' * 64}  palantir/raw/notes.txt\n{'d' * 64}  z.md\n")
        got, _ = self.codes("--render")
        self.assertEqual(got, set())
        for rel, data in want.items():
            self.assertEqual(self.path(rel).read_bytes(), data)
        self.assertFalse(self.path("palantir/maps/cells/gone.md").exists())
        self.assertEqual(self.maps(), sorted(rel for rel in written if rel.startswith(cp.MAPS)))
        sums = {rel: f"{hashlib.sha256(data).hexdigest()}  {rel}\n" for rel, data in want.items()}
        sums.update({"a.md": f"{'a' * 64}  a.md\n", "palantir/raw/notes.txt": f"{'c' * 64}  palantir/raw/notes.txt\n",
                     "z.md": f"{'d' * 64}  z.md\n"})
        self.assertEqual(self.path("SHA256SUMS").read_text(encoding="utf-8"),
                         "".join(sums[rel] for rel in sorted(sums)))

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

    # R40 to R43: the navigation

    def test_start_says_the_answer_order_the_rules_and_the_search(self):
        twin = "palantir/docs/widgetry/ledger/overview-again.md"
        self.write(twin, self.read(DOC))
        self.add_record(twin, "documentation", source="https://docs.example.org/widgetry/ledger/again/",
                        same_as=DOC)
        self.seal()
        self.assertEqual(self.codes()[0], set())
        start = self.read(cp.START)
        lines = start.splitlines()
        self.assertLessEqual(len(lines), cp.START_LINES)
        self.assertEqual(self.record(cp.START)["sha256"], None)
        for step in ("1. Read this file.", "2. Open the map of the question's cell",
                     "3. Then, for what a product does, the docs map", "4. Read only the line ranges",
                     "5. Cite each passage you use as `path:a-b`"):
            self.assertTrue(any(line.startswith(step) for line in lines), step)
        flat = " ".join(line.strip() for line in lines)
        for rule in ("Name the class of each source: docs copy", "talk transcript", "publisher writing",
                     "community thread", "Prefer docs copies for what the product does, and talks for"
                     " what Palantir said or plans", "Give the date of any change",
                     "say which older passage it supersedes", "is out of date",
                     "When two passages disagree, cite both and say which is current and why",
                     "say \"not in the corpus\" only after", "Never cite palantir/index/, palantir/maps/,"
                     " palantir/raw/", "synthesized", "Run tools/find.py first", "read its indented notes",
                     "`announced:` dates the changes to the page: give that date",
                     "name that older statement and say it is out of date", "`conflict`: the passages disagree:"
                     " cite both, and say which is current and why", "never cite a line past it",
                     "When a talk or a writing says more than the docs, say which class says it",
                     "Then run the search", "the line count of its file",
                     "matching registry conflicts with no hit get one line each (at most 3). With --rows a registry block appears at the top",
                     "Write every answer in this form: the five parts, numbered, in this order",
                     "says \"none found\"", "go through the `answer checklist:` that ends the output of tools/find.py",
                     "an `answer checklist:` (with qualifiers) ends the output; otherwise the checklist covers warnings shown"):
            self.assertIn(rule, flat)
        form = [line for line in lines if re.match(r"[1-5]\. (Answer|Out of date|Qualifiers|Sources|Not in the corpus):",
                                                     line)]
        self.assertEqual([line.split(":", 1)[0] for line in form],
                         ["1. Answer", "2. Out of date", "3. Qualifiers", "4. Sources", "5. Not in the corpus"])
        for part, words in zip(form, (("current value", "date it became current"),
                                      ("what it says", "`path:a-b`", "its date", "why it is superseded"),
                                      ("scope", "exceptions", "kind of limit", "second half", "\"only\"", "\"except\"",
                                       "\"not\""),
                                      ("class of each claim", "announcement", "release note", "community",
                                       "only a talk or a writing makes, also what the documentation says on it"),
                                      ("what was searched for", "not found"))):
            for w in words:
                self.assertIn(w, part)
        self.assertLess(lines.index(form[0]), lines.index("## Search"))
        self.assertGreater(lines.index(form[0]), lines.index("## How to answer"))
        search = start.split("```\n", 1)[1].split("```", 1)[0]
        self.assertTrue(search.startswith("python3 -I -B tools/find.py <words...>"), search)
        self.assertNotIn("rg ", search)
        self.assertIn("never a plain recursive grep", flat)
        cells = [line for line in lines if line.startswith("| `")]
        ids = [c["id"] for c in json.loads(self.read(cp.CONCEPTS))]
        self.assertEqual([line.split("`")[1] for line in cells], ids)
        for cid, line in zip(ids, cells):
            self.assertTrue(line.endswith(f"| palantir/maps/cells/{cid}.md |"), line)
        months = [line for line in lines if line.startswith("| 2026-")]
        self.assertEqual(months, ["| 2026-02 | 0 | 1 | 1 | palantir/maps/changes/2026-02.md |",
                                  "| 2026-01 | 2 | 1 | 2 | palantir/maps/changes/2026-01.md |"])
        self.assertIn("- Docs of widgetry: 6 copies in 4 sections: palantir/maps/docs/widgetry.md", lines)
        self.assertIn("Docs copies: 6; publisher writings: 1; community threads: 0; talk transcripts: 2,"
                      " of 2 events; decisions: 3 (1 silent); routes: 7; months of changes: 2;", flat)
        self.assertIn("- `crate-color` (`why`): Which color is a crate painted?", lines)

    def test_index_and_sources_point_to_maps(self):
        index = [line for line in self.read(cp.INDEX).splitlines() if line.startswith("- ")]
        ids = [c["id"] for c in json.loads(self.read(cp.CONCEPTS))]
        self.assertEqual(len(index), len(ids))
        for cid, line in zip(ids, index):
            self.assertTrue(line.startswith(f"- `{cid}` ") and line.endswith(f": palantir/maps/cells/{cid}.md"),
                            line)
        self.assertIn("- `language-data` Language: data: 1 decision (0 silent), 4 routes, 1 known conflict:"
                      " palantir/maps/cells/language-data.md", index)
        cell = self.read("palantir/maps/cells/why.md")
        self.assertIn("## `crate-color` (silent): Which color is a crate painted?\n\n- silent: searched"
                      " 'color' and 'paint' in palantir/docs/widgetry: no page decides it\n", cell)
        cell = self.read("palantir/maps/cells/language-data.md")
        self.assertIn(f"- decides: {DOC}:3-4 · docs copy, copied 2026-01-15 · § Ledger overview\n", cell)
        self.assertIn(f"- also: {BLOG}:3-4 · publisher writing: blog, copied 2026-02-01", cell)
        sources = [line for line in self.read(cp.SOURCES).splitlines() if line.startswith("- ")]
        self.assertEqual(sources, [
            "- `docs/widgetry` (docs copies): 5 of 6 copied: palantir/maps/sources/docs-widgetry.md",
            "- `blog` (publisher writing): 1 of 1 copied: palantir/maps/sources/blog.md",
            "- `community` (community threads): 0 of 1 copied: palantir/maps/sources/community.md",
            "- `whitepaper` (publisher writing): 0 of 1 copied: palantir/maps/sources/whitepaper.md"])
        docs = self.read("palantir/maps/sources/docs-widgetry.md")
        self.assertIn("## ledger (2/3 copied)\n\n- Ledger overview · palantir/docs/widgetry/ledger/overview.md"
                      " · https://docs.example.org/widgetry/ledger/overview/\n", docs)
        self.assertIn("- Ledger stamps · not copied · https://docs.example.org/widgetry/ledger/stamps/", docs)

    def test_docs_map_lists_copies_with_their_headings(self):
        twin = "palantir/docs/widgetry/ledger/overview-again.md"
        self.write(twin, self.read(DOC))
        self.add_record(twin, "documentation", source="https://docs.example.org/widgetry/ledger/again/",
                        same_as=DOC, title="Ledger overview, again")
        self.seal()
        self.assertEqual(self.codes()[0], set())
        ledger = self.read("palantir/maps/docs/widgetry/ledger.md").splitlines()
        at = ledger.index(f"- {DOC} · Ledger overview · copied 2026-01-15 · 9 lines")
        self.assertEqual(ledger[at + 1], "  - 7 Fields")
        at = ledger.index(f"- {twin} · Ledger overview, again · copy date not recorded · 9 lines"
                          f" · same body as {DOC}: cite that copy")
        self.assertTrue(ledger[at + 1].startswith("- "), ledger[at + 1])
        self.assertIn(f"- {RULES} · Ledger rules · copied 2026-01-15 · 100 lines", ledger)
        announce = self.read("palantir/maps/docs/widgetry/announcements.md")
        self.assertIn("  - 6 Crate keys renamed to yard keys · 14 Stamp service now generally available [GA]"
                      " · 18 › Details\n", announce)
        self.assertNotIn("a line of a code block", announce)
        api = self.read("palantir/maps/docs/widgetry/api.md")
        self.assertTrue(api.endswith(f"\n- {API} · Get Crate · copied 2026-02-01 · 10 lines\n"), api)
        self.assertIn("API endpoint pages are listed by title and path only", api)
        product = self.read("palantir/maps/docs/widgetry.md")
        self.assertIn("- `ledger`: 3 copies: palantir/maps/docs/widgetry/ledger.md\n", product)
        self.assertIn("- `api`: 1 copy: palantir/maps/docs/widgetry/api.md\n", product)

    def test_changes_map_dates_lines_and_marks(self):
        jan = self.read("palantir/maps/changes/2026-01.md")
        self.assertIn(f"## Announcements: {ANNOUNCE} (docs copy, copied 2026-02-01)\n\n"
                      f"- 2026-01-20 · {ANNOUNCE}:6-10 · Crate keys renamed to yard keys [rename]\n"
                      f"- 2026-01-05 · {ANNOUNCE}:14-24 · Stamp service now generally available [GA]\n", jan)
        self.assertIn(f"## Release notes dated 2026-01: {NOTES} (docs copy, copied 2026-02-03)\n\n"
                      f"- 2026-01-12 · {NOTES}:14-18 · Faster ledger search · Search · ENHANCEMENT\n", jan)
        feb = self.read("palantir/maps/changes/2026-02.md")
        self.assertIn(f"- 2026-02-02 · {NOTES}:6-12 · Legacy ledger export deprecated [deprecation] · Ledger"
                      " · DEPRECATION\n", feb)
        self.assertNotIn("Announcements:", feb)
        self.assertEqual(cp.marks("Object Sets renamed; legacy view deprecated (GA)"),
                         ["[rename]", "[deprecation]", "[GA]"])
        self.assertEqual(cp.marks("Gauge widget now available"), [])

    def test_a_same_as_copy_is_left_out_of_the_changes(self):
        twin = "palantir/docs/widgetry/announcements/2026-03.md"
        self.write(twin, self.read(ANNOUNCE).replace("January", "March"))
        self.add_record(twin, "documentation", source="https://docs.example.org/widgetry/announcements/2026-03/",
                        same_as=ANNOUNCE)
        self.seal()
        self.assertEqual(self.codes()[0], set())
        self.assertFalse(self.path("palantir/maps/changes/2026-03.md").exists())

    def test_a_map_over_the_bound_is_split_into_parts(self):
        heads = "".join(f"## Section {k:03d} of the crate handbook, in its long form\n\nText.\n\n"
                        for k in range(40))
        rows = self.manifest()
        for n in range(30):
            rel = f"palantir/docs/widgetry/handbook/page-{n:02d}.md"
            self.write(rel, f"# Page {n}\n\n{heads}")
            rows.append({"path": rel, "sha256": "0" * 64, "class": "documentation",
                         "source": f"https://docs.example.org/widgetry/handbook/page-{n:02d}/",
                         "copied": "2026-01-15", "title": f"Page {n}", "former": []})
        self.put_manifest(rows)
        self.seal()
        self.assertEqual(self.codes()[0], set())
        parts = [rel for rel in self.maps() if rel.startswith("palantir/maps/docs/widgetry/handbook")]
        self.assertGreater(len(parts), 2)
        base = "palantir/maps/docs/widgetry/handbook.md"
        self.assertEqual(parts, [f"palantir/maps/docs/widgetry/handbook-{i:02d}.md"
                                 for i in range(1, len(parts))] + [base])
        listing = self.read(base)
        self.assertIn("- palantir/maps/docs/widgetry/handbook-01.md: page-00 to page-", listing)
        for rel in parts:
            data = self.path(rel).read_bytes()
            self.assertLessEqual(len(data), cp.BOUND)
            self.assertTrue(all(len(line) <= cp.LINE_MAX for line in data.decode().splitlines()))
        joined = "".join(self.read(rel) for rel in parts[:-1])
        for n in range(30):
            self.assertEqual(joined.count(f"- palantir/docs/widgetry/handbook/page-{n:02d}.md · Page {n} ·"), 1)
        self.assertIn("- `handbook`: 30 copies: " + base, self.read("palantir/maps/docs/widgetry.md"))
        before = {rel: self.path(rel).read_bytes() for rel in self.maps()}
        self.seal()
        self.assertEqual(before, {rel: self.path(rel).read_bytes() for rel in self.maps()})

    def test_a_long_line_is_wrapped_not_cut(self):
        title = " ".join(["long"] * 150)
        self.set_record(RULES, title=title)
        self.seal()
        self.assertEqual(self.codes()[0], set())
        ledger = self.read("palantir/maps/docs/widgetry/ledger.md")
        self.assertTrue(all(len(line) <= cp.LINE_MAX for line in ledger.splitlines()))
        self.assertEqual(" ".join(ledger.split()).count(f"{RULES} · {title} · copied"), 1)

    # R49 to R52, R55 and R56: basis, silence, conflicts, aliases, rebase and refresh

    def test_conflicts_are_rendered_in_start_and_the_cells(self):
        self.add_route(decision="crate-key", role="also", path=DOC, lines=[4, 4],
                       quote="Each row carries a crate key, and the key")
        self.seal()
        self.assertEqual(self.codes()[0], set())
        start = self.read(cp.START)
        self.assertIn("## Known conflicts\n", start)
        self.assertIn("| What the key of a crate is called. | yard key (since 2026-01-20) |"
                      " palantir/maps/cells/language-data.md |\n", start)
        cell = self.read("palantir/maps/cells/language-data.md")
        values = (f"    - crate key · {DOC}:4-4 · undated · docs copy, copied 2026-01-15\n"
                  f"    - yard key, renamed from crate key · {ANNOUNCE}:6-10 · 2026-01-20 · docs copy, copied"
                  " 2026-02-01\n"
                  "    - current: yard key (since 2026-01-20). Why: The dated announcement renames the crate key;"
                  " the overview, copied 2026-01-15, predates it.\n")
        self.assertIn(f"- decides: {DOC}:3-4 · docs copy, copied 2026-01-15 · § Ledger overview\n"
                      "  - conflict `language-data.crate-key-name`: What the key of a crate is called.\n" + values,
                      cell)
        self.assertIn(f"- also: {DOC}:4-4 · docs copy, copied 2026-01-15 · § Ledger overview\n"
                      "  - conflict `language-data.crate-key-name`: as above\n", cell)
        self.assertNotIn(f"{BLOG}:3-4 · publisher writing: blog, copied 2026-02-01\n  - conflict", cell)
        self.assertIn("## Conflict `language-data.crate-key-name`: What the key of a crate is called.\n\n"
                      + "".join(line[4:] + "\n" for line in values.splitlines()), cell)
        self.assertNotIn("## Conflict", self.read("palantir/maps/cells/why.md"))

    def test_aliases_are_rendered(self):
        self.set_record(RULES, title="Yard key rules")
        self.set_record(DOC, title="Crate key and yard key")
        self.seal()
        self.assertEqual(self.codes()[0], set())
        aliases = self.read(cp.ALIASES_MAP)
        self.assertIn(f"\n- yard key, formerly crate key: {ANNOUNCE}:6-10\n", aliases)
        start = self.read(cp.START)
        self.assertIn("## Also known as\n\nyard key (formerly crate key)\nEvery name with the passages that say"
                      " so: palantir/maps/aliases.md.", start)
        ledger = self.read("palantir/maps/docs/widgetry/ledger.md")
        self.assertIn(f"- {RULES} · Yard key rules (formerly crate key) · copied", ledger)
        self.assertIn(f"- {DOC} · Crate key and yard key · copied", ledger)

    def test_an_alias_record_covers_the_rename_lines_of_its_copy(self):
        rel = "palantir/docs/widgetry/ledger/stamps.md"
        self.write(rel, "# Stamps\n\nThe Stamp Desk (formerly the Gate Office) writes the stamps.\n"
                        "The Gate Office was renamed to Stamp Desk in 2025.\n")
        self.add_record(rel, "documentation", source="https://docs.example.org/widgetry/ledger/stamps-desk/")
        self.put(cp.ALIASES, self.rows(cp.ALIASES) + [
            {"old": "Gate Office", "new": "Stamp Desk", "path": rel, "lines": [3, 3], "basis": []}],
            key=lambda a: (a["new"], a["old"], a["path"]))
        self.seal()
        self.assertEqual(self.codes()[0], set())
        self.assertIn(f"- Stamp Desk, formerly Gate Office: {rel}:3-3", self.read(cp.ALIASES_MAP))

    def test_lines_that_say_no_rename_need_no_alias(self):
        rel = "palantir/docs/widgetry/ledger/stamps.md"
        twin = "palantir/docs/widgetry/ledger/stamps-again.md"
        text = ("# Stamps\n\nA row can be renamed to anything. The clerk previously wrote by hand.\n"
                "Formerly, clerks wrote by hand. The stamp is now called by the clerk.\n"
                "```text\nThe Gate Office was renamed to Stamp Desk.\n```\n"
                "## Content as served\n\nThe Gate Office was renamed to Stamp Desk.\n")
        self.write(rel, text)
        self.add_record(rel, "documentation", source="https://docs.example.org/widgetry/ledger/stamps-desk/")
        self.write(twin, "The Stamp Desk (formerly the Gate Office) writes the stamps.\n" + text)
        self.add_record(twin, "documentation", source="https://docs.example.org/widgetry/ledger/stamps-twin/",
                        same_as=rel)
        self.seal()
        self.assertEqual(self.codes()[0], set())

    def test_silent_search_passes_a_heading_below_level_3_or_inside_a_word(self):
        rel = "palantir/docs/widgetry/ledger/stamps.md"
        self.write(rel, "# Stamps\n\n#### Paint\n\n```text\n## Color\n```\n")
        self.add_record(rel, "documentation", source="https://docs.example.org/widgetry/ledger/stamps-desk/")
        self.put(cp.DECISIONS, [dict(d, search=["color", "paint", "field"]) if d["id"] == "crate-color" else d
                                for d in self.decisions()])
        self.seal()
        self.assertEqual(self.codes()[0], set())

    def test_refresh_keeps_the_replaced_copy_and_rebase_moves_its_routes(self):
        old = self.path(DOC).read_bytes()
        new = old.decode().replace("# Ledger overview\n\n", "# Ledger overview\n\nSince March a ledger also"
                                   " lists empty crates.\n\n", 1).encode()
        old_sha, new_sha = hashlib.sha256(old).hexdigest(), hashlib.sha256(new).hexdigest()
        self.path("new.md").write_bytes(new)
        self.assertEqual(self.tool("refresh.py", DOC, "new.md", "--date", "2026-03-02"),
                         (0, f"refresh: {DOC} {old_sha[:12]} -> {new_sha[:12]}\n"))
        kept = f"palantir/raw/superseded/docs/widgetry/ledger/overview@{old_sha[:12]}.md"
        self.assertEqual(self.path(kept).read_bytes(), old)
        self.assertEqual(self.path(DOC).read_bytes(), new)
        rec = self.record(DOC)
        self.assertEqual((rec["sha256"], rec["copied"], rec["former_sha"]), (new_sha, "2026-03-02", [old_sha]))
        self.assertEqual(self.record(kept)["class"], "raw")
        self.assertEqual(self.rows(cp.CHANGES), [{"path": DOC, "old_sha": old_sha, "new_sha": new_sha,
                                                  "date": "2026-03-02"}])
        got, _ = self.codes()
        self.assertEqual(got, {"quote_not_found", "basis_stale", "render_differs"})
        code, out = self.tool("rebase.py")
        self.assertEqual((code, out.splitlines()), (1, [
            "basis_stale@palantir/index/decisions.jsonl:1", "basis_stale@palantir/index/decisions.jsonl:2",
            "basis_stale@palantir/index/conflicts.jsonl:1", "rebase: 1 route rewritten, 3 listed"]))
        route = next(r for r in self.routes() if r["role"] == "decides" and r["path"] == DOC)
        self.assertEqual((route["lines"], route["basis"]), ([5, 6], [{"path": DOC, "sha256": new_sha}]))
        self.put(cp.CONFLICTS, [dict(c, values=[dict(v, lines=[6, 6]) if v["path"] == DOC else v
                                                for v in c["values"]]) for c in self.rows(cp.CONFLICTS)])
        self.seal()
        self.assertEqual(self.codes()[0], set())
        month = self.read("palantir/maps/changes/2026-03.md")
        self.assertIn(f"## Copies replaced in 2026-03\n\n- 2026-03-02 · {DOC} · {old_sha[:12]} replaced by"
                      f" {new_sha[:12]} · the replaced copy: {kept}\n", month)
        self.assertIn("- 2026-03: 0 announcements, 0 release-note entries, 0 marked, 1 copy replaced:"
                      " palantir/maps/changes/2026-03.md\n", self.read(cp.TRENDS))
        self.assertEqual(self.tool("refresh.py", DOC, "new.md", "--date", "2026-03-03"),
                         (0, f"refresh: {DOC} unchanged\n"))
        self.assertEqual(self.tool("rebase.py"), (0, "rebase: 0 routes rewritten, 0 listed\n"))

    def test_rebase_moves_a_quote_found_once_and_lists_one_found_twice(self):
        before = self.read(cp.ROUTES)
        self.assertEqual(self.tool("rebase.py"), (0, "rebase: 0 routes rewritten, 0 listed\n"))
        self.assertEqual(self.read(cp.ROUTES), before)
        text = self.read(DOC)
        self.write(DOC, text.replace("# Ledger overview\n", "# Ledger overview\nInserted.\n", 1))
        self.seal(basis=False)
        code, out = self.tool("rebase.py")
        self.assertEqual(out.splitlines()[-1], "rebase: 1 route rewritten, 3 listed")
        route = next(r for r in self.routes() if r["role"] == "decides" and r["path"] == DOC)
        self.assertEqual(route["lines"], [5, 5])
        self.fresh()
        self.write(DOC, "Moved.\n" + text + "Again: the key is chosen once and never reused for another crate.\n")
        self.seal(basis=False)
        code, out = self.tool("rebase.py")
        self.assertEqual(code, 1)
        self.assertIn("quote_not_found@palantir/index/routes.jsonl:2", out.splitlines())
        self.assertIn("basis_stale@palantir/index/routes.jsonl:2", out.splitlines())
        self.assertEqual(out.splitlines()[-1], "rebase: 0 routes rewritten, 5 listed")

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
        with self.subTest("a record of a rendered map"):
            self.fresh()
            self.add_record("palantir/maps/cells/why.md", "index", sha256=None)
            self.refused("record_invalid")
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
        self.seal()
        self.assertEqual(self.codes()[0], {"source_duplicate", "item_duplicate"})

    def test_source_shared_by_talks_is_refused(self):
        self.set_record(TALK1, source="https://video.example.org/1")
        self.set_record(TALK2, source="https://video.example.org/1")
        self.seal()
        self.assertEqual(self.codes()[0], {"source_duplicate", "item_duplicate"})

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
                    self.put(cp.CONFLICTS, [])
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
            self.put_routes([dict({k: v for k, v in r.items() if k != "basis"}, role="also")
                             if r["role"] == "decides" and r["path"] == DOC else r for r in self.routes()])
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
            self.put(cp.SOURCES_INDEX, self.rows(cp.SOURCES_INDEX) + [
                {"url": "https://www.example.org/blog/crate-keys-again/", "kind": "blog", "title": "Again",
                 "date_published": None, "path": blog}], key=lambda r: r["url"])
            self.refused("duplicate_body")

    # R57: API endpoint pages

    def test_api_json_inline(self):
        body = '## Content as served (endpoint)\n\n```json\n{\n  "type": "endpoint"\n}\n```\n'
        text = self.read(API)
        variants = (text.replace("Content as served (endpoint), as JSON:", body + "\nContent as served (endpoint), as JSON:"),
                    text.split("Content as served")[0] + body)
        for new in variants:
            with self.subTest(new):
                self.fresh()
                self.write(API, new)
                lines = self.refused("api_json_inline")
                self.assertEqual(lines, [f"api_json_inline@{API}:10"])

    def test_api_json_missing(self):
        raw = cp.api_json_path(API)
        self.assertEqual(raw, "palantir/raw/api-json/docs/widgetry/api/v2/get-crate.json")
        text = self.read(API)
        other = text.replace(raw, "palantir/raw/api-json/docs/widgetry/api/v2/other.json")
        for new, gone in ((text, True), (other, False), (text + "More text.\n", False),
                          (text.replace(", as JSON: ", ", as JSON:"), False)):
            with self.subTest(new=new, gone=gone):
                self.fresh()
                self.write(API, new)
                if gone:
                    self.path(raw).unlink()
                    self.put_manifest([r for r in self.manifest() if r["path"] != raw])
                lines = self.refused("api_json_missing")
                self.assertEqual(lines, [f"api_json_missing@{API}:10"])

    def test_hand_index(self):
        for rel in ("palantir/talks/GLOSSARY.md", "palantir/talks/notes.txt"):
            with self.subTest(rel):
                self.fresh()
                self.write(rel, "Hand-written.\n")
                self.add_record(rel, "index")
                lines = self.refused("hand_index")
                self.assertEqual(lines, [f"hand_index@{rel}"])

    # R49 to R52 and R56: basis, silence, conflicts, aliases and changes

    def test_basis_stale(self):
        with self.subTest("a copy changed"):
            self.write(DOC, self.read(DOC) + "A last line.\n")
            lines = self.refused("basis_stale", basis=False)
            self.assertEqual(lines, ["basis_stale@palantir/index/routes.jsonl:2",
                                     "basis_stale@palantir/index/decisions.jsonl:1",
                                     "basis_stale@palantir/index/decisions.jsonl:2",
                                     "basis_stale@palantir/index/conflicts.jsonl:1"])
        with self.subTest("a decision's basis without the copy of its route of role decides"):
            self.fresh()
            rules = next(d for d in self.decisions() if d["id"] == "rule-before-write")["basis"]
            self.put(cp.DECISIONS, [dict(d, basis=rules) if d["id"] == "crate-key" else d
                                    for d in self.decisions()])
            lines = self.refused("basis_stale", basis=False)
            self.assertEqual(lines, ["basis_stale@palantir/index/decisions.jsonl:2"])
        with self.subTest("an alias's basis of another sha"):
            self.fresh()
            self.put(cp.ALIASES, [dict(a, basis=[{"path": a["path"], "sha256": "1" * 64}])
                                  for a in self.rows(cp.ALIASES)])
            lines = self.refused("basis_stale", basis=False)
            self.assertEqual(lines, ["basis_stale@palantir/index/aliases.jsonl:1"])
        with self.subTest("a conflict's basis naming a path without a record"):
            self.fresh()
            self.put(cp.CONFLICTS, [dict(c, basis=c["basis"] + [{"path": "palantir/docs/none.md", "sha256": "1" * 64}])
                                    for c in self.rows(cp.CONFLICTS)])
            lines = self.refused("basis_stale", basis=False)
            self.assertEqual(lines, ["basis_stale@palantir/index/conflicts.jsonl:1"])
        with self.subTest("a card"):
            self.fresh()
            self.put(cp.CARDS, [{"card": "crate keys", "basis": [{"path": DOC, "sha256": "1" * 64}]}])
            self.add_record(cp.CARDS, "index")
            lines = self.refused("basis_stale")
            self.assertEqual(lines, ["basis_stale@palantir/index/cards.jsonl:1"])

    def test_silent_has_hits(self):
        for term in ("Fields", "ledger RULES", "details", "Get Crate"):
            with self.subTest(term):
                self.fresh()
                self.put(cp.DECISIONS, [dict(d, search=["color", term]) if d["id"] == "crate-color" else d
                                        for d in self.decisions()])
                lines = self.refused("silent_has_hits")
                self.assertEqual(lines, ["silent_has_hits@palantir/index/decisions.jsonl:1"])

    def test_alias_missing(self):
        rel = "palantir/docs/widgetry/ledger/stamps.md"
        for line in ("The Stamp Desk (formerly the Gate Office) writes the stamps.",
                     "The Gate Office was renamed to Stamp Desk in 2025.",
                     "The gate office is now called the Stamp Desk.",
                     "## Gate office renamed to Stamp desk",
                     "Stamp desks (previously known as *gate offices*) write the stamps.",
                     "We renamed the button from **Cancel** to **Undo**."):
            with self.subTest(line):
                self.fresh()
                self.write(rel, f"# Stamps\n\n{line}\n")
                self.add_record(rel, "documentation", source="https://docs.example.org/widgetry/ledger/stamps-desk/")
                lines = self.refused("alias_missing")
                self.assertEqual(lines, [f"alias_missing@{rel}:3"])

    def test_conflict_and_alias_records(self):
        def conflict(**value):
            return [dict(c, values=[dict(v, **value) if v["path"] == DOC else v for v in c["values"]])
                    for c in self.rows(cp.CONFLICTS)]

        variants = (
            ("lines_out_of_range", lambda: self.put(cp.CONFLICTS, conflict(lines=[8, 12]))),
            ("lines_too_long", lambda: self.put(cp.CONFLICTS, conflict(path=RULES, lines=[1, 82]))),
            ("date_invalid", lambda: self.put(cp.CONFLICTS, conflict(date="2026-13-01"))),
            ("class_differs", lambda: self.put(cp.CONFLICTS, conflict(**{"class": "writing"}))),
            ("route_class_refused", lambda: self.put(cp.CONFLICTS, conflict(path=RAW, lines=[1, 1],
                                                                            **{"class": "raw"}))),
            ("cell_unknown", lambda: self.put(cp.CONFLICTS, [dict(c, id="crate-key-name")
                                                              for c in self.rows(cp.CONFLICTS)])),
            ("unsorted", lambda: self.put(cp.CONFLICTS, self.rows(cp.CONFLICTS) * 2)),
            ("quote_not_found", lambda: self.put(cp.ALIASES, [dict(a, lines=[1, 4]) for a in self.rows(cp.ALIASES)])),
            ("route_class_refused", lambda: self.put(cp.ALIASES, [dict(a, path=TALK1) for a in self.rows(cp.ALIASES)])),
            ("same_as_routed", lambda: (self.write(RULES.replace("rules", "rules-again"), self.read(ANNOUNCE)),
                                        self.add_record(RULES.replace("rules", "rules-again"), "documentation",
                                                        source="https://docs.example.org/widgetry/ledger/again/",
                                                        same_as=ANNOUNCE),
                                        self.put(cp.ALIASES, [dict(a, path=RULES.replace("rules", "rules-again"))
                                                              for a in self.rows(cp.ALIASES)]))),
        )
        for code, make in variants:
            with self.subTest(code):
                self.fresh()
                make()
                lines = self.refused(code)
                self.assertTrue(all(line.startswith(f"{code}@palantir/index/") for line in lines), lines)

    def test_record_invalid_of_basis_silence_and_the_new_indexes(self):
        def without(rows, key, pick):
            return [{k: v for k, v in r.items() if k != key} if pick(r) else r for r in rows]

        variants = (
            ("a decision without basis", cp.DECISIONS, lambda: without(self.decisions(), "basis", lambda d: True)),
            ("a silent decision without search", cp.DECISIONS,
             lambda: without(self.decisions(), "search", lambda d: d["silent"] is not False)),
            ("a route of role decides without basis", cp.ROUTES,
             lambda: without(self.routes(), "basis", lambda r: r["role"] == "decides")),
            ("a route of role also with a basis", cp.ROUTES,
             lambda: [dict(r, basis=[{"path": r["path"], "sha256": "0" * 64}]) if r["role"] == "also" else r
                      for r in self.routes()]),
            ("a basis of no sha256", cp.DECISIONS,
             lambda: [dict(d, basis=[{"path": DOC, "sha256": "XYZ"}]) for d in self.decisions()]),
            ("an empty basis", cp.DECISIONS, lambda: [dict(d, basis=[]) for d in self.decisions()]),
            ("a basis naming a path twice", cp.DECISIONS, lambda: [dict(d, basis=d["basis"] * 2) for d in self.decisions()]),
            ("a conflict of one value", cp.CONFLICTS,
             lambda: [dict(c, values=c["values"][:1]) for c in self.rows(cp.CONFLICTS)]),
            ("a conflict without why", cp.CONFLICTS, lambda: without(self.rows(cp.CONFLICTS), "why", lambda c: True)),
            ("an alias of one name", cp.ALIASES, lambda: [dict(a, new="Crate  Key") for a in self.rows(cp.ALIASES)]),
            ("a change without a date", cp.CHANGES,
             lambda: [{"path": DOC, "old_sha": "1" * 64, "new_sha": "2" * 64}]),
            ("a card without basis", cp.CARDS, lambda: [{"card": "crate keys"}]),
        )
        for name, rel, rows in variants:
            with self.subTest(name):
                self.fresh()
                self.put(rel, rows())
                if rel in (cp.CHANGES, cp.CARDS):
                    self.add_record(rel, "index")
                self.seal(basis=False)
                got, lines = self.codes()
                self.assertTrue(any(line.startswith(f"record_invalid@{rel}:") for line in lines), lines)
        for path in (TALK1, RAW):
            with self.subTest(("former_sha", path)):
                self.fresh()
                self.set_record(path, former_sha=["1" * 64])
                self.seal()
                got, _ = self.codes()
                self.assertIn("record_invalid", got)

    def test_change_invalid(self):
        self.write(DOC, self.read(DOC))
        self.path("new.md").write_text(self.read(DOC) + "A last line.\n", encoding="utf-8")
        self.assertEqual(self.tool("refresh.py", DOC, "new.md", "--date", "2026-03-02")[0], 0)
        self.seal()
        self.assertEqual(self.codes()[0], set())
        sealed = {rel: self.path(rel).read_bytes() for rel in (cp.MANIFEST, cp.CHANGES)}
        with self.subTest("a former sha without its change"):
            self.put(cp.CHANGES, [])
            lines = self.refused("change_invalid")
            n = [r["path"] for r in self.manifest()].index(DOC) + 1
            self.assertEqual(lines, [f"change_invalid@{cp.MANIFEST}:{n}"])
        with self.subTest("a change to another sha"):
            for rel, data in sealed.items():
                self.path(rel).write_bytes(data)
            self.put(cp.CHANGES, [dict(c, new_sha="2" * 64) for c in self.rows(cp.CHANGES)])
            lines = self.refused("change_invalid")
            self.assertEqual(lines, [f"change_invalid@{cp.CHANGES}:1"])

    def test_change_kind_unknown(self):
        """R62: a change row's kind, where present, is publisher or rendition; a row without it is valid."""
        self.path("new.md").write_text(self.read(DOC) + "A last line.\n", encoding="utf-8")
        self.assertEqual(self.tool("refresh.py", DOC, "new.md", "--date", "2026-03-02")[0], 0)
        rows = self.rows(cp.CHANGES)
        self.assertNotIn("kind", rows[0])
        for kind in ("publisher", "rendition"):
            with self.subTest(kind):
                self.put(cp.CHANGES, [dict(c, kind=kind) for c in rows])
                self.seal()
                self.assertEqual(self.codes()[0], set())
        for kind in ("edited", None, ["publisher"]):
            with self.subTest(kind):
                self.put(cp.CHANGES, [dict(c, kind=kind) for c in rows])
                lines = self.refused("change_kind_unknown")
                self.assertEqual(lines, [f"change_kind_unknown@{cp.CHANGES}:1"])

    def test_superseded_missing(self):
        self.path("new.md").write_text(self.read(DOC) + "A last line.\n", encoding="utf-8")
        self.assertEqual(self.tool("refresh.py", DOC, "new.md", "--date", "2026-03-02")[0], 0)
        kept = next(r["path"] for r in self.manifest() if r["path"].startswith(cp.SUPERSEDED))
        self.path(kept).unlink()
        self.put_manifest([r for r in self.manifest() if r["path"] != kept])
        lines = self.refused("superseded_missing")
        self.assertEqual(lines, [f"superseded_missing@{cp.CHANGES}:1"])

    # R41 and R44: bounds and reach

    def test_size_exceeded(self):
        with self.subTest("a word longer than a line"):
            self.set_record(RULES, title="x" * (cp.LINE_MAX + 1))
            lines = self.refused("size_exceeded")
            self.assertEqual(len(lines), 1)
            self.assertRegex(lines[0], r"\Asize_exceeded@palantir/maps/docs/widgetry/ledger\.md:[0-9]+\Z")
        self.assertEqual(cp.exceeds(cp.INDEX, "a\n" + "b" * cp.LINE_MAX + "\n"), None)
        self.assertEqual(cp.exceeds(cp.INDEX, "a\n" + "b" * (cp.LINE_MAX + 1) + "\n"), 2)
        full = ("y" * 99 + "\n") * 409 + "y" * 59 + "\n"
        self.assertEqual(len(full.encode("utf-8")), cp.BOUND)
        self.assertEqual(cp.exceeds("palantir/maps/x.md", full), None)
        self.assertEqual(cp.exceeds("palantir/maps/x.md", full + "z"), 0)
        self.assertEqual(cp.exceeds(cp.START, "s\n" * cp.START_LINES), None)
        self.assertEqual(cp.exceeds(cp.START, "s\n" * (cp.START_LINES + 1)), 0)
        self.assertEqual(cp.exceeds(cp.TALKS_INDEX, "t" * (cp.BOUND + 1)), None)

    def test_orphan(self):
        rel = "palantir/writing/blog/uncatalogued.md"
        self.write(rel, "# A copy no catalog names\n")
        self.add_record(rel, "writing", source="https://www.example.org/blog/uncatalogued/")
        lines = self.refused("orphan")
        self.assertEqual(lines, [f"orphan@{rel}"])

    # R6: the rendering

    def test_render_differs(self):
        for rel in cp.RENDERED + ("palantir/maps/cells/why.md", "palantir/maps/docs/widgetry/ledger.md",
                                  "palantir/maps/changes/2026-01.md", "palantir/maps/sources/blog.md"):
            with self.subTest(rel):
                self.fresh()
                self.write(rel, self.path(rel).read_text(encoding="utf-8") + "by hand\n")
                lines = self.refused("render_differs", seal=False)
                self.assertEqual(lines, [f"render_differs@{rel}"])
        for rel in ("palantir/maps/cells/old.md", "palantir/maps/notes.txt"):
            with self.subTest(("a map no longer rendered", rel)):
                self.fresh()
                self.write(rel, "by hand\n")
                lines = self.refused("render_differs", seal=False)
                self.assertEqual(lines, [f"render_differs@{rel}"])
        with self.subTest("a map missing"):
            self.fresh()
            self.path("palantir/maps/talks/fair1.md").unlink()
            lines = self.refused("render_differs", seal=False)
            self.assertEqual(lines, ["render_differs@palantir/maps/talks/fair1.md"])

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
