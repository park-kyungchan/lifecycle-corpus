"""tools/pages.py on invented pages, with a fake program in place of Scrapling; no network."""
import hashlib
import json
import pathlib
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOOL = ROOT / "tools" / "pages.py"
FIXTURES = ROOT / "ci" / "fixtures" / "pages"
SITE = FIXTURES / "site"
BASE = "https://www.palantir.com/docs/"

FAKE = """#!{python}
import pathlib, sys
site = pathlib.Path({site!r})
log = pathlib.Path({log!r})
args = sys.argv[1:]
with log.open("a") as f:
    f.write(" ".join(args) + "\\n")
if len(args) != 6 or args[:2] != ["extract", "get"] or args[4:] != ["--timeout", "40"]:
    sys.exit(64)
url, out = args[2], args[3]
prefix = {base!r}
path = url[len(prefix):].rstrip("/")
if path == "widgetry/ledger/crash":
    pathlib.Path(out).write_text("partial")
    sys.exit(3)
if path == "widgetry/ledger/blank":
    pathlib.Path(out).write_text("")
    sys.exit(0)
if path == "widgetry/ledger/nofile":
    sys.exit(0)
src = site / (path + ".html")
if not src.is_file():
    sys.exit(1)
pathlib.Path(out).write_bytes(src.read_bytes())
"""


def pages(*args):
    return subprocess.run([sys.executable, "-I", "-B", str(TOOL), *args],
                          capture_output=True, text=True)


def front(title, slug, date, note=None):
    note = note or "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
    rows = [("title", title), ("source_url", "https://www.palantir.com/docs" + slug),
            ("publisher", "Palantir (Foundry documentation)"),
            ("date_published", "not shown on the page"), ("date_copied", date), ("note", note)]
    return "---\n" + "".join(f"{k}: {json.dumps(v, ensure_ascii=False)}\n" for k, v in rows) + "---\n"


OVERVIEW_MD = ("# Ledger overview\n\nA widget ledger keeps <b>entries</b> & \"totals\".\n\n"
               "Caf\u00e9 tally: 3 \u2713\r\nNo final newline")
RULES_MD = "# Ledger rules\n\nEvery entry has an owner.\n"


class Scratch(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = pathlib.Path(tmp.name)
        self.fake = self.tmp / "tools" / "fake-scrapling"
        self.log = self.tmp / "fake.log"
        self.fake.parent.mkdir()
        self.fake.write_text(FAKE.format(python=sys.executable, site=str(SITE), log=str(self.log),
                                         base=BASE), encoding="utf-8")
        self.fake.chmod(self.fake.stat().st_mode | stat.S_IXUSR)

    def raw_from_site(self, *names):
        raw = self.tmp / "raw"
        for n in names:
            dst = raw / "palantir" / "raw" / "pages" / "widgetry" / "ledger" / n
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(SITE / "widgetry" / "ledger" / n, dst)
        return raw

    def tree(self, root):
        return {p.relative_to(root).as_posix(): p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}


class FetchTest(Scratch):
    def test_fetch_records_each_url_and_goes_on_after_a_failure(self):
        urls = self.tmp / "urls.txt"
        names = ["overview", "crash", "missing", "blank", "nofile", "rules"]
        urls.write_text("".join(f"{BASE}widgetry/ledger/{n}/\n\n" if n != "rules"
                                else f"{BASE}widgetry/ledger/rules\n" for n in names), encoding="utf-8")
        out = self.tmp / "out"
        r = pages("fetch", "--urls", str(urls), "--out", str(out), "--scrapling", str(self.fake),
                  "--pause", "0")
        self.assertEqual(r.returncode, 0, r.stderr)
        records = [json.loads(line) for line in (out / "fetch.jsonl").read_text().splitlines()]
        self.assertEqual([x["state"] for x in records],
                         ["ok", "failed", "failed", "failed", "failed", "ok"])
        for x in records:
            self.assertEqual(set(x), {"url", "state", "bytes", "sha256", "fetched_at"})
            self.assertRegex(x["fetched_at"], r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ$")
        first = (SITE / "widgetry/ledger/overview.html").read_bytes()
        self.assertEqual(records[0]["bytes"], len(first))
        self.assertEqual(records[0]["sha256"], hashlib.sha256(first).hexdigest())
        self.assertEqual(records[0]["url"], f"{BASE}widgetry/ledger/overview/")
        self.assertEqual(records[5]["url"], f"{BASE}widgetry/ledger/rules")
        self.assertEqual(records[2]["bytes"], None)
        self.assertEqual(records[2]["sha256"], None)
        self.assertEqual(records[4]["bytes"], None)
        self.assertEqual(records[3]["state"], "failed")
        pages_dir = out / "palantir" / "raw" / "pages" / "widgetry" / "ledger"
        self.assertEqual((pages_dir / "overview.html").read_bytes(), first)
        self.assertEqual((pages_dir / "rules.html").read_bytes(),
                         (SITE / "widgetry/ledger/rules.html").read_bytes())
        calls = self.log.read_text().splitlines()
        self.assertEqual(calls[0], f"extract get {BASE}widgetry/ledger/overview/ "
                                   f"{pages_dir / 'overview.html'} --timeout 40")
        self.assertEqual(len(calls), 6)

    def test_fetch_appends_and_refuses_urls_outside_the_docs(self):
        urls = self.tmp / "urls.txt"
        urls.write_text("https://www.palantir.com/docs/../x/\nhttps://example.test/other/\n"
                        f"{BASE}widgetry/ledger/rules/\n", encoding="utf-8")
        out = self.tmp / "out"
        for _ in range(2):
            r = pages("fetch", "--urls", str(urls), "--out", str(out), "--scrapling", str(self.fake),
                      "--pause", "0")
            self.assertEqual(r.returncode, 0, r.stderr)
        states = [json.loads(x)["state"] for x in (out / "fetch.jsonl").read_text().splitlines()]
        self.assertEqual(states, ["failed", "failed", "ok"] * 2)
        self.assertEqual(len(self.log.read_text().splitlines()), 2)
        self.assertFalse((self.tmp / "x.html").exists())

    def test_fetch_with_a_program_that_does_not_exist_fails_each_url(self):
        urls = self.tmp / "urls.txt"
        urls.write_text(f"{BASE}widgetry/ledger/rules/\n", encoding="utf-8")
        out = self.tmp / "out"
        r = pages("fetch", "--urls", str(urls), "--out", str(out), "--scrapling",
                  str(self.tmp / "absent"), "--pause", "0")
        self.assertEqual(r.returncode, 0, r.stderr)
        record = json.loads((out / "fetch.jsonl").read_text())
        self.assertEqual((record["state"], record["bytes"], record["sha256"]), ("failed", None, None))


class ExtractTest(Scratch):
    def test_extract_writes_the_copy_with_the_markdown_unchanged(self):
        raw = self.raw_from_site("overview.html", "rules.html")
        out = self.tmp / "out"
        r = pages("extract", "--raw", str(raw), "--out", str(out), "--date", "2026-11-27")
        self.assertEqual((r.returncode, r.stdout), (0, ""), r.stderr)
        docs = out / "palantir" / "docs" / "widgetry" / "ledger"
        self.assertEqual((docs / "overview.md").read_bytes(),
                         (front("Ledger overview", "/widgetry/ledger/overview/", "2026-11-27")
                          + OVERVIEW_MD).encode("utf-8"))
        self.assertEqual((docs / "rules.md").read_bytes(),
                         (front('Ledger "rules"', "/widgetry/ledger/rules/", "2026-11-27")
                          + RULES_MD).encode("utf-8"))

    def test_extract_leaves_an_existing_copy_and_says_so(self):
        raw = self.raw_from_site("overview.html", "rules.html")
        out = self.tmp / "out"
        existing = out / "palantir" / "docs" / "widgetry" / "ledger" / "rules.md"
        existing.parent.mkdir(parents=True)
        existing.write_bytes(b"made by hand\r\n")
        r = pages("extract", "--raw", str(raw), "--out", str(out), "--date", "2026-11-27")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, "exists palantir/docs/widgetry/ledger/rules.md\n")
        self.assertEqual(existing.read_bytes(), b"made by hand\r\n")
        self.assertTrue((existing.parent / "overview.md").is_file())

    def test_extract_twice_changes_nothing(self):
        raw = self.raw_from_site("overview.html", "rules.html")
        out = self.tmp / "out"
        pages("extract", "--raw", str(raw), "--out", str(out), "--date", "2026-11-27")
        before = self.tree(out)
        r = pages("extract", "--raw", str(raw), "--out", str(out), "--date", "2026-12-01")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(sorted(r.stdout.splitlines()),
                         ["exists palantir/docs/widgetry/ledger/overview.md",
                          "exists palantir/docs/widgetry/ledger/rules.md"])
        self.assertEqual(self.tree(out), before)

    def test_extract_writes_at_the_slug_when_it_differs_from_the_page_path(self):
        raw = self.raw_from_site("moved.html")
        out = self.tmp / "out"
        r = pages("extract", "--raw", str(raw), "--out", str(out), "--date", "2026-11-27")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, "slug_differs palantir/raw/pages/widgetry/ledger/moved.html "
                                   "/widgetry/ledger/relocated/\n")
        copy = out / "palantir" / "docs" / "widgetry" / "ledger" / "relocated.md"
        self.assertEqual(copy.read_bytes(),
                         (front("Moved page", "/widgetry/ledger/relocated/", "2026-11-27")
                          + "# Moved page\n\nThis page now lives elsewhere.\n").encode("utf-8"))
        self.assertEqual(self.tree(out).keys(), {"palantir/docs/widgetry/ledger/relocated.md"})

    def test_extract_gives_no_copy_for_a_page_without_markdown(self):
        raw = self.raw_from_site("empty.html", "plain.html", "rules.html")
        bad = raw / "palantir" / "raw" / "pages" / "widgetry" / "ledger" / "bytes.html"
        bad.write_bytes(b"\xff\xfe not utf-8")
        out = self.tmp / "out"
        r = pages("extract", "--raw", str(raw), "--out", str(out), "--date", "2026-11-27")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(sorted(r.stdout.splitlines()),
                         [f"no_markdown palantir/raw/pages/widgetry/ledger/{n}.html"
                          for n in ("bytes", "empty", "plain")])
        self.assertEqual(self.tree(out).keys(), {"palantir/docs/widgetry/ledger/rules.md"})

    def test_extract_refuses_a_slug_that_leaves_the_tree(self):
        raw = self.raw_from_site("rules.html")
        page = raw / "palantir" / "raw" / "pages" / "widgetry" / "ledger" / "rules.html"
        page.write_text(page.read_text().replace("/widgetry/ledger/rules/", "/../../escape/"))
        out = self.tmp / "out"
        r = pages("extract", "--raw", str(raw), "--out", str(out), "--date", "2026-11-27")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue(r.stdout.startswith("no_markdown "))
        self.assertEqual(self.tree(out), {})

    def test_extract_needs_a_date(self):
        raw = self.raw_from_site("rules.html")
        self.assertNotEqual(pages("extract", "--raw", str(raw), "--out", str(self.tmp / "o"),
                                  "--date", "yesterday").returncode, 0)


class CompareTest(Scratch):
    def manifest(self, root, records):
        index = root / "palantir" / "index"
        index.mkdir(parents=True, exist_ok=True)
        path = index / "manifest.jsonl"
        path.write_text("".join(json.dumps(r) + "\n" for r in records), encoding="utf-8")
        return path

    def record(self, name, cls="documentation", source=True, path=None, markdown_sha256=None):
        rec = {"path": path or f"palantir/docs/widgetry/ledger/{name}.md", "sha256": None, "class": cls,
               "source": f"{BASE}widgetry/ledger/{name}/" if source else None, "copied": None,
               "title": None, "former": []}
        if markdown_sha256 is not None:
            rec["markdown_sha256"] = markdown_sha256
        return rec

    def put(self, root, name, text):
        p = root / "palantir" / "docs" / "widgetry" / "ledger" / f"{name}.md"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(text.encode("utf-8"))

    def test_compare_names_each_state_and_writes_nothing(self):
        raw = self.raw_from_site("overview.html", "rules.html", "empty.html", "moved.html")
        corpus = self.tmp / "corpus"
        self.put(corpus, "overview", front("Ledger overview", "/widgetry/ledger/overview/", "2026-11-27")
                 + OVERVIEW_MD)
        self.put(corpus, "rules", front('Ledger "rules"', "/widgetry/ledger/rules/", "2026-11-27")
                 + RULES_MD.replace("owner", "owners"))
        self.put(corpus, "empty", front("No Markdown here", "/widgetry/ledger/empty/", "2026-11-27") + "x\n")
        self.put(corpus, "moved", "# Moved page\n\nThis page now lives elsewhere.\n")
        self.put(corpus, "absent", front("Absent", "/widgetry/ledger/absent/", "2026-11-27") + "x\n")
        self.put(corpus, "talk", "not a page\n")
        manifest = self.manifest(corpus, [
            self.record("overview"), self.record("rules"), self.record("empty"), self.record("moved"),
            self.record("absent"),
            self.record("nosource", source=False),
            self.record("talk", cls="writing"),
            self.record("notcopied", path="palantir/docs/widgetry/ledger/notcopied.md"),
        ])
        before = (self.tree(corpus), self.tree(raw))
        r = pages("compare", "--manifest", str(manifest), "--raw", str(raw))
        self.assertEqual(r.returncode, 0, r.stderr)
        lines = [json.loads(x) for x in r.stdout.splitlines()]
        self.assertEqual([(x["path"].rsplit("/", 1)[1], x["state"]) for x in lines], [
            ("overview.md", "same"), ("rules.md", "differs"), ("empty.md", "gone"),
            ("moved.md", "not_comparable"), ("absent.md", "not_fetched"),
            ("notcopied.md", "not_fetched")])
        for x in lines:
            self.assertEqual(list(x), ["source", "path", "state", "detector"])
            self.assertEqual(x["detector"], "corpus-pages-compare")
        self.assertEqual(lines[0]["source"], f"{BASE}widgetry/ledger/overview/")
        self.assertEqual((self.tree(corpus), self.tree(raw)), before)

    def test_compare_reads_a_copy_with_another_note_as_not_comparable(self):
        raw = self.raw_from_site("rules.html")
        corpus = self.tmp / "corpus"
        self.put(corpus, "rules", front('Ledger "rules"', "/widgetry/ledger/rules/", "2026-11-27", note="By hand.")
                 + RULES_MD)
        manifest = self.manifest(corpus, [self.record("rules")])
        r = pages("compare", "--manifest", str(manifest), "--raw", str(raw))
        self.assertEqual(json.loads(r.stdout)["state"], "not_comparable")

    def test_compare_reads_recorded_markdown_sha256_for_old_form_copies(self):
        raw = self.raw_from_site("overview.html", "rules.html", "empty.html", "moved.html")
        corpus = self.tmp / "corpus"
        overview_sha = hashlib.sha256(OVERVIEW_MD.encode("utf-8")).hexdigest()
        rules_sha = hashlib.sha256(RULES_MD.encode("utf-8")).hexdigest()
        self.put(corpus, "overview", front("Ledger overview", "/widgetry/ledger/overview/", "2026-11-20",
                                           note="Fetched with --ai-targeted.") + "old form\n")
        self.put(corpus, "rules", front('Ledger "rules"', "/widgetry/ledger/rules/", "2026-11-20",
                                        note="By hand.") + "old form\n")
        self.put(corpus, "moved", "# Moved page\n\nOld form with bad hash.\n")
        self.put(corpus, "empty", "old form\n")
        self.put(corpus, "absent", "old form\n")
        manifest = self.manifest(corpus, [
            self.record("overview", markdown_sha256=overview_sha),
            self.record("rules", markdown_sha256="0" * 64),
            self.record("moved", markdown_sha256="not-a-sha"),
            self.record("empty", markdown_sha256="0" * 64),
            self.record("absent", markdown_sha256="0" * 64),
            self.record("rules", path="palantir/docs/widgetry/ledger/missing.md", markdown_sha256=rules_sha),
        ])
        before = (self.tree(corpus), self.tree(raw))
        r = pages("compare", "--manifest", str(manifest), "--raw", str(raw))
        self.assertEqual(r.returncode, 0, r.stderr)
        lines = [json.loads(x) for x in r.stdout.splitlines()]
        self.assertEqual([(x["path"].rsplit("/", 1)[1], x["state"]) for x in lines], [
            ("overview.md", "same"), ("rules.md", "differs"), ("moved.md", "not_comparable"),
            ("empty.md", "gone"), ("absent.md", "not_fetched"), ("missing.md", "not_comparable")])
        self.assertEqual((self.tree(corpus), self.tree(raw)), before)

    def test_compare_reads_releases_copies(self):
        raw = self.tmp / "raw"
        dst = raw / "palantir" / "raw" / "pages" / "widgetry" / "release-notes" / "2026.html"
        dst.parent.mkdir(parents=True)
        shutil.copy2(FIXTURES / "releases.html", dst)
        corpus = self.tmp / "corpus"
        r = pages("releases", "--raw", str(raw), "--out", str(corpus), "--date", "2026-12-04")
        self.assertEqual(r.returncode, 0, r.stderr)
        rec = {"path": "palantir/docs/widgetry/release-notes/2026.md", "sha256": None,
               "class": "documentation",
               "source": f"{BASE}widgetry/release-notes/2026/",
               "copied": "2026-12-04", "title": "Widgetry Release Notes (2026)", "former": []}
        manifest = self.manifest(corpus, [rec])
        c = pages("compare", "--manifest", str(manifest), "--raw", str(raw))
        self.assertEqual(c.returncode, 0, c.stderr)
        self.assertEqual(json.loads(c.stdout)["state"], "same")
        # Modify copy body -> differs
        md = corpus / rec["path"]
        md.write_text(md.read_text(encoding="utf-8") + "extra\n", encoding="utf-8")
        c2 = pages("compare", "--manifest", str(manifest), "--raw", str(raw))
        self.assertEqual(json.loads(c2.stdout)["state"], "differs")

    def test_fetch_extract_compare_end_to_end(self):
        urls = self.tmp / "urls.txt"
        urls.write_text(f"{BASE}widgetry/ledger/overview/\n{BASE}widgetry/ledger/rules/\n", encoding="utf-8")
        run = self.tmp / "run"
        self.assertEqual(pages("fetch", "--urls", str(urls), "--out", str(run), "--scrapling",
                               str(self.fake), "--pause", "0").returncode, 0)
        self.assertEqual(pages("extract", "--raw", str(run), "--out", str(run), "--date",
                               "2026-11-27").returncode, 0)
        manifest = self.manifest(run, [self.record("overview"), self.record("rules")])
        r = pages("compare", "--manifest", str(manifest), "--raw", str(run))
        self.assertEqual([json.loads(x)["state"] for x in r.stdout.splitlines()], ["same", "same"])


class ReleasesSiteCommunityTest(Scratch):
    def test_releases_renders_entries_in_order_and_is_byte_stable(self):
        raw = self.tmp / "raw"
        dst = raw / "palantir" / "raw" / "pages" / "widgetry" / "release-notes" / "2026.html"
        dst.parent.mkdir(parents=True)
        shutil.copy2(FIXTURES / "releases.html", dst)
        out1 = self.tmp / "out1"
        out2 = self.tmp / "out2"
        r1 = pages("releases", "--raw", str(raw), "--out", str(out1), "--date", "2026-12-04")
        r2 = pages("releases", "--raw", str(raw), "--out", str(out2), "--date", "2026-12-04")
        self.assertEqual((r1.returncode, r1.stdout), (0, ""), r1.stderr)
        self.assertEqual((r2.returncode, r2.stdout), (0, ""), r2.stderr)
        p1 = out1 / "palantir" / "docs" / "widgetry" / "release-notes" / "2026.md"
        p2 = out2 / "palantir" / "docs" / "widgetry" / "release-notes" / "2026.md"
        self.assertEqual(p1.read_bytes(), p2.read_bytes())
        text = p1.read_text(encoding="utf-8")
        self.assertIn('source_url: "https://www.palantir.com/docs/widgetry/release-notes/2026/"', text)
        self.assertIn("## Fast crate indexing", text)
        self.assertIn("Crate keys now index in constant time.", text)
        self.assertIn("Stamps verify without logging noise.", text)
        self.assertLess(text.index("Fast crate indexing"), text.index("Quiet stamp check"))
        self.assertLess(text.index("Quiet stamp check"), text.index("Initial ledger schema"))

    def test_releases_leaves_existing_and_skips_non_releases(self):
        raw = self.raw_from_site("overview.html")
        dst = raw / "palantir" / "raw" / "pages" / "widgetry" / "release-notes" / "2026.html"
        dst.parent.mkdir(parents=True)
        shutil.copy2(FIXTURES / "releases.html", dst)
        out = self.tmp / "out"
        existing = out / "palantir" / "docs" / "widgetry" / "release-notes" / "2026.md"
        existing.parent.mkdir(parents=True)
        existing.write_bytes(b"keep me\n")
        r = pages("releases", "--raw", str(raw), "--out", str(out), "--date", "2026-12-04")
        self.assertEqual(r.returncode, 0, r.stderr)
        lines = sorted(r.stdout.splitlines())
        self.assertEqual(lines, [
            "exists palantir/docs/widgetry/release-notes/2026.md",
            "no_releases palantir/raw/pages/widgetry/ledger/overview.html",
        ])
        self.assertEqual(existing.read_bytes(), b"keep me\n")

    def test_site_renders_contentful_page_and_preserves_existing(self):
        out = self.tmp / "site.md"
        r = pages("site", "--input", str(FIXTURES / "site_page.html"),
                  "--url", "https://www.palantir.com/widgetry-yard/",
                  "--out", str(out), "--date", "2026-12-04")
        self.assertEqual((r.returncode, r.stdout), (0, ""), r.stderr)
        text = out.read_text(encoding="utf-8")
        self.assertIn('title: "Widgetry Yard"', text)
        self.assertIn('kind: "site"', text)
        self.assertIn("Contentful space yardspace1", text)
        self.assertIn("## How the yard works", text)
        self.assertIn("Every crate carries a **durable** key.", text)
        self.assertIn("[Read PDF](https://www.palantir.com/assets/yardspace1/crate-manual.pdf)", text)
        before = out.read_bytes()
        r2 = pages("site", "--input", str(FIXTURES / "site_page.html"),
                   "--url", "https://www.palantir.com/widgetry-yard/",
                   "--out", str(out), "--date", "2026-12-05")
        self.assertEqual(r2.returncode, 0)
        self.assertIn("exists ", r2.stdout)
        self.assertEqual(out.read_bytes(), before)
        r3 = pages("site", "--input", str(SITE / "widgetry/ledger/plain.html"),
                   "--url", "https://www.palantir.com/missing/",
                   "--out", str(self.tmp / "missing.md"), "--date", "2026-12-04")
        self.assertEqual(r3.returncode, 0)
        self.assertTrue(r3.stdout.startswith("no_page "))
        self.assertFalse((self.tmp / "missing.md").exists())

    def test_site_renders_entries_without_a_rule_of_their_own_and_leaves_editor_names_out(self):
        def entry(ct, **fields):
            return {"sys": {"contentType": {"sys": {"id": ct}}}, "fields": fields}
        def doc(*paras):
            return {"nodeType": "document", "content": list(paras)}
        def para(text, *inline):
            return {"nodeType": "paragraph",
                    "content": [{"nodeType": "text", "value": text, "marks": []}, *inline]}
        accordion = entry("accordion", title="Editor name of the accordion",
                          content=entry("paragraph", title="Editor name of the paragraph",
                                        text=doc(para("Crates are stamped at the dock."))))
        page = {"sys": {"updatedAt": "2026-03-01T12:00:00Z", "space": {"sys": {"id": "yardspace1"}}},
                "fields": {"pageTitle": "Yard Panels", "blocks": [
                    entry("panel", title="Editor name of the panel", label="Keyed crates",
                          value=doc(para("Every crate carries a key.",
                                         {"nodeType": "embedded-entry-inline", "data": {"target": accordion},
                                          "content": []}))),
                    entry("quotation", value="The yard never loses a crate.", attribution="A yard master"),
                    entry("link", text="Read the yard manual", url="https://www.example.org/manual"),
                    entry("image", title="Hero Image Cropped", altText="Docs Image", fileName="hero.png")]}}
        html = ('<html><body><script id="__NEXT_DATA__" type="application/json">'
                + json.dumps({"props": {"pageProps": {"page": page}}}) + "</script></body></html>")
        src = self.tmp / "panels.html"
        src.write_text(html, encoding="utf-8")
        out = self.tmp / "panels.md"
        r = pages("site", "--input", str(src), "--url", "https://www.palantir.com/yard-panels/",
                  "--out", str(out), "--date", "2026-12-05")
        self.assertEqual(r.returncode, 0, r.stderr)
        text = out.read_text(encoding="utf-8")
        for shown in ("### Keyed crates", "Every crate carries a key.", "Crates are stamped at the dock.",
                      "> The yard never loses a crate.", "> -- A yard master",
                      "- [Read the yard manual](https://www.example.org/manual)"):
            self.assertIn(shown, text)
        for hidden in ("Editor name", "Hero Image Cropped", "Docs Image", "hero.png"):
            self.assertNotIn(hidden, text)

    def test_api_renders_markdown_and_endpoint_pages(self):
        def page_html(page):
            return ('<html><body><script id="__NEXT_DATA__" type="application/json">'
                    + json.dumps({"props": {"pageProps": {"page": page}}}) + "</script></body></html>")
        raw = self.tmp / "raw"
        pdir = raw / "palantir" / "raw" / "pages" / "widgetry" / "api" / "v2" / "crates"
        pdir.mkdir(parents=True)
        (pdir / "crate-basics.html").write_text(page_html(
            {"id": "crate-basics", "title": "Crate basics",
             "content": {"type": "markdown", "markdown": "A crate holds keyed goods.\n"}}), encoding="utf-8")
        endpoint = {"operationId": "v2.getCrate", "path": "/api/v2/crates/{crateRid}",
                    "operationType": {"type": "get", "get": {}},
                    "description": "Get the crate with the given rid.\n", "scopes": [{"name": "api:crates-read"}]}
        (pdir / "get-crate.html").write_text(page_html(
            {"id": "get-crate", "title": "Get Crate", "content": {"type": "endpoint", "endpoint": endpoint}}),
            encoding="utf-8")
        out = self.tmp / "out"
        r = pages("api", "--raw", str(raw), "--out", str(out), "--date", "2026-12-05")
        self.assertEqual(r.returncode, 0, r.stderr)
        basics = (out / "palantir/docs/widgetry/api/v2/crates/crate-basics.md").read_text(encoding="utf-8")
        self.assertTrue(basics.endswith("---\nA crate holds keyed goods.\n"))
        get = (out / "palantir/docs/widgetry/api/v2/crates/get-crate.md").read_text(encoding="utf-8")
        for shown in ("# Get Crate", "`GET /api/v2/crates/{crateRid}`", "Operation: `v2.getCrate`",
                      "Get the crate with the given rid."):
            self.assertIn(shown, get)
        self.assertTrue(get.endswith("\n\nContent as served (endpoint), as JSON:"
                                     " palantir/raw/api-json/docs/widgetry/api/v2/crates/get-crate.json\n"), get)
        self.assertNotIn('"api:crates-read"', get)
        body = (out / "palantir/raw/api-json/docs/widgetry/api/v2/crates/get-crate.json").read_text(encoding="utf-8")
        self.assertEqual(json.loads(body), {"type": "endpoint", "endpoint": endpoint})
        self.assertFalse((out / "palantir/raw/api-json/docs/widgetry/api/v2/crates/crate-basics.json").exists())
        r2 = pages("api", "--raw", str(raw), "--out", str(out), "--date", "2026-12-05")
        self.assertIn("exists palantir/docs/widgetry/api/v2/crates/get-crate.md", r2.stdout)

    def test_community_renders_staff_posts_without_usernames_and_refuses_non_staff(self):
        out = self.tmp / "t99.md"
        r = pages("community", "--input", str(FIXTURES / "community_staff.json"),
                  "--out", str(out), "--date", "2026-12-04")
        self.assertEqual((r.returncode, r.stdout), (0, ""), r.stderr)
        text = out.read_text(encoding="utf-8")
        self.assertIn('source_url: "https://community.palantir.com/t/99"', text)
        self.assertIn('kind: "community"', text)
        self.assertIn("primary_group_name=Palantirians", text)
        self.assertIn("Always stamp **every** crate.", text)
        self.assertIn("| 1 | Assign key |", text)
        self.assertIn("Follow-up note from staff with [guide](https://example.org/guide).", text)
        self.assertNotIn("Unverified community reply", text)
        self.assertNotIn("Topic closed automatically", text)
        for forbidden in ("secret_staff_user", "Alice Hidden", "random_buyer", "Bob Public",
                          "secret_mod_user", "Carol Hidden"):
            self.assertNotIn(forbidden, text)
        out_user = self.tmp / "t100.md"
        r2 = pages("community", "--input", str(FIXTURES / "community_user.json"),
                   "--out", str(out_user), "--date", "2026-12-04")
        self.assertEqual(r2.returncode, 0)
        self.assertTrue(r2.stdout.startswith("not_staff "))
        self.assertFalse(out_user.exists())

    def test_community_drops_quote_titles_and_user_mentions(self):
        cooked = ('<aside class="quote group-Palantirians" data-username="quoted_staffer" data-post="1">'
                  '<div class="title"><div class="quote-controls"></div>'
                  '<img alt="" class="avatar" src="https://example.org/a.png"> quoted_staffer:</div>'
                  '<blockquote><p>Stamp every crate.</p></blockquote></aside>'
                  '<p>Agreed, cc <a class="mention" href="/u/mentioned_user">@mentioned_user</a> and '
                  '<a class="mention-group" href="/g/Yardhands">@Yardhands</a>.</p>'
                  '<p>Hi quoted_staffer, this will help. Best, Quinn Yardley</p>')
        post = {"post_number": 1, "post_type": 1, "username": "quoted_staffer", "name": "Quinn Yardley",
                "primary_group_name": "Palantirians", "admin": False, "moderator": False,
                "created_at": "2026-02-10T09:00:00Z", "updated_at": "2026-02-10T09:00:00Z",
                "cooked": cooked}
        src = self.tmp / "t101.json"
        src.write_text(json.dumps({"id": 101, "title": "Crate quotes", "slug": "crate-quotes",
                                   "created_at": "2026-02-10T09:00:00Z",
                                   "post_stream": {"posts": [post]}}), encoding="utf-8")
        out = self.tmp / "t101.md"
        r = pages("community", "--input", str(src), "--out", str(out), "--date", "2026-12-05")
        self.assertEqual((r.returncode, r.stdout), (0, ""), r.stderr)
        text = out.read_text(encoding="utf-8")
        self.assertIn("> Stamp every crate.", text)
        self.assertIn("Agreed, cc @user and [@Yardhands](/g/Yardhands).", text)
        self.assertIn("Hi [user], this will help. Best, [user]", text)
        for forbidden in ("quoted_staffer", "mentioned_user", "a.png", "Quinn Yardley"):
            self.assertNotIn(forbidden, text)

    def test_blog_renders_a_medium_article_without_its_chrome(self):
        page = ('<html><head><script type="application/ld+json">'
                '{"@type":"NewsArticle","datePublished":"2024-06-19T11:39:13.003Z"}</script></head><body>'
                '<nav>Open in app Sign up</nav><article><div class="l"><section><div>'
                '<h1 class="pw-post-title" data-testid="storyTitle">Crates at Scale</h1>'
                '<h2 class="pw-subtitle-paragraph">How the yard keys every crate</h2>'
                '<div class="speechify-ignore ab"><a data-testid="authorName" href="/@yard">Yard Team</a>'
                '<button><span>Follow</span></button><span data-testid="storyReadTime">6 min read</span>'
                '<span data-testid="storyPublishDate">Jun 19, 2024</span>'
                '<a data-testid="headerClapButton" href="https://medium.com/m/signin">clap</a>'
                '<button aria-label="Listen"><p>Listen</p></button><button><p>Share</p></button></div>'
                '<figure><picture><source type="image/webp" srcSet="https://miro.medium.com/v2/resize:fit:640/format:webp/1*a.png 640w"/>'
                '<source data-testid="og" srcSet="https://miro.medium.com/v2/resize:fit:640/1*a.png 640w, '
                'https://miro.medium.com/v2/resize:fit:1400/1*a.png 1400w"/><img alt="A yard" width="700"/></picture>'
                '<figcaption id="c001">The yard at dawn</figcaption></figure>'
                '<p id="a001" class="pw-post-body-paragraph">Every crate carries a <strong>durable</strong> key, see '
                '<a href="/keys-1234abcd?source=post_page-----">the key post</a>.</p>'
                '<h1 id="a002">Keys</h1><h2 id="a003">Small keys</h2>'
                '<ul><li id="a004">stamped</li><li id="a005">checked <em>twice</em></li></ul>'
                '<pre id="a006"><span>crate.stamp()<br/>crate.check()</span></pre>'
                '<blockquote id="a007">The yard never loses a crate.</blockquote>'
                '<figure><div class="rc"><div class="rd"></div></div></figure>'
                '<div role="separator"><span></span></div>'
                '<p id="a008"><img src="data:image/png;base64,AAAA"/>Last line.</p>'
                '</div></section></div></article><footer>Written by Yard Team More from Medium</footer>'
                '</body></html>')
        src = self.tmp / "post.html"
        src.write_text(page, encoding="utf-8")
        out = self.tmp / "post.md"
        snap = "https://web.archive.org/web/20250101000000id_/https://blog.palantir.com/crates-at-scale-1234abcd"
        r = pages("blog", "--input", str(src), "--url", "https://blog.palantir.com/crates-at-scale-1234abcd",
                  "--out", str(out), "--date", "2026-12-05", "--via", snap)
        self.assertEqual((r.returncode, r.stdout), (0, ""), r.stderr)
        text = out.read_text(encoding="utf-8")
        for shown in ('title: "Crates at Scale"', 'subtitle: "How the yard keys every crate"',
                      'author: "Yard Team"', 'kind: "blog"', 'date_published: "2024-06-19"',
                      f'raw_url: "{snap}"', "Wayback Machine snapshot",
                      "1 embedded media element(s), empty in the page as served, are not in the copy.",
                      "---\n# Crates at Scale\n\n*How the yard keys every crate*\n\nAuthor: Yard Team\nPublished: Jun 19, 2024\n",
                      "![A yard](https://miro.medium.com/v2/resize:fit:1400/1*a.png)\n\nThe yard at dawn",
                      "Every crate carries a **durable** key, see [the key post](https://blog.palantir.com/keys-1234abcd).",
                      "## Keys\n\n### Small keys\n\n- stamped\n- checked *twice*",
                      "```\ncrate.stamp()\ncrate.check()\n```",
                      "> The yard never loses a crate.\n\n* * *\n\nLast line.\n"):
            self.assertIn(shown, text)
        body = text.split("\n---\n", 1)[1]
        for hidden in ("Follow", "min read", "clap", "Listen", "Share", "Sign up", "Written by", "base64", "webp"):
            self.assertNotIn(hidden, body)
        r2 = pages("blog", "--input", str(src), "--url", "https://blog.palantir.com/crates-at-scale-1234abcd",
                   "--out", str(out), "--date", "2026-12-06")
        self.assertEqual(r2.stdout, f"exists {out}\n")
        old = self.tmp / "old.html"
        old.write_text('<html><body><article><section><h1 class="pw-post-title">Old Crates</h1>'
                       '<div class="pw-author"><div><a href="https://palantir.medium.com/">Yard Team</a></div>'
                       '<a href="https://medium.com/m/signin">Follow</a></div>'
                       '<p class="pw-published-date"><span>Jul 1, 2021</span></p><div class="pw-reading-time">13 min read</div>'
                       '<p id="b001">Old body.</p></section></article></body></html>', encoding="utf-8")
        r4 = pages("blog", "--input", str(old), "--url", "https://blog.palantir.com/old-crates-5678abcd",
                   "--out", str(self.tmp / "old.md"), "--date", "2026-12-05")
        self.assertEqual((r4.returncode, r4.stdout), (0, ""), r4.stderr)
        old_text = (self.tmp / "old.md").read_text(encoding="utf-8")
        self.assertIn('date_published: "2021-07-01"', old_text)
        self.assertTrue(old_text.endswith("# Old Crates\n\nAuthor: Yard Team\nPublished: Jul 1, 2021\n\nOld body.\n"))
        empty = self.tmp / "empty.html"
        empty.write_text("<html><body><p>Just a moment...</p></body></html>", encoding="utf-8")
        r3 = pages("blog", "--input", str(empty), "--url", "https://blog.palantir.com/x-1234abcd",
                   "--out", str(self.tmp / "none.md"), "--date", "2026-12-05")
        self.assertTrue(r3.stdout.startswith("no_post "))
        self.assertFalse((self.tmp / "none.md").exists())

    def test_blog_reads_an_rss_item_and_drops_the_feed_footer(self):
        body = ('<h4>How the yard keys crates</h4><h3>Why keys</h3><p>Keys keep <a href="https://example.org/k">crates</a> apart.</p>'
                '<figure><img alt="" src="https://cdn-images-1.medium.com/max/1024/1*k.png" /></figure>'
                '<img src="https://medium.com/_/stat?event=post.clientViewed&amp;postId=1234abcd" width="1" height="1" />'
                '<hr><p><a href="https://blog.palantir.com/crates-1234abcd">Crates</a> was originally published in '
                '<a href="https://blog.palantir.com">Palantir Blog</a> on Medium.</p>')
        feed = ('<?xml version="1.0" encoding="UTF-8"?><rss xmlns:dc="http://purl.org/dc/elements/1.1/" '
                'xmlns:content="http://purl.org/rss/1.0/modules/content/" version="2.0"><channel>'
                '<item><title>Other</title><link>https://blog.palantir.com/other-9999aaaa?source=rss</link>'
                '<content:encoded><![CDATA[<p>Other post</p>]]></content:encoded></item>'
                '<item><title><![CDATA[Crates]]></title>'
                '<link>https://blog.palantir.com/crates-1234abcd?source=rss----3c87dc14372f---4</link>'
                '<dc:creator><![CDATA[Yard Team]]></dc:creator><pubDate>Tue, 24 Nov 2026 19:37:19 GMT</pubDate>'
                f'<content:encoded><![CDATA[{body}]]></content:encoded></item></channel></rss>')
        src = self.tmp / "feed.xml"
        src.write_text(feed, encoding="utf-8")
        out = self.tmp / "crates.md"
        r = pages("blog", "--rss", "--input", str(src), "--url", "https://blog.palantir.com/crates-1234abcd",
                  "--out", str(out), "--date", "2026-12-05", "--via", "https://blog.palantir.com/feed")
        self.assertEqual((r.returncode, r.stdout), (0, ""), r.stderr)
        text = out.read_text(encoding="utf-8")
        for shown in ('title: "Crates"', 'subtitle: "How the yard keys crates"', 'author: "Yard Team"', 'date_published: "2026-11-24"', "RSS feed",
                      "# Crates\n\n*How the yard keys crates*\n\nAuthor: Yard Team\nPublished: Tue, 24 Nov 2026 19:37:19 GMT\n\n## Why keys\n\n"
                      "Keys keep [crates](https://example.org/k) apart.\n\n"
                      "![](https://cdn-images-1.medium.com/max/1024/1*k.png)\n"):
            self.assertIn(shown, text)
        for hidden in ("_/stat", "originally published", "Other post", "* * *"):
            self.assertNotIn(hidden, text)
        r2 = pages("blog", "--rss", "--input", str(src), "--url", "https://blog.palantir.com/absent-0000ffff",
                   "--out", str(self.tmp / "absent.md"), "--date", "2026-12-05")
        self.assertTrue(r2.stdout.startswith("no_post "))


class SourceTest(unittest.TestCase):
    def test_the_tool_imports_only_the_standard_library_and_starts_nothing_else(self):
        text = TOOL.read_text(encoding="utf-8")
        modules = set(re.findall(r"^(?:import|from) (\w+)", text, re.M))
        self.assertLessEqual(modules, set(sys.stdlib_module_names))
        self.assertEqual(len(re.findall(r"subprocess\.run\(", text)), 1)
        self.assertNotIn("shell=True", text)
        self.assertNotRegex(text, r"urllib\.request|http\.client|socket")


if __name__ == "__main__":
    unittest.main()
