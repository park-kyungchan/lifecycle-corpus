"""ci/check_anthropic.py on scratch copies of ci/fixtures/anthropic/valid (specs/anthropic.md).

Each test copies the invented fixture tree and the two programs (ci/check_anthropic.py and the engine
it loads, ci/check_palantir.py) into a scratch tree, makes one fault, seals the tree (every basis,
the renderings and the manifest's checksums made anew, so that only the fault remains) and runs the
program there.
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
FIXTURE = ROOT / "ci" / "fixtures" / "anthropic" / "valid"
_spec = importlib.util.spec_from_file_location("check_anthropic", ROOT / "ci" / "check_anthropic.py")
ca = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ca)
E = ca.E

NEWS = "anthropic/writing/news/widget-launch.md"
ENG = "anthropic/writing/engineering/crate-harness.md"
ACME = "anthropic/writing/resources/customer-stories/acme.md"
INTRO = "anthropic/writing/academy/intro.md"
RAW = "anthropic/raw/notes.txt"
START = "anthropic/START.md"
MANIFEST = "anthropic/index/manifest.jsonl"
SOURCES = "anthropic/index/sources.jsonl"
CONCEPTS = "anthropic/index/concepts.json"
DECISIONS = "anthropic/index/decisions.jsonl"
ROUTES = "anthropic/index/routes.jsonl"
MAPS = "anthropic/maps/"
REFUSAL = re.compile(r"[a-z_]+@[^\s:]+(:[0-9]+)?\Z")
SUMMARY = re.compile(r"anthropic: ([0-9]+) files, ([0-9]+) routes, ([0-9]+) errors\Z")


def sha(data):
    return hashlib.sha256(data).hexdigest()


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = pathlib.Path(tmp.name)
        shutil.copytree(FIXTURE, self.root, dirs_exist_ok=True)
        (self.root / "ci").mkdir()
        for name in ("check_palantir.py", "check_anthropic.py"):
            shutil.copy2(ROOT / "ci" / name, self.root / "ci" / name)

    # -- the tree

    def path(self, rel):
        return self.root / rel

    def write(self, rel, text):
        self.path(rel).parent.mkdir(parents=True, exist_ok=True)
        self.path(rel).write_bytes(text.encode("utf-8"))

    def read(self, rel):
        return self.path(rel).read_text(encoding="utf-8")

    def rows(self, rel):
        out = []
        for line in self.read(rel).splitlines():
            try:
                out.append(json.loads(line))
            except ValueError:
                out.append(line)
        return out

    def put(self, rel, rows, key=None):
        if key is not None:
            rows = sorted(rows, key=key)
        self.write(rel, "".join((r if isinstance(r, str) else json.dumps(r, ensure_ascii=False)) + "\n"
                                for r in rows))

    def put_manifest(self, rows):
        self.put(MANIFEST, rows, key=lambda r: r["path"])

    def set_record(self, path, **fields):
        self.put_manifest([dict(r, **fields) if r["path"] == path else r for r in self.rows(MANIFEST)])

    def add_record(self, path, cls, **fields):
        rec = {"path": path, "sha256": "0" * 64, "class": cls, "source": None, "copied": None, "title": None,
               "former": []}
        rec.update(fields)
        self.put_manifest(self.rows(MANIFEST) + [rec])

    def drop_record(self, path):
        self.put_manifest([r for r in self.rows(MANIFEST) if r["path"] != path])

    def add_copy(self, rel, body, title="An invented post", **fields):
        self.write(rel, f'---\ntitle: "{title}"\nurl: https://news.example.org/{rel}\nkind: news\n---\n\n{body}')
        self.add_record(rel, "writing", source=f"https://news.example.org/{rel}", copied="2026-03-01",
                        title=title, **fields)

    def edit_rows(self, rel, change):
        rows = self.rows(rel)
        change(rows)
        self.put(rel, rows)

    def seal(self, basis=True):
        """Every basis (unless basis is false), the renderings and the manifest's checksums anew."""
        def fresh(paths):
            return [{"path": p, "sha256": sha(self.path(p).read_bytes()) if self.path(p).is_file() else "0" * 64}
                    for p in dict.fromkeys(paths)]
        if basis:
            rests = {}
            routes = self.rows(ROUTES)
            for r in routes:
                if isinstance(r, dict) and r.get("role") == "decides" and isinstance(r.get("path"), str):
                    r["basis"] = fresh([r["path"]])
                    rests.setdefault(r.get("decision"), []).append(r["path"])
            self.put(ROUTES, routes)
            decisions = self.rows(DECISIONS)
            for d in decisions:
                if isinstance(d, dict) and isinstance(d.get("basis"), list):
                    d["basis"] = fresh([b["path"] for b in d["basis"]] + rests.get(d.get("id"), []))
            self.put(DECISIONS, decisions)
        # the manifest's checksums, then the renderings, then the manifest again (a rendering is not in it)
        for _ in range(2):
            out = []
            for rec in self.rows(MANIFEST):
                if isinstance(rec, dict) and isinstance(rec.get("sha256"), str) and self.path(rec["path"]).is_file():
                    rec["sha256"] = sha(self.path(rec["path"]).read_bytes())
                out.append(rec)
            self.put(MANIFEST, out)
            E.use(ca.ANTHROPIC)
            s = E.check(self.root, rendering=True)
            texts = E.render(s)
            for rel, text in texts.items():
                self.write(rel, text)
            for p in sorted(self.path(MAPS).rglob("*")):
                if p.is_file() and p.relative_to(self.root).as_posix() not in texts:
                    p.unlink()

    # -- the program

    def run_program(self, *args):
        r = subprocess.run([sys.executable, "-I", "-B", "ci/check_anthropic.py", *args], cwd=self.root,
                           capture_output=True, text=True)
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

    def refused(self, *codes, seal=True, basis=True):
        if seal:
            self.seal(basis)
        got, lines = self.codes()
        self.assertEqual(got, set(codes), "\n".join(lines))
        return lines


class Program(Base):
    def test_valid_fixture_passes(self):
        got, lines = self.codes()
        self.assertEqual(got, set(), lines)
        code, out, _ = self.run_program()
        self.assertRegex(out.strip().splitlines()[-1], r"^anthropic: [0-9]+ files, 3 routes, 0 errors$")

    def test_sealed_fixture_is_unchanged(self):
        before = {p.relative_to(self.root).as_posix(): p.read_bytes() for p in self.root.rglob("*")
                  if p.is_file() and "ci" != p.relative_to(self.root).parts[0]}
        self.seal()
        after = {p.relative_to(self.root).as_posix(): p.read_bytes() for p in self.root.rglob("*")
                 if p.is_file() and "ci" != p.relative_to(self.root).parts[0]}
        self.assertEqual(before, after)

    def test_no_root(self):
        self.path(MANIFEST).unlink()
        code, out, _ = self.run_program()
        self.assertEqual((code, out.strip()), (0, "anthropic: no root"))
        code, out, _ = self.run_program("--render")
        self.assertEqual((code, out.strip()), (0, "anthropic: no root"))
        code, _, _ = self.run_program("--former", "docs/anthropic/09-intro.md")
        self.assertEqual(code, 1)

    def test_former_resolves_to_the_present_path(self):
        code, out, _ = self.run_program("--former", "docs/anthropic/09-intro.md")
        self.assertEqual((code, out.strip()), (0, INTRO))
        code, out, _ = self.run_program("--former", NEWS)
        self.assertEqual((code, out.strip()), (0, NEWS))
        code, _, err = self.run_program("--former", "docs/anthropic/99-never.md")
        self.assertEqual(code, 1)
        self.assertIn("anthropic: no file had", err)

    def test_usage(self):
        code, _, err = self.run_program("--nonsense")
        self.assertEqual(code, 2)
        self.assertIn("ci/check_anthropic.py --render", err)

    def test_render_writes_start_maps_and_their_sums(self):
        self.write("SHA256SUMS", f"{'0' * 64}  {START}\n{'0' * 64}  {MAPS}writing/gone.md\n")
        self.write(MAPS + "writing/gone.md", "an old map\n")
        self.path(START).unlink()
        code, out, _ = self.run_program("--render")
        self.assertEqual(code, 0, out)
        self.assertFalse(self.path(MAPS + "writing/gone.md").exists())
        sums = self.read("SHA256SUMS")
        self.assertIn(f"{sha(self.path(START).read_bytes())}  {START}\n", sums)
        self.assertIn(f"  {MAPS}writing/news.md\n", sums)
        self.assertNotIn("gone.md", sums)

    def test_render_refuses_to_write_on_an_error(self):
        self.path(START).unlink()
        self.edit_rows(DECISIONS, lambda rows: rows[0].update(cell="nowhere"))
        code, out, _ = self.run_program("--render")
        self.assertEqual(code, 1)
        self.assertIn("cell_unknown@", out)
        self.assertFalse(self.path(START).exists())


class Rendering(Base):
    def test_rendered_files_say_so_on_their_first_line(self):
        E.use(ca.ANTHROPIC)
        texts = E.render(E.check(self.root))
        self.assertIn(START, texts)
        for rel, text in texts.items():
            if rel == E.ITEMS:
                continue
            self.assertTrue(text.startswith("Rendered by \x60python3 -I -B ci/check_anthropic.py --render\x60 from "), rel)

    def test_start_says_the_answer_order_the_rules_the_search_and_the_tables(self):
        text = self.read(START)
        lines = text.splitlines()
        self.assertLessEqual(len(lines), 150)
        for needle in ("## Answer in this order", "## How to answer", "## Search", "## Cells", "## Known conflicts",
                       "## Writing by kind", "## Newest months", "## Counts", "## Silent decisions",
                       "python3 -I -B tools/find.py --root anthropic", "official/claude-code/llms.txt",
                       "official/claude-api/llms.txt", "Prefer the newest dated post", "undated",
                       "| \x60runtime\x60 | Cell runtime | 1 | 2 | anthropic/maps/cells/runtime.md |",
                       "| news (\x60writing/news/\x60) | 1 | 1 | 2026-02-10 | anthropic/maps/writing/news.md |"
                       " anthropic/maps/sources/news.md |",
                       "- 2026-02: 1 copy: news 1: anthropic/maps/writing/news/2026-02.md",
                       "- \x60models.zebra-mode\x60 (\x60models\x60): Does Widget Seven have a zebra mode?"):
            self.assertIn(needle, text)
        cells = [ln.split("|")[1].strip() for ln in lines if ln.startswith("| \x60")]
        self.assertEqual(cells, ["\x60runtime\x60", "\x60api\x60", "\x60agents\x60", "\x60models\x60", "\x60operations\x60"])

    def test_writing_maps_by_kind_and_month_with_headings_and_dates(self):
        news = self.read(MAPS + "writing/news.md")
        self.assertIn("- 2026-02: 1 copy: anthropic/maps/writing/news/2026-02.md", news)
        month = self.read(MAPS + "writing/news/2026-02.md")
        self.assertIn(f"- {NEWS} · Introducing Widget Seven · published 2026-02-10 · copied 2026-03-01 · 20 lines", month)
        self.assertIn("  - 14 Pricing · 18 Availability", month)
        story = self.read(MAPS + "writing/resources/customer-stories/undated.md")
        self.assertIn(f"- {ACME} · Acme keeps crates with Widget · undated · copied 2026-03-01", story)
        academy = self.read(MAPS + "writing/academy/undated.md")
        self.assertIn("copy date not recorded", academy)
        eng = self.read(MAPS + "writing/engineering/2026-01.md")
        self.assertIn("  - 12 Why runs stop early · 16 › The progress file · 20 What we measured", eng)

    def test_months_newest_first_and_undated_last(self):
        self.add_copy("anthropic/writing/news/older.md", "# Older\n\nAn older invented post.\n", title="Older")
        self.add_copy("anthropic/writing/news/newer.md", "# Newer\n\nA newer invented post.\n", title="Newer")
        self.edit_rows(SOURCES, lambda rows: rows.extend([
            {"url": "https://news.example.org/anthropic/writing/news/older.md", "kind": "news", "title": "Older",
             "date_published": "2025-11-30", "path": "anthropic/writing/news/older.md"},
            {"url": "https://news.example.org/anthropic/writing/news/newer.md", "kind": "news", "title": "Newer",
             "date_published": "2026-03-02", "path": "anthropic/writing/news/newer.md"}]))
        self.put(SOURCES, self.rows(SOURCES), key=lambda r: r["url"])
        self.add_copy("anthropic/writing/news/nodate.md", "# No date\n\nAn undated invented post.\n", title="No date")
        self.refused()
        months = [ln.split(":")[0][2:] for ln in self.read(MAPS + "writing/news.md").splitlines() if ln.startswith("- ")]
        self.assertEqual(months, ["2026-03", "2026-02", "2025-11", "undated"])

    def test_cell_map_names_the_kind_and_the_dates_of_each_route(self):
        text = self.read(MAPS + "cells/api.md")
        self.assertIn(f"- decides: {NEWS}:16-16 · Anthropic writing: news, published 2026-02-10, copied 2026-03-01"
                      " · § Pricing", text)

    def test_cell_map_lists_the_routes_of_a_role_newest_first(self):
        routes = self.rows(ROUTES) + [{"decision": "api.batch-price", "role": "decides", "path": ENG,
                                       "lines": [20, 22], "quote": "finished twice as often as runs without one",
                                       "basis": [{"path": ENG, "sha256": "0" * 64}]}]
        self.put(ROUTES, routes, key=lambda r: (r["decision"], r["path"], r["lines"]))
        self.refused()
        text = self.read(MAPS + "cells/api.md")
        a = text.index(f"- decides: {NEWS}:16-16 · Anthropic writing: news, published 2026-02-10")
        b = text.index(f"- decides: {ENG}:20-22 · Anthropic writing: engineering post, published 2026-01-15")
        self.assertLess(a, b)

    def test_sources_maps_list_every_publication_newest_first(self):
        text = self.read(MAPS + "sources/news.md")
        self.assertIn("# Publications: news", text)
        a = text.index("2026-02-10 · Introducing Widget Seven")
        b = text.index("2025-12-01 · A post not copied · not copied")
        self.assertLess(a, b)

    def test_conflicts_and_aliases_are_read_as_in_palantir(self):
        self.write("anthropic/index/conflicts.jsonl", json.dumps({
            "id": "api.crate-price", "fact": "The price of a crate",
            "values": [{"value": "three tokens", "path": NEWS, "lines": [16, 16], "date": "2026-02-10", "class": "writing"},
                       {"value": "twice as often", "path": ENG, "lines": [20, 22], "date": "2026-01-15", "class": "writing"}],
            "current": "three tokens", "why": "The later dated post.",
            "basis": [{"path": NEWS, "sha256": "0" * 64}, {"path": ENG, "sha256": "0" * 64}]}) + "\n")
        self.add_record("anthropic/index/conflicts.jsonl", "index")
        c = self.rows("anthropic/index/conflicts.jsonl")
        c[0]["basis"] = [{"path": p, "sha256": sha(self.path(p).read_bytes())} for p in (NEWS, ENG)]
        self.put("anthropic/index/conflicts.jsonl", c)
        self.refused()
        self.assertIn("| The price of a crate | three tokens | anthropic/maps/cells/api.md |", self.read(START))
        self.assertIn("## Conflict \x60api.crate-price\x60: The price of a crate", self.read(MAPS + "cells/api.md"))

    def test_change_kind_is_read_as_in_palantir(self):
        """R6 (specs/palantir.md R56, R62): a change row of anthropic/ may hold kind, publisher or rendition;
        another kind is refused change_kind_unknown."""
        spec = importlib.util.spec_from_file_location("refresh_tool_for_check_anthropic", ROOT / "tools" / "refresh.py")
        tool = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(tool)
        tool.refresh(self.root, NEWS, self.path(NEWS).read_bytes() + b"A last line.\n", "2026-03-02", root="anthropic")
        changes = "anthropic/index/changes.jsonl"
        rows = self.rows(changes)
        self.assertEqual(set(rows[0]), {"path", "old_sha", "new_sha", "date"})
        self.refused()
        for kind in ("publisher", "rendition"):
            with self.subTest(kind):
                self.put(changes, [dict(c, kind=kind) for c in rows])
                self.refused()
        self.put(changes, [dict(c, kind="edited") for c in rows])
        self.assertEqual(self.refused("change_kind_unknown"), [f"change_kind_unknown@{changes}:1"])


class Refusals(Base):
    # -- the tree

    def test_place_unknown(self):
        self.write("anthropic/docs/widgetry/page.md", "# A page\n")
        self.add_record("anthropic/docs/widgetry/page.md", "documentation")
        self.write("anthropic/talks/fair/one.md", "# A talk\n")
        self.add_record("anthropic/talks/fair/one.md", "talk")
        lines = self.refused("place_unknown")
        self.assertEqual(len(lines), 2)

    def test_foreign_path(self):
        text = self.read(ACME).replace("route: direct\n", "route: direct\nraw_html: /home/someone/acme.html\n")
        self.write(ACME, text)
        self.refused("foreign_path")

    # -- the records

    def test_record_invalid(self):
        self.write(DECISIONS, self.read(DECISIONS) + "not a record\n")
        self.refused("record_invalid")

    def test_unsorted(self):
        rows = self.rows(SOURCES)
        rows[0], rows[1] = rows[1], rows[0]
        self.put(SOURCES, rows)
        self.refused("unsorted")

    def test_index_file_missing(self):
        self.path(SOURCES).unlink()
        self.drop_record(SOURCES)
        self.refused("index_file_missing")

    def test_index_directory(self):
        self.write("anthropic/index/more/x.json", "{}\n")
        self.add_record("anthropic/index/more/x.json", "index")
        self.refused("index_directory", "index_file_unknown")

    def test_index_file_unknown(self):
        self.write("anthropic/index/pages.jsonl", "")
        self.add_record("anthropic/index/pages.jsonl", "index")
        self.refused("index_file_unknown")

    # -- the manifest

    def test_manifest_record_missing(self):
        self.drop_record(RAW)
        self.refused("manifest_record_missing")

    def test_manifest_file_missing(self):
        self.add_record("anthropic/raw/gone.txt", "raw")
        self.refused("manifest_file_missing")

    def test_sha256_invalid(self):
        self.set_record(START, sha256="0" * 64)
        self.refused("sha256_invalid")

    def test_checksum_differs(self):
        self.seal()
        self.write(RAW, "changed\n")
        self.refused("checksum_differs", seal=False)

    def test_class_differs(self):
        self.set_record(RAW, **{"class": "writing"})
        self.refused("class_differs")

    def test_source_duplicate(self):
        self.add_copy("anthropic/writing/news/again.md", "# Again\n\nAnother invented body.\n")
        self.set_record("anthropic/writing/news/again.md", source="https://news.example.org/news/widget-launch")
        self.refused("source_duplicate", "item_duplicate")

    def test_former_duplicate(self):
        self.set_record(ACME, former=["docs/anthropic/09-intro.md"])
        self.refused("former_duplicate")

    def test_former_exists(self):
        self.write("docs/anthropic/09-intro.md", "still here\n")
        self.refused("former_exists")

    def test_date_invalid(self):
        self.set_record(ACME, copied="2026-02-30")
        self.refused("date_invalid")

    # -- the sources and the cells

    def test_source_kind_unknown(self):
        self.edit_rows(SOURCES, lambda rows: rows[0].update(kind="podcast"))
        self.refused("source_kind_unknown")

    def test_source_path_invalid(self):
        self.edit_rows(SOURCES, lambda rows: rows[0].update(path=RAW))
        self.refused("source_path_invalid")

    def test_concepts_invalid(self):
        cells = json.loads(self.read(CONCEPTS))
        self.write(CONCEPTS, json.dumps([c for c in cells if c["id"] != "agents"]) + "\n")
        self.refused("concepts_invalid")

    # -- the decisions and the routes

    def test_cell_unknown(self):
        self.edit_rows(DECISIONS, lambda rows: rows[0].update(cell="nowhere"))
        self.refused("cell_unknown")

    def test_decision_duplicate(self):
        rows = self.rows(DECISIONS)
        self.put(DECISIONS, rows[:1] + [dict(rows[0])] + rows[1:])
        self.refused("decision_duplicate")

    def test_question_too_long(self):
        self.edit_rows(DECISIONS, lambda rows: rows[0].update(question="Why " + "crate " * 40 + "?"))
        self.refused("question_too_long")

    def test_decision_undecided(self):
        self.put(ROUTES, [r for r in self.rows(ROUTES) if r["decision"] != "api.batch-price"])
        self.refused("decision_undecided")

    def test_decides_on_writing_decides(self):
        """A route of role decides on a copy of class writing decides its decision (R25 of palantir/
        reads documentation; anthropic/ has none)."""
        got, lines = self.codes()
        self.assertEqual(got, set(), lines)

    def test_silent_decided(self):
        rows = self.rows(ROUTES) + [{"decision": "models.zebra-mode", "role": "decides", "path": NEWS,
                                     "lines": [16, 16], "quote": "the batch lane halves the price of every crate",
                                     "basis": [{"path": NEWS, "sha256": "0" * 64}]}]
        self.put(ROUTES, rows, key=lambda r: (r["decision"], r["path"], r["lines"]))
        self.refused("silent_decided")

    def test_route_decision_unknown(self):
        self.edit_rows(ROUTES, lambda rows: rows[0].update(decision="api.aaa"))
        self.refused("route_decision_unknown", "decision_undecided")

    def also(self, **fields):
        rows = self.rows(ROUTES)
        for r in rows:
            if r["role"] == "also":
                r.update(fields)
        self.put(ROUTES, rows, key=lambda r: (r["decision"], r["path"], r["lines"]))

    def test_role_unknown(self):
        self.also(role="maybe")
        self.refused("role_unknown")

    def test_role_requires_talk(self):
        self.also(role="said", event="fair", date=None, confirms="not_documented")
        self.refused("role_requires_talk")

    def test_route_path_unknown(self):
        self.also(path="anthropic/writing/engineering/crate-harness-gone.md")
        self.refused("route_path_unknown")

    def test_route_class_refused(self):
        self.also(path=RAW, lines=[1, 1])
        self.refused("route_class_refused")

    def test_lines_too_long(self):
        body = "# Long\n\n" + "".join(f"Line {i} of an invented long post about crates and keepers.\n" for i in range(120))
        self.add_copy("anthropic/writing/engineering/long.md", body)
        self.also(path="anthropic/writing/engineering/long.md", lines=[10, 100],
                  quote="Line 5 of an invented long post about crates")
        self.refused("lines_too_long")

    def test_lines_out_of_range(self):
        self.also(lines=[30, 31])
        self.refused("lines_out_of_range")

    def test_quote_length(self):
        self.also(quote="too short")
        self.refused("quote_length")

    def test_quote_not_found(self):
        self.also(quote="these six words are not there")
        self.refused("quote_not_found")

    def test_same_as_routed(self):
        twin = "anthropic/writing/engineering/crate-harness-twin.md"
        self.write(twin, self.read(ENG))
        self.add_record(twin, "writing", source="https://news.example.org/engineering/crate-harness-twin",
                        copied="2026-03-01", title="A harness for long crate runs", same_as=ENG)
        self.also(path=twin)
        self.refused("same_as_routed")

    def test_basis_stale(self):
        self.edit_rows(DECISIONS, lambda rows: rows[0].update(basis=[{"path": NEWS, "sha256": "1" * 64}]))
        self.refused("basis_stale", basis=False)

    def test_duplicate_body(self):
        twin = "anthropic/writing/news/widget-launch-twin.md"
        self.write(twin, self.read(NEWS))
        self.add_record(twin, "writing", source="https://news.example.org/news/widget-launch-twin",
                        copied="2026-03-01", title="Introducing Widget Seven")
        self.refused("duplicate_body")

    def test_silent_has_hits(self):
        self.write(ACME, self.read(ACME).replace("## The challenge", "## The zebra mode challenge"))
        self.refused("silent_has_hits")

    # -- the rendering

    def test_render_differs(self):
        self.seal()
        self.write(START, self.read(START) + "a hand edit\n")
        self.refused("render_differs", seal=False)

    def test_size_exceeded(self):
        self.add_copy("anthropic/writing/news/wide.md", "# Wide\n\nA wide invented post.\n", title="W" * 450)
        self.refused("size_exceeded")

    def test_orphan(self):
        self.add_copy("anthropic/writing/podcasts/episode.md", "# Episode\n\nAn invented episode.\n")
        self.refused("orphan")


if __name__ == "__main__":
    unittest.main()
