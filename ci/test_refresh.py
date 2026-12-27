"""tools/refresh_all.py and tools/refresh/ on invented fixtures, without network (specs/refresh.md).

A stand-in for curl answers each URL from a dictionary; the repository a test refreshes is a scratch
tree (the invented fixture ci/fixtures/anthropic/valid, or a few files made here), never this one.
"""
import contextlib
import hashlib
import importlib.util
import io
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
REFRESH = ROOT / "tools" / "refresh"


def load(name, path):
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


common = load("corpus_refresh_common", REFRESH / "common.py")
refresh_all = load("refresh_all_under_test", ROOT / "tools" / "refresh_all.py")
docs = common.load("palantir_docs")
blog = common.load("palantir_blog")
talks = common.load("palantir_talks")
anthropic = common.load("anthropic")
youtube = common.load("youtube")
DATE = "2026-12-05"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def next_page(props):
    return ('<html><head></head><body><script id="__NEXT_DATA__" type="application/json">'
            + json.dumps({"props": {"pageProps": props}}) + "</script></body></html>").encode()


def link(url, text):
    return {"type": "pageLink", "link": {"type": "urlLink", "text": text, "url": url}}


class Web:
    """A stand-in for curl: url -> (status, body); every call recorded."""

    def __init__(self, pages):
        self.pages = dict(pages)
        self.calls = []

    def __call__(self, url):
        self.calls.append(url)
        if url in self.pages:
            status, body = self.pages[url]
            return status, url, "text/html", body if isinstance(body, bytes) else body.encode()
        return 404, url, "text/html", b"not found"


def write(root, rel, data):
    f = pathlib.Path(root) / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_bytes(data if isinstance(data, bytes) else data.encode())


def tree(root):
    return {str(p.relative_to(root)): sha(p.read_bytes()) for p in sorted(pathlib.Path(root).rglob("*")) if p.is_file()}


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = pathlib.Path(tmp.name)
        self.repo = self.tmp / "repo"
        self.cache = self.tmp / "cache"
        self.repo.mkdir()

    def ctx(self, source, web, **kw):
        lines = []
        http = common.Http(self.cache / "http", get=web)
        c = common.Ctx(source, self.repo, self.cache, http=http, date=DATE, out=lines.append, **kw)
        c.dir.mkdir(parents=True, exist_ok=True)
        return c, lines

    def run_all(self, argv, web):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = refresh_all.main(["--cache", str(self.cache), "--date", DATE] + argv, repo=self.repo,
                                    http=common.Http(self.cache / "http", get=web))
        return code, out.getvalue()


# ---------------------------------------------------------------- fixtures: Palantir documentation

DOCS = "https://www.palantir.com/docs"


def docs_site():
    bar = {"items": [{"type": "pageGroup", "pages": [
        {"type": "dropdownNavLink", "id": "ontology", "link": {"type": "urlLink", "text": "Ontology", "url": "/foundry/ontology/overview/"}}]}]}
    side = {"items": [link("/foundry/ontology/overview/", "Overview"), link("/foundry/ontology/objects/", "Objects"),
                      {"type": "section", "items": [link("/foundry/ontology/links/", "Links")]}]}
    page = lambda md, title, slug, **extra: next_page(dict(navBarProps=bar, sidebarNavProps=side, markdown=md,
                                                           metadata={"data": {"pageTitle": title, "slug": slug}}, **extra))
    return {
        DOCS + "/foundry/": (200, page("# Foundry\n", "Foundry", "/foundry/")),
        DOCS + "/apollo/": (200, next_page({})),
        DOCS + "/gotham/": (200, next_page({})),
        DOCS + "/foundry/ontology/overview/": (200, page("# Ontology\n\nThe ontology.\n", "Documentation | Ontology > Overview",
                                                         "/foundry/ontology/overview/")),
        DOCS + "/foundry/ontology/objects/": (200, page("# Objects\n\nObjects, changed.\n", "Documentation | Ontology > Objects",
                                                        "/foundry/ontology/objects/")),
        DOCS + "/foundry/ontology/links/": (200, page("# Links\n", "Documentation | Ontology > Links", "/foundry/ontology/links/")),
    }


def docs_repo(repo):
    pp = docs.pages()
    copies = {"overview": ("# Ontology\n\nThe ontology.\n", "Documentation | Ontology > Overview"),
              "objects": ("# Objects\n\nObjects.\n", "Documentation | Ontology > Objects"),
              "gone": ("# Gone\n", "Documentation | Ontology > Gone")}
    pages, manifest = [], []
    for name, (md, title) in copies.items():
        rel = f"palantir/docs/foundry/ontology/{name}.md"
        data = (pp.front_matter(title, f"/foundry/ontology/{name}/", "2026-11-01") + md).encode()
        write(repo, rel, data)
        url = f"{DOCS}/foundry/ontology/{name}/"
        pages.append({"url": url, "section": "foundry/ontology", "title": name, "path": rel})
        manifest.append({"path": rel, "sha256": sha(data), "class": "documentation", "source": url,
                         "copied": "2026-11-01", "title": title, "former": []})
    write(repo, "palantir/index/pages.jsonl", common.dump_jsonl(pages))
    write(repo, "palantir/index/manifest.jsonl", common.dump_jsonl(sorted(manifest, key=lambda r: r["path"])))


class TestEntryPoint(Base):
    # R1
    def test_usage_refuses_an_unknown_source_and_a_cache_inside_the_repository(self):
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as e:
                refresh_all.main(["--cache", str(self.cache), "--source", "nowhere"], repo=self.repo)
            self.assertEqual(e.exception.code, 2)
            with self.assertRaises(SystemExit) as e:
                refresh_all.main(["--cache", str(self.repo / "cache")], repo=self.repo)
            self.assertEqual(e.exception.code, 2)
            with self.assertRaises(SystemExit) as e:
                refresh_all.main(["--cache", str(self.cache), "--step", "apply"], repo=self.repo)
            self.assertEqual(e.exception.code, 2)

    # R2
    def test_dry_run_fetches_only_the_listing_writes_nothing_in_the_repository_and_reports_the_delta(self):
        docs_repo(self.repo)
        before = tree(self.repo)
        web = Web(docs_site())
        code, out = self.run_all(["--source", "palantir-docs", "--dry-run", "--recheck", "--show", "1"], web)
        self.assertEqual(code, 0)
        self.assertEqual(tree(self.repo), before)
        page_urls = [u for u in web.calls if "/ontology/" in u and u != DOCS + "/foundry/ontology/overview/"]
        self.assertEqual(page_urls, [])  # the category page is the listing; no other page fetched
        self.assertIn("palantir-docs diff (dry run): new 1, recheck 2, removed 1", out)
        self.assertIn("  new: " + DOCS + "/foundry/ontology/links/", out)
        self.assertIn("  recheck: ... 1 more", out)
        self.assertIn("palantir-docs fetch (dry run): to fetch 3", out)
        self.assertIn("palantir-docs: new 1, changed 0, removed 1; recheck 2; 0 files written", out)
        self.assertTrue(out.rstrip().endswith("check: not run (nothing applied)"))

    # R3, R4
    def test_a_run_from_the_same_cache_is_identical_and_fetches_nothing_again(self):
        docs_repo(self.repo)
        web = Web(docs_site())
        self.run_all(["--source", "palantir-docs", "--recheck"], web)
        plan = (self.cache / "palantir-docs" / "plan.jsonl").read_bytes()
        n = len(web.calls)
        _, out2 = self.run_all(["--source", "palantir-docs", "--recheck"], web)
        self.assertIn("changed 1", out2)
        self.assertIn("unchanged 1", out2)
        self.assertEqual(len(web.calls), n)
        self.assertEqual((self.cache / "palantir-docs" / "plan.jsonl").read_bytes(), plan)
        _, out3 = self.run_all(["--source", "palantir-docs", "--recheck"], web)
        strip = lambda s: re.sub(r"; [0-9]+ s$", "", s, flags=re.M)
        self.assertEqual(strip(out2), strip(out3))


class TestHttp(Base):
    # R5
    def test_robots_txt_is_read_first_and_obeyed_and_one_host_waits(self):
        web = Web({"https://a.example/robots.txt": (200, "User-agent: *\nDisallow: /private/\n"),
                   "https://a.example/ok": (200, "fine")})
        http = common.Http(self.cache / "http", get=web)
        self.assertEqual(http.fetch("https://a.example/ok", self.cache / "ok")["status"], 200)
        refused = http.fetch("https://a.example/private/x", self.cache / "x")
        self.assertIsNone(refused["status"])
        self.assertEqual(web.calls, ["https://a.example/robots.txt", "https://a.example/ok"])
        down = Web({"https://b.example/robots.txt": (503, "")})
        http = common.Http(self.cache / "http2", get=down)
        self.assertIsNone(http.fetch("https://b.example/page", self.cache / "p")["status"])  # unreachable: nothing
        none = Web({"https://c.example/page": (200, "x")})
        http = common.Http(self.cache / "http3", get=none)
        self.assertEqual(http.fetch("https://c.example/page", self.cache / "q")["status"], 200)  # 404: all allowed
        slept = []
        http = common.Http(self.cache / "http4", get=None, pause=1.0)
        http.last["d.example"] = common.time.monotonic()
        real = common.time.sleep
        common.time.sleep = slept.append
        try:
            http.wait("d.example")
        finally:
            common.time.sleep = real
        self.assertTrue(slept and 0 < slept[0] <= 1.0)
        self.assertNotRegex(common.USER_AGENT, r"@|github|/home|/root")


class TestDiff(Base):
    # R6, R7
    def test_each_state_and_the_order_and_limit_of_the_fetch(self):
        class Source:
            NAME, COMPLETE, RECHECK = "fake", True, True

            @staticmethod
            def known(ctx):
                return {"https://x.example/copied": {"path": "c.md"}, "https://x.example/uncopied": {"path": None},
                        "https://x.example/gone": {"path": "g.md"}, "https://y.example/other": {"path": "o.md"},
                        "https://x.example/same": {"path": "s.md"}, "https://x.example/stale": {"path": "t.md"}}

            @staticmethod
            def excluded(ctx):
                return {"https://x.example/listing"}

            in_scope = staticmethod(lambda u: u.startswith("https://x.example/"))
            wants_recheck = staticmethod(lambda ctx, item, rec: item["url"].endswith("stale"))
            compare = staticmethod(lambda ctx, rec, conv: "unchanged" if rec["path"] == "s.md" else "changed")

        ctx, lines = self.ctx(Source, Web({}))
        common.write_jsonl(ctx.dir / "discovered.jsonl", [{"url": f"https://x.example/{n}"} for n in
                                                          ("copied", "uncopied", "new", "listing", "same", "stale", "broken")])
        common.write_jsonl(ctx.dir / "converted.jsonl", [
            {"url": "https://x.example/copied", "state": "ok", "rel": "c.md"},
            {"url": "https://x.example/same", "state": "ok", "rel": "s.md"},
            {"url": "https://x.example/broken", "state": "failed", "reason": "no_markdown"}])
        plan = {e["url"].rsplit("/", 1)[1]: e["state"] for e in common.diff(ctx)}
        self.assertEqual(plan, {"copied": "changed", "uncopied": "uncopied", "new": "new", "listing": "excluded",
                                "same": "unchanged", "stale": "recheck", "gone": "removed", "other": "unlisted",
                                "broken": "failed"})
        self.assertEqual(lines[0], "fake diff: new 1, changed 1, unchanged 1, recheck 1, uncopied 1, removed 1, "
                                   "unlisted 1, excluded 1, failed 1")
        fetched = []
        Source.fetch_one = staticmethod(lambda ctx, e: fetched.append(e["url"]) or {"url": e["url"], "state": "ok"})
        ctx.limit = 2
        common.fetch(ctx)
        self.assertEqual(fetched, ["https://x.example/new", "https://x.example/uncopied"])


class TestPalantirDocs(Base):
    # R8, R9
    def test_discover_walks_the_navigation_and_the_diff_compares_the_body_of_the_page(self):
        docs_repo(self.repo)
        ctx, lines = self.ctx(docs, Web(docs_site()), recheck=True)
        found = {i["url"]: i for i in common.discover(ctx)}
        self.assertEqual(sorted(found), [DOCS + "/foundry/ontology/links/", DOCS + "/foundry/ontology/objects/",
                                         DOCS + "/foundry/ontology/overview/"])
        self.assertEqual(found[DOCS + "/foundry/ontology/links/"]["section"], "foundry/ontology")
        common.diff(ctx)
        common.fetch(ctx)
        common.convert(ctx)
        plan = {e["url"].rsplit("/", 2)[1]: e["state"] for e in common.diff(ctx)}
        self.assertEqual(plan, {"links": "new", "objects": "changed", "overview": "unchanged", "gone": "removed"})
        out = (ctx.dir / "out" / "palantir/docs/foundry/ontology/links.md").read_bytes()
        self.assertTrue(out.startswith(b'---\ntitle: "Documentation | Ontology > Links"\n'))
        self.assertIn(b'date_copied: "2026-12-05"\n', out)
        self.assertTrue(out.endswith(b"---\n# Links\n"))

    # R12, R13
    def test_apply_adds_the_new_page_with_its_records_and_replaces_the_changed_one(self):
        docs_repo(self.repo)
        (self.repo / "ci").mkdir()
        shutil.copy2(ROOT / "ci" / "check_palantir.py", self.repo / "ci" / "check_palantir.py")
        write(self.repo, "SHA256SUMS", "")
        ctx, lines = self.ctx(docs, Web(docs_site()), recheck=True)
        for step in ("discover", "diff", "fetch", "convert", "diff"):
            common.STEPS[step](ctx)
        old = (self.repo / "palantir/docs/foundry/ontology/objects.md").read_bytes()
        written = common.apply(ctx)
        new_rel = "palantir/docs/foundry/ontology/links.md"
        self.assertEqual((self.repo / new_rel).read_bytes(), (ctx.dir / "out" / new_rel).read_bytes())
        pages = {r["url"]: r for r in common.read_jsonl(self.repo / "palantir/index/pages.jsonl")}
        self.assertEqual(pages[DOCS + "/foundry/ontology/links/"],
                         {"url": DOCS + "/foundry/ontology/links/", "section": "foundry/ontology", "title": "Links",
                          "path": new_rel})
        kept = f"palantir/raw/superseded/docs/foundry/ontology/objects@{sha(old)[:12]}.md"
        self.assertEqual((self.repo / kept).read_bytes(), old)
        self.assertIn(b"Objects, changed.", (self.repo / "palantir/docs/foundry/ontology/objects.md").read_bytes())
        self.assertTrue((self.repo / "palantir/docs/foundry/ontology/gone.md").is_file())  # removed: kept
        self.assertIn(f"palantir-docs apply: add 1, removed (kept, a reviewer decides) 1, replace 1"
                      f" ({len(set(written))} files written)", lines)
        sums = (self.repo / "SHA256SUMS").read_text()
        for rel in (new_rel, kept, "palantir/index/pages.jsonl", "palantir/index/changes.jsonl",
                    f"palantir/raw/fetch-logs/refresh-{DATE}-palantir-docs.jsonl"):
            self.assertIn(f"  {rel}\n", sums)


class TestPalantirBlog(Base):
    POST = "https://blog.palantir.com/a-new-post-0123456789ab"
    OLD = "https://blog.palantir.com/an-old-post-ba9876543210"

    def site(self, wayback=True):
        article = ('<html><head><script type="application/ld+json">{"datePublished": "2026-12-01T10:00:00Z"}</script></head>'
                   '<body><article><h1 data-testid="storyTitle" id="a1">A New Post</h1>'
                   '<p id="b2">The body of the post.</p></article></body></html>')
        feed = ('<?xml version="1.0"?><rss xmlns:content="http://purl.org/rss/1.0/modules/content/" '
                'xmlns:dc="http://purl.org/dc/elements/1.1/"><channel><item><title>A New Post</title>'
                f'<link>{self.POST}?source=rss</link><dc:creator>Palantir</dc:creator>'
                '<pubDate>Tue, 01 Dec 2026 10:00:00 GMT</pubDate>'
                '<content:encoded><![CDATA[<p>The body of the post.</p>]]></content:encoded></item></channel></rss>')
        sitemap = ('<?xml version="1.0"?><urlset><url><loc>https://blog.palantir.com/tagged/ai</loc></url>'
                   f'<url><loc>{self.POST}</loc><lastmod>2026-12-01</lastmod></url>'
                   f'<url><loc>{self.OLD}</loc><lastmod>2020-01-01</lastmod></url></urlset>')
        pages = {blog.SITEMAP: (200, sitemap), blog.FEED: (200, feed)}
        if wayback:
            pages["https://web.archive.org/web/2026id_/" + self.POST] = (200, article)
        return pages

    def repo_with_old_post(self):
        rel = "palantir/writing/blog/an-old-post-ba9876543210.md"
        write(self.repo, rel, "---\ntitle: \"An Old Post\"\n---\n# An Old Post\n")
        write(self.repo, "palantir/index/sources.jsonl", common.dump_jsonl([
            {"url": self.OLD, "kind": "blog", "title": "An Old Post", "date_published": "2020-01-01", "path": rel},
            {"url": "https://www.palantir.com/site", "kind": "site", "title": "x", "date_published": None, "path": None}]))

    # R10
    def test_a_new_post_is_read_from_the_wayback_id_form_and_named_as_the_collection_named_them(self):
        self.repo_with_old_post()
        web = Web(self.site())
        ctx, _ = self.ctx(blog, web)
        for step in ("discover", "diff", "fetch", "convert", "diff"):
            common.STEPS[step](ctx)
        self.assertIn("https://web.archive.org/web/2026id_/" + self.POST, web.calls)
        self.assertFalse(any(u.startswith(self.POST) for u in web.calls))  # the post itself: never
        plan = {e["url"]: e for e in common.read_jsonl(ctx.dir / "plan.jsonl")}
        self.assertEqual(plan[self.POST]["state"], "new")
        self.assertEqual(plan[self.POST]["copy"], "palantir/writing/blog/a-new-post-0123456789ab.md")
        data = (ctx.dir / "out" / plan[self.POST]["copy"]).read_bytes()
        self.assertIn(b'raw_url: "https://web.archive.org/web/2026id_/' + self.POST.encode(), data)
        self.assertIn(b"The body of the post.", data)
        self.assertEqual(blog.file_name("https://blog.palantir.com/au-del%C3%A0-de-lanonymisation-no-3-b0af71e4c980"),
                         "au-dela-de-lanonymisation-no-3-b0af71e4c980")

    def test_a_post_without_a_snapshot_is_read_from_the_feed(self):
        self.repo_with_old_post()
        ctx, _ = self.ctx(blog, Web(self.site(wayback=False)))
        for step in ("discover", "diff", "fetch", "convert"):
            common.STEPS[step](ctx)
        rec = common.read_jsonl(ctx.dir / "fetched.jsonl")[0]
        self.assertEqual((rec["route"], rec["state"]), ("rss", "ok"))
        conv = common.read_jsonl(ctx.dir / "converted.jsonl")[0]
        self.assertIn(b"medium rss content:encoded", (ctx.dir / "out" / conv["rel"]).read_bytes())


ARTICLE = ('<html><head><title>x</title><script type="application/ld+json">'
           '{"@type": "NewsArticle", "headline": "Widget Eight", "datePublished": "2026-12-02T00:00:00.000Z"}'
           '</script></head><body><main><article class="abcdef_Article x"><h1>Widget Eight</h1>'
           '<p>We are introducing <strong>Widget Eight</strong>.</p></article></main></body></html>')
LISTING = '<html><body><main><h1>News</h1><p>All the news.</p></main></body></html>'


SM0_STUB = "<urlset><url><loc>https://www.anthropic.com/news/stub-keep</loc></url></urlset>"
SM1_STUB = "<urlset><url><loc>https://claude.com/customers/stub-keep</loc></url></urlset>"
SM2_STUB = "<urlset><url><loc>https://claude.dev/blog/stub-keep/</loc></url></urlset>"


class TestAnthropic(Base):
    NEWS = "https://www.anthropic.com/news/widget-eight"

    def site(self):
        sm = ('<?xml version="1.0"?><urlset>'
              f'<url><loc>{self.NEWS}</loc><lastmod>2026-12-02T00:00:00.000Z</lastmod></url>'
              '<url><loc>https://www.anthropic.com/news/models</loc></url>'
              '<url><loc>https://www.anthropic.com/news/tagged</loc></url>'
              '<url><loc>https://www.anthropic.com/legal/terms</loc></url>'
              '<url><loc>https://www.anthropic.com/research/team/alignment</loc></url></urlset>')
        return {anthropic.SITEMAPS[0]: (200, sm), anthropic.SITEMAPS[1]: (200, SM1_STUB),
                anthropic.SITEMAPS[2]: (200, SM2_STUB), self.NEWS: (200, ARTICLE),
                "https://www.anthropic.com/news/tagged": (200, LISTING)}

    def fixture(self):
        shutil.copytree(ROOT / "ci" / "fixtures" / "anthropic" / "valid", self.repo, dirs_exist_ok=True)
        (self.repo / "ci").mkdir()
        for name in ("check_palantir.py", "check_anthropic.py"):
            shutil.copy2(ROOT / "ci" / name, self.repo / "ci" / name)
        write(self.repo, "anthropic/raw/fetch-logs/not-obtained.jsonl",
              '{"url": "https://www.anthropic.com/news/models", "reason": "out of scope: listing page"}\n'
              '{"url": "https://claude.com/customers/stub-keep", "reason": "fixture stub"}\n'
              '{"url": "https://claude.dev/blog/stub-keep/", "reason": "fixture stub"}\n')
        rows = common.read_jsonl(self.repo / "anthropic/index/manifest.jsonl")
        rows.append({"path": "anthropic/raw/fetch-logs/not-obtained.jsonl",
                     "sha256": sha((self.repo / "anthropic/raw/fetch-logs/not-obtained.jsonl").read_bytes()),
                     "class": "raw", "source": None, "copied": None, "title": None, "former": []})
        common.write_jsonl(self.repo / "anthropic/index/manifest.jsonl", sorted(rows, key=lambda r: r["path"]))
        write(self.repo, "check", "#!/bin/sh\nset -eu\ncd \"$(dirname \"$0\")\"\npython3 -I -B ci/check_anthropic.py\necho \"check: ok\"\n")
        (self.repo / "check").chmod(0o755)
        subprocess.run([sys.executable, "-I", "-B", "ci/check_anthropic.py", "--render"], cwd=self.repo, capture_output=True)
        write(self.repo, "SHA256SUMS", "".join(f"{h}  {p}\n" for p, h in sorted(tree(self.repo).items()) if p != "SHA256SUMS"))

    # R11
    def test_scope_exclusions_and_recheck_by_lastmod(self):
        self.assertTrue(anthropic.in_scope(self.NEWS))
        self.assertFalse(anthropic.in_scope("https://www.anthropic.com/legal/terms"))
        self.assertFalse(anthropic.in_scope("https://www.anthropic.com/research/team/alignment"))
        self.assertFalse(anthropic.in_scope("https://claude.com/ko/customers/acme"))
        self.assertTrue(anthropic.in_scope("https://claude.com/resources/guides/a-guide/a-chapter"))
        self.assertTrue(anthropic.wants_recheck(None, {"date": "2026-12-02"}, {"copied": "2026-12-01"}))
        self.assertFalse(anthropic.wants_recheck(None, {"date": "2026-11-30"}, {"copied": "2026-12-01"}))
        self.assertFalse(anthropic.wants_recheck(None, {"date": None}, {"copied": "2026-12-01"}))
        res = anthropic.html().page(self.NEWS, ARTICLE.encode(), DATE)
        self.assertEqual((res["kind"], res["slug"], res["date_published"]), ("news", "widget-eight", "2026-12-02"))
        self.assertTrue(res["data"].startswith(
            b'---\ntitle: "Widget Eight"\nurl: https://www.anthropic.com/news/widget-eight\nkind: news\n'
            b'date_published: "2026-12-02"\ndate_copied: 2026-12-05\nroute: direct\n---\n\n# Widget Eight\n'))
        self.assertEqual(anthropic.html().page("https://www.anthropic.com/news/tagged", LISTING.encode(), DATE)["state"],
                         "excluded")

    # R11
    def test_a_page_of_several_models_is_in_scope_and_is_news(self):
        for slug in ("claude-widget-5-5", "claude-widget-5-6-and-gadget-5-6"):
            url = "https://www.anthropic.com/" + slug
            self.assertTrue(anthropic.in_scope(url), url)
            self.assertEqual(anthropic.html().kind_of(url, "", {}), "news")
        self.assertFalse(anthropic.in_scope("https://www.anthropic.com/claude-widget-5-6-and-gadget"))

    # R11
    def test_a_chart_drawn_only_in_svg_gives_its_label(self):
        svg = '<svg aria-hidden="true"><text>98</text></svg>'
        chart = f'<div role="img" aria-label="Widget won 98 of  100 games">{svg}</div>'
        md = lambda h: anthropic.html().to_md(anthropic.html().parse(h), "https://claude.dev/blog/x/")[0]
        self.assertEqual(md(f"<figure>{chart}<figcaption>Games</figcaption></figure>"),
                         "[Figure: Widget won 98 of 100 games]\n\n*Games*\n")
        self.assertEqual(md(f"<div>{chart}</div><p>Text</p>"), "Text\n")  # an icon outside a figure stays out
        self.assertEqual(md('<figure><div role="img" aria-label="Label"><p>Told</p></div></figure>'), "Told\n")

    # R12, R17
    def test_apply_adds_the_copy_its_records_and_sums_then_renders_and_checks(self):
        self.fixture()
        code, out = self.run_all(["--source", "anthropic", "--apply"], Web(self.site()))
        self.assertEqual(code, 0)
        rel = "anthropic/writing/news/widget-eight.md"
        self.assertTrue((self.repo / rel).is_file())
        src = {r["url"]: r for r in common.read_jsonl(self.repo / "anthropic/index/sources.jsonl")}
        self.assertEqual(src[self.NEWS], {"url": self.NEWS, "kind": "news", "title": "Widget Eight",
                                          "date_published": "2026-12-02", "path": rel})
        man = {r["path"]: r for r in common.read_jsonl(self.repo / "anthropic/index/manifest.jsonl")}
        self.assertEqual((man[rel]["class"], man[rel]["copied"], man[rel]["source"]), ("writing", DATE, self.NEWS))
        log = common.read_jsonl(self.repo / f"anthropic/raw/fetch-logs/refresh-{DATE}-anthropic.jsonl")
        self.assertEqual({r["url"]: r["state"] for r in log},
                         {self.NEWS: "ok", "https://www.anthropic.com/news/tagged": "excluded"})
        sums = dict(reversed(line.split("  ", 1)) for line in (self.repo / "SHA256SUMS").read_text().splitlines())
        self.assertEqual(sums[rel], sha((self.repo / rel).read_bytes()))
        self.assertIn("anthropic: new 1, changed 0, removed 0; excluded 4, failed 1, unlisted 4; 4 files written", out)
        self.assertIn("anthropic convert: excluded 1, converted 1", out)
        self.assertIn("render anthropic: exit 0", out)
        self.assertTrue(out.rstrip().endswith("check: not run (run ap check or GitHub rust)"), out[-500:])
        # the same cache after the apply: the new copy is unchanged, the listing page excluded
        code, out = self.run_all(["--source", "anthropic", "--dry-run"], Web(self.site()))
        self.assertIn("anthropic diff (dry run): unchanged 1, unlisted 4, excluded 4, failed 1", out)
        # a new cache: the listing page is excluded by the fetch log of the apply
        shutil.rmtree(self.cache)
        code, out = self.run_all(["--source", "anthropic", "--dry-run"], Web(self.site()))
        self.assertIn("anthropic diff (dry run): uncopied 1, unlisted 4, excluded 4", out)

    # R13, R14
    def test_a_changed_copy_is_replaced_through_tools_refresh_py_with_root_anthropic(self):
        self.fixture()
        rel = "anthropic/writing/resources/customer-stories/acme.md"
        old = (self.repo / rel).read_bytes()
        ctx, lines = self.ctx(anthropic, Web({}))
        url = "https://site.example.org/customers/acme"
        new = old + b"\nA correction.\n"
        write(ctx.dir / "out", rel, new)
        common.write_jsonl(ctx.dir / "plan.jsonl", [{"url": url, "state": "changed", "path": rel, "copy": rel}])
        common.write_jsonl(ctx.dir / "converted.jsonl", [{"url": url, "state": "ok", "rel": rel, "written": [rel]}])
        common.write_jsonl(ctx.dir / "fetched.jsonl", [{"url": url, "state": "ok", "file": "/x"}])
        written = common.apply(ctx)
        kept = f"anthropic/raw/superseded/writing/resources/customer-stories/acme@{sha(old)[:12]}.md"
        self.assertEqual((self.repo / rel).read_bytes(), new)
        self.assertEqual((self.repo / kept).read_bytes(), old)
        self.assertIn(kept, written)
        change = common.read_jsonl(self.repo / "anthropic/index/changes.jsonl")
        self.assertEqual(change, [{"path": rel, "old_sha": sha(old), "new_sha": sha(new), "date": DATE}])
        done = subprocess.run([sys.executable, "-I", "-B", "ci/check_anthropic.py", "--render"], cwd=self.repo,
                              capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stdout[-800:])
        # the command line form
        write(self.repo, "new.md", new + b"Again.\n")
        tool = load("refresh_tool_under_test", ROOT / "tools" / "refresh.py")
        with contextlib.redirect_stdout(io.StringIO()) as said:
            self.assertEqual(tool.main(["--root", "anthropic", rel, str(self.repo / "new.md"), "--date", DATE],
                                       base=self.repo), 0)
        self.assertRegex(said.getvalue(), r"^refresh: anthropic/writing/resources/customer-stories/acme.md [0-9a-f]{12} -> [0-9a-f]{12}\n$")
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(tool.main(["--root", "nowhere", rel, "new.md"], base=self.repo), 2)


class TestTalks(Base):
    # R15
    def test_new_videos_of_talk_playlists_are_reported_and_nothing_is_written(self):
        def page(entries):
            return f"<script>var ytInitialData = {json.dumps({'contents': entries})};</script>"
        lists = page([{"lockupViewModel": {"contentId": "PLtalks", "contentType": "LOCKUP_CONTENT_TYPE_PLAYLIST",
                                           "metadata": {"lockupMetadataViewModel": {"title": {"content": "AIPCon 12 | 2027"}}}}},
                      {"lockupViewModel": {"contentId": "PLother", "contentType": "LOCKUP_CONTENT_TYPE_PLAYLIST",
                                           "metadata": {"lockupMetadataViewModel": {"title": {"content": "People"}}}}}])
        videos = page([{"playlistVideoRenderer": {"videoId": "AAAAAAAAAAA", "title": {"runs": [{"text": "Known"}]}}},
                       {"playlistVideoRenderer": {"videoId": "BBBBBBBBBBB", "title": {"runs": [{"text": "New talk"}]}}}])
        web = Web({"https://www.youtube.com/@palantirtech/playlists": (200, lists),
                   "https://www.youtube.com/playlist?list=PLtalks": (200, videos)})
        write(self.repo, "palantir/index/sources.jsonl", common.dump_jsonl([
            {"url": "https://www.youtube.com/watch?v=AAAAAAAAAAA", "kind": "talk-video", "title": "Known",
             "date_published": None, "path": "palantir/talks/aipcon12/aipcon12-01-AAAAAAAAAAA.md"}]))
        before = tree(self.repo)
        code, out = self.run_all(["--source", "palantir-talks"], web)
        self.assertNotIn("https://www.youtube.com/playlist?list=PLother", web.calls)
        self.assertFalse(any("/feeds/" in u for u in web.calls))
        self.assertIn("palantir-talks diff: new 1", out)
        self.assertIn("  to transcribe by hand (AIPCon 12 | 2027): https://www.youtube.com/watch?v=BBBBBBBBBBB", out)
        self.assertEqual(tree(self.repo), before)


class TestYoutube(Base):
    # R16
    def test_the_dl_directory_is_read_and_youtube_build_runs_only_on_apply(self):
        dl = self.tmp / "dl"
        write(dl, "AAAAAAAAAAA.info.json", json.dumps({"id": "AAAAAAAAAAA", "channel": "Chan", "upload_date": "20261201",
                                                        "title": "Old"}))
        write(dl, "BBBBBBBBBBB.info.json", json.dumps({"id": "BBBBBBBBBBB", "channel": "Chan", "upload_date": "20261202",
                                                        "title": "New"}))
        write(dl, "BBBBBBBBBBB.en.vtt", "WEBVTT\n")
        write(self.repo, "youtube/chan/2026-12-01-AAAAAAAAAAA.md", "---\nvideo_id: AAAAAAAAAAA\n---\n")
        write(self.repo, "tools/youtube_build.py",
              "import pathlib, sys\npathlib.Path('youtube/chan/built.txt').write_text(' '.join(sys.argv[1:]))\n")
        write(self.repo, "SHA256SUMS", "")
        before = tree(self.repo)
        code, out = self.run_all(["--source", "youtube", "--dry-run", "--dl", str(dl), "--de16", "de16.txt"], Web({}))
        self.assertIn("youtube diff (dry run): new 1", out)
        self.assertIn(f"would run: python3 -I -B tools/youtube_build.py {dl} --de16 de16.txt", out)
        self.assertEqual(tree(self.repo), before)
        write(self.repo, "check", "#!/bin/sh\necho 'check: ok'\n")
        (self.repo / "check").chmod(0o755)
        code, out = self.run_all(["--source", "youtube", "--apply", "--dl", str(dl)], Web({}))
        self.assertEqual((self.repo / "youtube/chan/built.txt").read_text(), str(dl))
        self.assertIn("youtube/chan/built.txt", (self.repo / "SHA256SUMS").read_text())
        self.assertIn("youtube: new 1, changed 0, removed 0; not compared: 1; 1 files written", out)


class TestTools(unittest.TestCase):
    # R18
    def test_the_tools_import_only_the_standard_library_and_start_only_curl_and_python(self):
        allowed = set(sys.stdlib_module_names)
        for f in [ROOT / "tools" / "refresh_all.py"] + sorted(REFRESH.glob("*.py")):
            text = f.read_text(encoding="utf-8")
            for m in re.finditer(r"^\s*(?:import|from)\s+([A-Za-z_][\w]*)", text, re.M):
                self.assertIn(m.group(1), allowed, f"{f.name}: {m.group(0).strip()}")
            for m in re.finditer(r"subprocess\.run\(\s*(\[[^\]]*\]|[a-z_]+\(ctx\))", text):
                self.assertRegex(m.group(1), r'"curl"|sys\.executable|command\(ctx\)', f.name)
            self.assertNotRegex(text, r"(?i)cookie[s]?\s*=|--cookies|authorization:")


class TestHardening(Base):
    """Fail-closed HTTP, resumability, delta-first defaults, --url, collision fetch_log, exit codes."""

    def test_http_does_not_cache_429_or_5xx_and_retries_transient_failure(self):
        calls = []

        def flaky(url):
            calls.append(url)
            if url.endswith("/robots.txt"):
                return 200, url, "text/plain", b"User-agent: *\nAllow: /\n"
            if len([c for c in calls if c == url]) == 1:
                return 503, url, "text/html", b"service unavailable"
            return 200, url, "text/html", b"<html><body>ok</body></html>"

        http = common.Http(self.cache / "http", get=flaky)
        dest = self.cache / "p.html"
        m1 = http.fetch("https://x.example/p", dest)
        self.assertEqual(m1["status"], 503)
        self.assertFalse(dest.with_name(dest.name + ".meta.json").exists())
        m2 = http.fetch("https://x.example/p", dest)
        self.assertEqual(m2["status"], 200)
        self.assertTrue(dest.with_name(dest.name + ".meta.json").exists())

        calls429 = []

        def limited(url):
            calls429.append(url)
            if url.endswith("/robots.txt"):
                return 200, url, "text/plain", b"User-agent: *\nAllow: /\n"
            return 429, url, "text/plain", b"rate limited"

        http429 = common.Http(self.cache / "http2", get=limited)
        dest2 = self.cache / "q.html"
        m3 = http429.fetch("https://x.example/q", dest2)
        self.assertEqual(m3["status"], 429)
        self.assertFalse(dest2.with_name(dest2.name + ".meta.json").exists())

    def test_sitemap_urls_rejects_truncated_xml(self):
        for bad in (b"<urlset><url><loc>https://a.example/1</loc></url>", b"<sitemapindex/>"):
            with self.assertRaises(ValueError): common.sitemap_urls(bad)
        self.assertEqual(
            common.sitemap_urls(b'<?xml version="1.0"?><urlset><url><loc>https://a.example/1</loc></url></urlset>'),
            [("https://a.example/1", None)],
        )

    def test_palantir_docs_discover_fails_closed_on_503_robots_or_missing_next_data(self):
        docs_repo(self.repo)
        for name, site, msg in (("c1", {"https://www.palantir.com/robots.txt": (503, "")}, "robots.txt disallows"),
                                ("c2", {**docs_site(), DOCS + "/foundry/": (200, "<html>bot check</html>")}, "without __NEXT_DATA__"),
                                ("c3", {**docs_site(), DOCS + "/foundry/ontology/overview/": (503, "")}, "http 503")):
            self.cache = self.tmp / name
            with self.assertRaises(SystemExit) as cm: self.run_all(["--source", "palantir-docs", "--dry-run"], Web(site))
            self.assertIn(msg, str(cm.exception))
        self.assertFalse((self.tmp / "c2/palantir-docs/discover/foundry.html").exists())

    def test_second_source_discover_failure_prevents_first_source_apply(self):
        docs_repo(self.repo)
        (self.repo / "ci").mkdir()
        shutil.copy2(ROOT / "ci" / "check_palantir.py", self.repo / "ci" / "check_palantir.py")
        write(self.repo, "SHA256SUMS", "")
        site = docs_site()
        site[anthropic.SITEMAPS[0]] = (503, "")
        site[anthropic.SITEMAPS[1]] = (200, SM1_STUB)
        site[anthropic.SITEMAPS[2]] = (200, SM2_STUB)
        with self.assertRaises(SystemExit):
            self.run_all(["--source", "palantir-docs", "--source", "anthropic", "--apply"], Web(site))
        # First source must NOT have applied anything
        self.assertFalse((self.repo / "palantir/docs/foundry/ontology/links.md").exists())

    def test_transient_fetch_failure_is_retried_on_rerun(self):
        docs_repo(self.repo)
        site = docs_site()
        attempts = {"links": 0}

        def flaky_web(url):
            if url == DOCS + "/foundry/ontology/links/":
                attempts["links"] += 1
                if attempts["links"] == 1:
                    return 503, url, "text/html", b"busy"
            status, body = site.get(url, (404, b"not found"))
            return status, url, "text/html", body if isinstance(body, bytes) else body.encode()

        http = common.Http(self.cache / "http", get=flaky_web)
        with contextlib.redirect_stdout(io.StringIO()):
            refresh_all.main(["--cache", str(self.cache), "--date", DATE, "--source", "palantir-docs"],
                             repo=self.repo, http=http)
        fetched1 = {f["url"]: f for f in common.read_jsonl(self.cache / "palantir-docs/fetched.jsonl")}
        self.assertEqual(fetched1[DOCS + "/foundry/ontology/links/"]["state"], "failed")
        self.assertEqual(fetched1[DOCS + "/foundry/ontology/links/"]["status"], 503)
        plan1 = {e["url"]: e["state"] for e in common.read_jsonl(self.cache / "palantir-docs/plan.jsonl")}
        self.assertEqual(plan1[DOCS + "/foundry/ontology/links/"], "new")  # retryable, not stuck failed
        with contextlib.redirect_stdout(io.StringIO()):
            refresh_all.main(["--cache", str(self.cache), "--date", DATE, "--source", "palantir-docs"],
                             repo=self.repo, http=http)
        fetched2 = {f["url"]: f for f in common.read_jsonl(self.cache / "palantir-docs/fetched.jsonl")}
        self.assertEqual(fetched2[DOCS + "/foundry/ontology/links/"]["state"], "ok")
        self.assertEqual(attempts["links"], 2)

    def test_delta_first_defaults_not_compared_and_url_filter(self):
        # Anthropic undated claude.com page is NOT rechecked by default, only with --recheck
        self.assertFalse(anthropic.wants_recheck(None, {"date": None}, {"copied": "2026-12-01"}))
        self.assertTrue(anthropic.wants_recheck(None, {"date": "2026-12-02"}, {"copied": "2026-12-01"}))
        # Undated Anthropic copy is skipped by default, rechecked with --recheck
        u_a = "https://claude.com/resources/articles/u"
        write(self.repo, "anthropic/index/sources.jsonl", common.dump_jsonl([{"url": u_a, "kind": "resource-article", "path": "anthropic/u.md"}]))
        write(self.repo, "anthropic/index/manifest.jsonl", common.dump_jsonl([{"path": "anthropic/u.md", "class": "writing", "source": u_a, "copied": "2026-12-01"}]))
        web_u = Web({anthropic.SITEMAPS[0]: (200, SM0_STUB), anthropic.SITEMAPS[1]: (200, f"<urlset><url><loc>{u_a}</loc></url></urlset>"), anthropic.SITEMAPS[2]: (200, SM2_STUB)})
        self.assertIn("recheck 1", self.run_all(["--source", "anthropic", "--dry-run", "--recheck"], web_u)[1])
        self.cache = self.tmp / "cache-docs"
        # palantir-docs default is delta-first (RECHECK=False), prints not compared: N, --recheck checks all
        docs_repo(self.repo)
        (self.repo / "ci").mkdir()
        shutil.copy2(ROOT / "ci" / "check_palantir.py", self.repo / "ci" / "check_palantir.py")
        write(self.repo, "SHA256SUMS", "")
        code, out = self.run_all(["--source", "palantir-docs", "--dry-run"], Web(docs_site()))
        self.assertEqual(code, 0)
        self.assertIn("not compared: 2", out)
        self.assertIn("palantir-docs diff (dry run): new 1, removed 1", out)
        # --url restricts whole plan including registry() so unrelated removed page is untouched
        # Also verify a trailing-slash-free palantir-docs URL is normalized and found in listed.
        code, out = self.run_all(["--source", "palantir-docs", "--url", DOCS + "/foundry/ontology/links", "--apply"],
                                 Web(docs_site()))
        self.assertTrue((self.repo / "palantir/docs/foundry/ontology/links.md").is_file())
        man = {r["path"]: r for r in common.read_jsonl(self.repo / "palantir/index/manifest.jsonl")}
        self.assertNotIn("publisher_state", man["palantir/docs/foundry/ontology/gone.md"])
        self.assertIn("not run (run ap check or GitHub rust)", out)
        # Note: minimal docs_repo has no decisions/routes/sources files, so --render prints errors; test exit code separately
        self.assertIn("render palantir:", out)

    def test_anthropic_free_path_records_renamed_copy_in_fetch_log(self):
        shutil.copytree(ROOT / "ci" / "fixtures" / "anthropic" / "valid", self.repo, dirs_exist_ok=True)
        (self.repo / "ci").mkdir()
        for name in ("check_palantir.py", "check_anthropic.py"):
            shutil.copy2(ROOT / "ci" / name, self.repo / "ci" / name)
        u1 = "https://www.anthropic.com/news/shared-slug"
        u2 = "https://www.anthropic.com/research/shared-slug"
        sm = (f'<?xml version="1.0"?><urlset>'
              f'<url><loc>{u1}</loc><lastmod>2026-12-02</lastmod></url>'
              f'<url><loc>{u2}</loc><lastmod>2026-12-02</lastmod></url></urlset>')
        web = Web({
            anthropic.SITEMAPS[0]: (200, sm),
            anthropic.SITEMAPS[1]: (200, SM1_STUB),
            anthropic.SITEMAPS[2]: (200, SM2_STUB),
            u1: (200, ARTICLE),
            u2: (200, ARTICLE),
        })
        write(self.repo, "SHA256SUMS", "")
        existing_rel = "anthropic/writing/news/shared-slug.md"
        existing_data = b"---\ntitle: \"Existing\"\n---\n# Existing\n"
        write(self.repo, existing_rel, existing_data)
        man_rows = common.read_jsonl(self.repo / "anthropic/index/manifest.jsonl")
        man_rows.append({"path": existing_rel, "sha256": sha(existing_data), "class": "writing",
                         "source": "https://www.anthropic.com/news/existing-shared", "copied": DATE,
                         "title": "Existing", "former": []})
        common.write_jsonl(self.repo / "anthropic/index/manifest.jsonl", sorted(man_rows, key=lambda r: r["path"]))
        src_rows = common.read_jsonl(self.repo / "anthropic/index/sources.jsonl")
        src_rows.append({"url": "https://www.anthropic.com/news/existing-shared", "kind": "news",
                         "title": "Existing", "date_published": "2026-12-01", "path": existing_rel})
        common.write_jsonl(self.repo / "anthropic/index/sources.jsonl", sorted(src_rows, key=lambda r: r["url"]))
        sm = (f'<?xml version="1.0"?><urlset>'
              f'<url><loc>{u1}</loc><lastmod>2026-12-02</lastmod></url></urlset>')
        web = Web({
            anthropic.SITEMAPS[0]: (200, sm),
            anthropic.SITEMAPS[1]: (200, SM1_STUB),
            anthropic.SITEMAPS[2]: (200, SM2_STUB),
            u1: (200, ARTICLE),
        })
        code, out = self.run_all(["--source", "anthropic", "--apply"], web)
        self.assertEqual(code, 0, out)
        log = {r["url"]: r for r in common.read_jsonl(self.repo / f"anthropic/raw/fetch-logs/refresh-{DATE}-anthropic.jsonl")}
        self.assertEqual(log[u1]["copy"], "anthropic/writing/news/shared-slug-2.md")

    def test_anthropic_known_urls_does_not_leak_stale_module_cache(self):
        write(self.repo, "anthropic/index/sources.jsonl", common.dump_jsonl([
            {"url": "https://www.anthropic.com/news/one", "kind": "news", "path": "a.md"}
        ]))
        c1, _ = self.ctx(anthropic, Web({}))
        self.assertEqual(anthropic.known_urls(c1), {"https://www.anthropic.com/news/one"})
        write(self.repo, "anthropic/index/sources.jsonl", common.dump_jsonl([
            {"url": "https://www.anthropic.com/news/one", "kind": "news", "path": "a.md"},
            {"url": "https://www.anthropic.com/news/two", "kind": "news", "path": "b.md"},
        ]))
        c2, _ = self.ctx(anthropic, Web({}))
        self.assertIn("https://www.anthropic.com/news/two", anthropic.known_urls(c2))

    def test_palantir_docs_in_scope_rejects_translations_and_queries(self):
        self.assertTrue(docs.in_scope(DOCS + "/foundry/ontology/overview/"))
        self.assertFalse(docs.in_scope(DOCS + "/ja/foundry/ontology/overview/"))
        self.assertFalse(docs.in_scope(DOCS + "/foundry/ontology/overview/?foo=1"))

    def test_refresh_all_returns_nonzero_when_youtube_build_or_render_fails(self):
        dl = self.tmp / "dl"
        write(dl, "BBBBBBBBBBB.info.json", json.dumps({"id": "BBBBBBBBBBB", "channel": "Chan", "upload_date": "20261202", "title": "New"}))
        write(self.repo, "tools/youtube_build.py", "import sys; sys.exit(2)\n")
        write(self.repo, "SHA256SUMS", "")
        code, out = self.run_all(["--source", "youtube", "--apply", "--dl", str(dl)], Web({}))
        self.assertNotEqual(code, 0, out)
        self.assertIn("exit 2", out)
        docs_repo(self.repo)
        write(self.repo, "ci/check_palantir.py", "import sys; sys.exit(3)\n")
        self.cache = self.tmp / "cache-render"
        code, out = self.run_all(["--source", "palantir-docs", "--apply"], Web(docs_site()))
        self.assertEqual(code, 1, out)
        self.assertIn("render palantir: exit 3", out)

    def test_blog_url_limit_unreadable_listing_and_bad_200_retry(self):
        p1, p2 = "https://blog.palantir.com/one-post-0123456789ab", "https://blog.palantir.com/two-post-fedcba987654"
        for src in ("palantir-talks", "youtube"):
            with self.assertRaises(SystemExit) as cm, contextlib.redirect_stderr(io.StringIO()):
                self.run_all(["--source", src, "--url", p1, "--dry-run"], Web({}))
            self.assertEqual(cm.exception.code, 2)
        with self.assertRaises(SystemExit) as cm:
            self.run_all(["--source", "palantir-blog", "--dry-run"], Web({blog.SITEMAP: (503, "")}))
        self.assertIn("unreadable", str(cm.exception))
        self.cache, sm, wb = self.tmp / "c-burl", f"<urlset><url><loc>{p1}</loc></url><url><loc>{p2}</loc></url></urlset>", Web({})
        _, out = self.run_all(["--source", "palantir-blog", "--url", p1, "--dry-run"], wb)
        self.assertTrue(p1 in out and p2 not in out and wb.calls == [])
        self.cache, n_sm = self.tmp / "c-sm", [0]
        def flaky_sm(url):
            if url == blog.FEED: return 200, url, "application/xml", b"<rss><channel/></rss>"
            if url == blog.SITEMAP:
                n_sm[0] += 1
                return 200, url, "application/xml", (b"<urlset><url>" if n_sm[0] == 1 else sm.encode())
            return 404, url, "text/html", b""
        with self.assertRaises(SystemExit):
            refresh_all.main(["--cache", str(self.cache), "--date", DATE, "--source", "palantir-blog", "--dry-run"], repo=self.repo, http=common.Http(self.cache / "http", get=flaky_sm))
        with contextlib.redirect_stdout(io.StringIO()):
            refresh_all.main(["--cache", str(self.cache), "--date", DATE, "--source", "palantir-blog", "--dry-run"], repo=self.repo, http=common.Http(self.cache / "http", get=flaky_sm))
        self.assertEqual(n_sm[0], 2)
        self.cache, u, n_h = self.tmp / "c-html", "https://www.anthropic.com/news/widget-eight", [0]
        def flaky_h(url):
            if url == anthropic.SITEMAPS[0]: return 200, url, "application/xml", f"<urlset><url><loc>{u}</loc></url></urlset>".encode()
            if url == anthropic.SITEMAPS[1]: return 200, url, "application/xml", SM1_STUB.encode()
            if url == anthropic.SITEMAPS[2]: return 200, url, "application/xml", SM2_STUB.encode()
            if url != u: return 404, url, "text/html", b""
            n_h[0] += 1; return 200, url, "text/html", (b"<html><body>cut" if n_h[0] == 1 else ARTICLE.encode())
        for _ in range(2):
            with contextlib.redirect_stdout(io.StringIO()):
                refresh_all.main(["--cache", str(self.cache), "--date", DATE, "--source", "anthropic"], repo=self.repo, http=common.Http(self.cache / "http", get=flaky_h))
        self.assertEqual((n_h[0], {c["url"]: c["state"] for c in common.read_jsonl(self.cache / "anthropic/converted.jsonl")}[u]), (2, "ok"))

    def test_bad_200_safe_offline_url_retry_all_sources_and_blog_url_feed(self):
        # Anthropic cut-off 200: --offline and --url <other> must not crash; plain rerun retries -> ok
        u1, u2 = "https://www.anthropic.com/news/cut-one", "https://www.anthropic.com/news/other-two"
        n_a, sm_a = [0], f"<urlset><url><loc>{u1}</loc></url><url><loc>{u2}</loc></url></urlset>".encode()
        def web_a(url):
            if url == anthropic.SITEMAPS[0]: return 200, url, "application/xml", sm_a
            if url == anthropic.SITEMAPS[1]: return 200, url, "application/xml", SM1_STUB.encode()
            if url == anthropic.SITEMAPS[2]: return 200, url, "application/xml", SM2_STUB.encode()
            if url == u1: n_a[0] += 1; return 200, url, "text/html", (b"<html><body>cut" if n_a[0] == 1 else ARTICLE.encode())
            return (200, url, "text/html", ARTICLE.encode()) if url == u2 else (404, url, "text/html", b"")
        def run(args, fn):
            with contextlib.redirect_stdout(io.StringIO()):
                return refresh_all.main(["--cache", str(self.cache), "--date", DATE] + args, repo=self.repo, http=common.Http(self.cache / "http", get=fn, offline="--offline" in args))
        self.cache = self.tmp / "r-a"
        run(["--source", "anthropic"], web_a)
        run(["--source", "anthropic", "--offline"], web_a)
        run(["--source", "anthropic", "--url", u2], web_a)
        run(["--source", "anthropic"], web_a)
        self.assertEqual((n_a[0], {c["url"]: c["state"] for c in common.read_jsonl(self.cache / "anthropic/converted.jsonl")}[u1]), (2, "ok"))
        # palantir-docs: no __NEXT_DATA__ retries -> ok; __NEXT_DATA__ with no markdown stays failed
        self.cache, n_d, ds = self.tmp / "r-d", {"bad": 0, "nomd": 0}, docs_site()
        u_bad, u_nomd = DOCS + "/foundry/ontology/links/", DOCS + "/foundry/ontology/nomd/"
        ds[DOCS + "/foundry/ontology/overview/"] = (200, next_page({"sidebarNavProps": [link(DOCS + "/foundry/ontology/overview/", "O"), link(u_bad, "L"), link(u_nomd, "N")]}))
        good_doc = ds[u_bad][1]
        def web_d(url):
            if url == u_bad: n_d["bad"] += 1; return 200, url, "text/html", (b"<html><body>cut" if n_d["bad"] == 1 else good_doc)
            if url == u_nomd: n_d["nomd"] += 1; return 200, url, "text/html", next_page({})
            s, b = ds.get(url, (404, b"")); return s, url, "text/html", b if isinstance(b, bytes) else b.encode()
        run(["--source", "palantir-docs"], web_d); run(["--source", "palantir-docs"], web_d)
        dc = {c["url"]: c["state"] for c in common.read_jsonl(self.cache / "palantir-docs/converted.jsonl")}
        self.assertEqual((n_d["bad"], dc[u_bad], n_d["nomd"], dc[u_nomd]), (2, "ok", 1, "failed"))
        # palantir-blog: cut-off Wayback 200 retries -> ok; --url feed-only post -> new (rss)
        self.cache, p_cut, p_rss = self.tmp / "r-b", "https://blog.palantir.com/cut-0123456789ab", "https://blog.palantir.com/rss-fedcba987654"
        n_b, good_b = [0], '<html><head><script type="application/ld+json">{"datePublished":"2026-12-01T00:00:00Z"}</script></head><body><article><h1 data-testid="storyTitle" id="a">T</h1><p id="b">Body</p></article></body></html>'
        feed_xml = f'<rss xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:dc="http://purl.org/dc/elements/1.1/"><channel><item><title>R</title><link>{p_rss}</link><dc:creator>P</dc:creator><pubDate>Tue, 01 Dec 2026 10:00:00 GMT</pubDate><content:encoded><![CDATA[<p>Feed</p>]]></content:encoded></item></channel></rss>'
        def web_b(url):
            if url == blog.SITEMAP: return 200, url, "application/xml", f"<urlset><url><loc>{p_cut}</loc></url></urlset>".encode()
            if url == blog.FEED: return 200, url, "application/xml", feed_xml.encode()
            if url == f"https://web.archive.org/web/2026id_/{p_cut}":
                n_b[0] += 1; return 200, url, "text/html", (b"<html><body><article><p>cut" if n_b[0] == 1 else good_b.encode())
            return 404, url, "text/html", b""
        run(["--source", "palantir-blog"], web_b); run(["--source", "palantir-blog"], web_b)
        self.assertEqual((n_b[0], {f["url"]: f["state"] for f in common.read_jsonl(self.cache / "palantir-blog/fetched.jsonl")}[p_cut]), (2, "ok"))
        self.cache = self.tmp / "r-b-rss"
        run(["--source", "palantir-blog", "--url", p_rss], web_b)
        self.assertEqual(common.read_jsonl(self.cache / "palantir-blog/plan.jsonl")[0]["state"], "new")
        self.assertEqual(common.read_jsonl(self.cache / "palantir-blog/fetched.jsonl")[0]["route"], "rss")

    def test_offline_invalidate_keeps_cache_and_empty_200_retries(self):
        # 1. --offline discover over cached truncated sitemap stops without deleting file or .meta.json
        self.cache = self.tmp / "c-off"
        sm_p = self.cache / "anthropic/discover/www.anthropic.com-sitemap.xml"
        sm_m = sm_p.with_name(sm_p.name + ".meta.json")
        raw_sm = b"<urlset><url>"
        write(self.cache, "anthropic/discover/www.anthropic.com-sitemap.xml", raw_sm)
        raw_m = json.dumps({"url": anthropic.SITEMAPS[0], "status": 200, "bytes": len(raw_sm)})
        write(self.cache, "anthropic/discover/www.anthropic.com-sitemap.xml.meta.json", raw_m)
        with self.assertRaises(SystemExit), contextlib.redirect_stdout(io.StringIO()):
            refresh_all.main(["--cache", str(self.cache), "--date", DATE, "--source", "anthropic", "--step", "discover", "--offline"], repo=self.repo, http=common.Http(self.cache / "http", get=Web({}), offline=True))
        self.assertEqual((sm_p.read_bytes(), sm_m.read_text()), (raw_sm, raw_m))
        hp, d2, orig, n_u = common.Http(self.cache / "http", get=Web({"https://x.example/z": (200, "z")})), self.tmp / "z.html", pathlib.Path.unlink, [0]
        hp.fetch("https://x.example/z", d2); pathlib.Path.unlink = lambda p, *a, **k: (_ for _ in ()).throw(OSError("boom")) if (n_u.__setitem__(0, n_u[0] + 1) or n_u[0] == 2) else orig(p, *a, **k)
        try: self.assertRaises(OSError, hp.invalidate, d2)
        finally: pathlib.Path.unlink = orig
        n0 = hp.requests; hp.fetch("https://x.example/z", d2); self.assertEqual(hp.requests, n0 + 1)
        # 2. Empty 200 body retries on rerun for both anthropic and palantir-docs
        u_a, n_a = "https://www.anthropic.com/news/empty-one", [0]
        def wa(url):
            if url == anthropic.SITEMAPS[0]: return 200, url, "application/xml", f"<urlset><url><loc>{u_a}</loc></url></urlset>".encode()
            if url == anthropic.SITEMAPS[1]: return 200, url, "application/xml", SM1_STUB.encode()
            if url == anthropic.SITEMAPS[2]: return 200, url, "application/xml", SM2_STUB.encode()
            if url != u_a: return 404, url, "text/html", b""
            n_a[0] += 1; return 200, url, "text/html", (b"" if n_a[0] == 1 else ARTICLE.encode())
        self.cache = self.tmp / "c-ea"
        for _ in range(2):
            with contextlib.redirect_stdout(io.StringIO()):
                refresh_all.main(["--cache", str(self.cache), "--date", DATE, "--source", "anthropic"], repo=self.repo, http=common.Http(self.cache / "http", get=wa))
        self.assertEqual((n_a[0], {f["url"]: f["state"] for f in common.read_jsonl(self.cache / "anthropic/fetched.jsonl")}[u_a]), (2, "ok"))
        self.cache, ds, n_d = self.tmp / "c-ed", docs_site(), [0]
        u_d = DOCS + "/foundry/ontology/links/"
        def wd(url):
            if url == u_d: n_d[0] += 1; return 200, url, "text/html", (b"" if n_d[0] == 1 else ds[u_d][1])
            s, b = ds.get(url, (404, b"")); return s, url, "text/html", b if isinstance(b, bytes) else b.encode()
        for _ in range(2):
            with contextlib.redirect_stdout(io.StringIO()):
                refresh_all.main(["--cache", str(self.cache), "--date", DATE, "--source", "palantir-docs"], repo=self.repo, http=common.Http(self.cache / "http", get=wd))
        self.assertEqual((n_d[0], {f["url"]: f["state"] for f in common.read_jsonl(self.cache / "palantir-docs/fetched.jsonl")}[u_d]), (2, "ok"))

    def test_blog_transient_retries_feed_listing_stop_and_docs_fallback_gone(self):
        p = "https://blog.palantir.com/retry-0123456789ab"
        sm = f"<urlset><url><loc>{p}</loc></url></urlset>".encode()
        wb = f"https://web.archive.org/web/2026id_/{p}"
        good_b = b'<html><head><script type="application/ld+json">{"datePublished":"2026-12-01T00:00:00Z"}</script></head><body><article><h1 data-testid="storyTitle" id="a">T</h1><p id="b">Body</p></article></body></html>'
        feed_ok = b"<rss><channel/></rss>"
        def run(args, fn):
            with contextlib.redirect_stdout(io.StringIO()):
                return refresh_all.main(["--cache", str(self.cache), "--date", DATE] + args, repo=self.repo, http=common.Http(self.cache / "http", get=fn, offline="--offline" in args))
        def mk(robots=200, snap=(200, good_b), feed=(200, feed_ok), sm_st=(200, sm)):
            def fn(url):
                if url == blog.SITEMAP: return sm_st[0], url, "application/xml", sm_st[1]
                if url == blog.FEED: return feed[0], url, "application/xml", feed[1]
                if url == "https://web.archive.org/robots.txt": return robots, url, "text/plain", b""
                return (snap[0], url, "text/html", snap[1]) if url == wb else (404, url, "text/html", b"")
            return fn
        # 1. Blog fetch_one transient retries: archive robots 503, --offline first, snapshot 404 + feed 503
        for tag, first_args, first_fn in (
            ("rob", ["--source", "palantir-blog"], mk(robots=503)),
            ("off", ["--source", "palantir-blog", "--url", p, "--offline"], mk()),
            ("s404f503", ["--source", "palantir-blog", "--url", p], mk(snap=(404, b""), feed=(503, b""))),
        ):
            self.cache = self.tmp / f"b-{tag}"
            run(first_args, first_fn)
            run(["--source", "palantir-blog"], mk())
            self.assertEqual({f["url"]: f["state"] for f in common.read_jsonl(self.cache / "palantir-blog/fetched.jsonl")}[p], "ok", tag)
        # Snapshot 404 + valid feed without post stays plain failed (not retryable)
        self.cache = self.tmp / "b-perm"
        run(["--source", "palantir-blog"], mk(snap=(404, b"")))
        self.assertNotIn("retryable", common.read_jsonl(self.cache / "palantir-blog/fetched.jsonl")[0])
        # 2. Blog discover: feed 503 and cut-off feed 200 stop; rerun with same cache succeeds
        for tag, bad in (("f503", (503, b"")), ("f403", (403, b"")), ("fcut", (200, b"<rss><channel"))):
            self.cache = self.tmp / f"d-{tag}"
            with self.assertRaises(SystemExit) as cm: run(["--source", "palantir-blog", "--dry-run"], mk(feed=bad))
            self.assertIn("feed unreadable", str(cm.exception))
            run(["--source", "palantir-blog", "--dry-run"], mk())
            self.assertIn(p, [i["url"] for i in common.read_jsonl(self.cache / "palantir-blog/discovered.jsonl")])
        # 3. palantir-docs section fallback 404/410 skips cleanly; fallback 503 and queue 404 abort
        docs_repo(self.repo)
        gone_u1, gone_u2 = DOCS + "/foundry/retired/a/", DOCS + "/foundry/retired/b/"
        rows = common.read_jsonl(self.repo / "palantir/index/pages.jsonl") + [{"url": gone_u1, "path": "palantir/docs/foundry/retired/a.md", "section": "foundry/retired"}, {"url": gone_u2, "path": "palantir/docs/foundry/retired/b.md", "section": "foundry/retired"}]
        common.write_jsonl(self.repo / "palantir/index/pages.jsonl", rows)
        for tag, st in (("404", 404), ("410", 410)):
            self.cache = self.tmp / f"fb-{tag}"
            run(["--source", "palantir-docs", "--dry-run"], Web({**docs_site(), gone_u1: (st, ""), gone_u2: (st, "")}))
            self.assertEqual({e["url"]: e["state"] for e in common.read_jsonl(self.cache / "palantir-docs/plan.jsonl")}[gone_u1], "unlisted")
        for tag, over in (("fb503", {gone_u1: (503, ""), gone_u2: (503, "")}), ("q404", {DOCS + "/foundry/ontology/overview/": (404, "")})):
            self.cache = self.tmp / f"fb-{tag}"
            with self.assertRaises(SystemExit): run(["--source", "palantir-docs", "--dry-run"], Web({**docs_site(), **over}))


class TestWhole126Mends(Base):
    def _rw(self, pages):
        class RW(Web):
            def __call__(self, url):
                self.calls.append(url)
                if url in self.pages:
                    v = self.pages[url]
                    b = v[1]
                    b = b if isinstance(b, bytes) else b.encode("utf-8")
                    return v[0], (v[2] if len(v) > 2 else url), "text/html", b
                return 404, url, "text/html", b"nf"
        return RW(pages)

    def _p(self, md, title, slug, side=(), bar=("/foundry/ontology/overview/",)):
        return next_page(dict(navBarProps={"items": [link(u, u) for u in bar]},
                              sidebarNavProps={"items": [link(u, u) for u in side]},
                              markdown=md, metadata={"data": {"pageTitle": title, "slug": slug}}))

    def _api_section_repo(self):
        docs_repo(self.repo)
        pg = common.read_jsonl(self.repo / "palantir/index/pages.jsonl")
        m = common.read_jsonl(self.repo / "palantir/index/manifest.jsonl")
        for i in range(5):
            n = f"p{i}"
            rel = f"palantir/docs/foundry/api/{n}.md"
            d = (docs.pages().front_matter(n, f"/foundry/api/{n}/", "2026-11-01") + f"# {n}\n").encode("utf-8")
            write(self.repo, rel, d)
            u = f"{DOCS}/foundry/api/{n}/"
            pg.append({"url": u, "section": "foundry/api", "title": n, "path": rel})
            m.append({"path": rel, "sha256": sha(d), "class": "documentation", "source": u, "copied": "2026-11-01", "title": n, "former": []})
        common.write_jsonl(self.repo / "palantir/index/pages.jsonl", sorted(pg, key=lambda r: r["url"]))
        common.write_jsonl(self.repo / "palantir/index/manifest.jsonl", sorted(m, key=lambda r: r["path"]))

    def test_m1_dead_fallback_section_marks_unlisted_not_removed_and_partial_hit_reaches(self):
        self._api_section_repo()
        # Case A: first two known pages return 404 -> ALL 5 stay unlisted, none removed
        w = dict(docs_site())
        for i in range(2, 5):
            w[f"{DOCS}/foundry/api/p{i}/"] = (200, self._p(f"# p{i}\n", f"p{i}", f"/foundry/api/p{i}/", side=[f"/foundry/api/p{j}/" for j in range(2, 5)]))
        self.cache = self.tmp / "m1-all-gone"
        self.run_all(["--source", "palantir-docs", "--dry-run"], self._rw(w))
        states = {e["url"]: e["state"] for e in common.read_jsonl(self.cache / "palantir-docs/plan.jsonl")}
        for i in range(5):
            self.assertEqual(states[f"{DOCS}/foundry/api/p{i}/"], "unlisted")
        # Neighbor Case B: try 1 returns 404, try 2 returns 200 listing p2..p4 -> p0,p1 removed, p2..p4 NOT removed
        w2 = dict(docs_site())
        w2[f"{DOCS}/foundry/api/p1/"] = (200, self._p("# p1\n", "p1", "/foundry/api/p1/", side=[f"/foundry/api/p{j}/" for j in range(1, 5)]))
        self.cache = self.tmp / "m1-second-lives"
        self.run_all(["--source", "palantir-docs", "--dry-run"], self._rw(w2))
        states2 = {e["url"]: e["state"] for e in common.read_jsonl(self.cache / "palantir-docs/plan.jsonl")}
        self.assertEqual(states2[f"{DOCS}/foundry/api/p0/"], "removed")
        for i in range(1, 5):
            self.assertNotIn(states2.get(f"{DOCS}/foundry/api/p{i}/"), ("removed", "unlisted"))

    def test_m2_copied_docs_page_redirect_fails_without_overwriting(self):
        docs_repo(self.repo)
        (self.repo / "ci").mkdir(exist_ok=True)
        shutil.copy2(ROOT / "ci" / "check_palantir.py", self.repo / "ci" / "check_palantir.py")
        write(self.repo, "SHA256SUMS", "")
        target = self.repo / "palantir/docs/foundry/ontology/objects.md"
        before = target.read_text(encoding="utf-8")
        w = dict(docs_site())
        w[DOCS + "/foundry/ontology/objects/"] = (200, w[DOCS + "/foundry/ontology/overview/"][1], DOCS + "/foundry/ontology/overview/")
        self.cache = self.tmp / "m2"
        self.run_all(["--source", "palantir-docs", "--url", DOCS + "/foundry/ontology/objects/", "--apply"], self._rw(w))
        conv = {c["url"]: c for c in common.read_jsonl(self.cache / "palantir-docs/converted.jsonl")}
        rec = conv[DOCS + "/foundry/ontology/objects/"]
        self.assertEqual(rec["state"], "failed")
        self.assertIn("overview", rec["reason"])
        self.assertEqual(target.read_text(encoding="utf-8"), before)

    def test_m3_empty_and_out_of_scope_sitemaps_abort_and_invalidate(self):
        TestAnthropic.fixture(self)
        for tag, body in (
            ("empty", "<urlset></urlset>"),
            ("oos", "<urlset><url><loc>https://claude.com/pricing</loc></url></urlset>"),
        ):
            self.cache = self.tmp / f"m3-{tag}"
            pages = {sm: (200, body) for sm in anthropic.SITEMAPS}
            with self.assertRaises(SystemExit) as cm:
                self.run_all(["--source", "anthropic", "--dry-run"], self._rw(pages))
            self.assertIn("no pages in scope", str(cm.exception))
            for sm in anthropic.SITEMAPS:
                host = sm.split("/")[2]
                self.assertFalse((self.cache / "anthropic/discover" / f"{host}-sitemap.xml.meta.json").exists())

    def test_m4_new_docs_url_redirect_and_chain_no_duplicate_path(self):
        docs_repo(self.repo)
        L = DOCS + "/foundry/ontology/links/"
        w = dict(docs_site())
        side = ["/foundry/ontology/overview/", "/foundry/ontology/objects/", "/foundry/ontology/links/", "/foundry/ontology/links-old/", "/foundry/ontology/links-older/"]
        w[DOCS + "/foundry/ontology/overview/"] = (200, self._p("# Ontology\n\nThe ontology.\n", "Documentation | Ontology > Overview", "/foundry/ontology/overview/", side=side))
        w[DOCS + "/foundry/"] = (200, self._p("# F\n", "F", "/foundry/", side=side))
        w[DOCS + "/foundry/ontology/links-old/"] = (200, w[L][1], L)
        w[DOCS + "/foundry/ontology/links-older/"] = (200, w[L][1], L)
        self.cache = self.tmp / "m4"
        self.run_all(["--source", "palantir-docs", "--apply"], self._rw(w))
        paths = [r["path"] for r in common.read_jsonl(self.repo / "palantir/index/pages.jsonl") if r.get("path")]
        self.assertEqual(len(paths), len(set(paths)), paths)
        conv = {c["url"]: c for c in common.read_jsonl(self.cache / "palantir-docs/converted.jsonl")}
        self.assertEqual(conv[DOCS + "/foundry/ontology/links-old/"]["state"], "failed")
        self.assertIn("links", conv[DOCS + "/foundry/ontology/links-old/"]["reason"])

    def test_m5_convert_exception_is_per_page_retryable(self):
        TestAnthropic.fixture(self)
        site = TestAnthropic.site(TestAnthropic)
        bad_url = "https://www.anthropic.com/news/widget-nine"
        site[anthropic.SITEMAPS[0]] = (
            200,
            site[anthropic.SITEMAPS[0]][1].replace("</urlset>", f"<url><loc>{bad_url}</loc></url></urlset>"),
        )
        site[bad_url] = (200, ARTICLE.replace("Widget Eight", "Widget Nine"))
        orig_page = anthropic.html().page
        calls = {"n": 0}
        class FlakyHtml:
            def page(self, cu, raw, date, route="direct"):
                if cu == bad_url and calls["n"] == 0:
                    calls["n"] += 1
                    raise TypeError("boom in parser")
                return orig_page(cu, raw, date, route)
        saved_html = anthropic.html
        try:
            anthropic.html = lambda: FlakyHtml()
            self.cache = self.tmp / "m5"
            self.run_all(["--source", "anthropic"], self._rw(site))
            conv = {c["url"]: c for c in common.read_jsonl(self.cache / "anthropic/converted.jsonl")}
            self.assertEqual(conv[bad_url]["state"], "failed")
            self.assertTrue(conv[bad_url].get("retryable"))
            # Rerun with same cache succeeds once parser stops raising
            self.run_all(["--source", "anthropic"], self._rw(site))
            conv2 = {c["url"]: c for c in common.read_jsonl(self.cache / "anthropic/converted.jsonl")}
            self.assertEqual(conv2[bad_url]["state"], "ok")
        finally:
            anthropic.html = saved_html

    def test_m6_corrupt_meta_and_atomic_write(self):
        docs_repo(self.repo)
        self.cache = self.tmp / "m6"
        w = self._rw(docs_site())
        hp = common.Http(self.cache / "http", get=w)
        dest = self.cache / "http/p.html"
        hp.fetch(DOCS + "/foundry/", dest)
        meta_path = dest.with_name(dest.name + ".meta.json")
        meta_path.write_bytes(b"{trunc")
        # Offline treats corrupt meta as absent (None)
        hp_off = common.Http(self.cache / "http", get=w, offline=True)
        self.assertIsNone(hp_off.fetch(DOCS + "/foundry/", dest))
        # Online refetches and repairs meta atomically
        rec = hp.fetch(DOCS + "/foundry/", dest)
        self.assertEqual(rec["status"], 200)
        self.assertEqual(json.loads(meta_path.read_text(encoding="utf-8"))["status"], 200)
        # Corrupt cache jsonl names the file path in the error
        bad_jl = self.cache / "palantir-docs/fetched.jsonl"
        bad_jl.parent.mkdir(parents=True, exist_ok=True)
        bad_jl.write_bytes(b"{bad")
        with self.assertRaises(ValueError) as cm:
            common.read_jsonl(bad_jl)
        self.assertIn("fetched.jsonl", str(cm.exception))

    def test_m7_empty_anthropic_page_refused_as_failed_retryable(self):
        h = anthropic.html()
        cases = (
            ("https://claude.com/customers/acme", b'<html><body><div id="root"></div></body></html>'),
            ("https://claude.dev/blog/x/", b'<html><body><div id="root"></div></body></html>'),
            # Defect #1: <title> present on JS shell must not bypass empty-page check via "# <title>"
            ("https://claude.com/customers/acme", b'<html><head><title>Acme | Claude</title></head><body><div id="root"></div></body></html>'),
            ("https://claude.dev/blog/x/", b'<html><head><title>Post</title></head><body><div id="root"></div></body></html>'),
            # Defects #2 & #7: empty/JS shell on anthropic.com/news/* must be retryable failed (not excluded / TypeError)
            ("https://www.anthropic.com/news/widget", b'<html><head><title>Widget | Anthropic</title></head><body><div id="root"></div></body></html>'),
            ("https://www.anthropic.com/news/widget", b'<html><body><div id="root"></div></body></html>'),
            # Unclosed <title> must not raise AttributeError
            ("https://claude.dev/blog/x/", b'<html><head><title>Unclosed</head><body></body></html>'),
        )
        for u, body in cases:
            res = h.page(u, body, DATE)
            self.assertEqual(res["state"], "failed", (u, body, res))
            self.assertTrue(res.get("retryable"), (u, body, res))

    def test_adversary_cache_and_listing_guards(self):
        import types
        docs_repo(self.repo)
        self.cache = self.tmp / "adv"
        w = self._rw(docs_site())
        hp = common.Http(self.cache / "http", get=w)
        dest = self.cache / "http/p.html"
        hp.fetch(DOCS + "/foundry/", dest)
        meta_path = dest.with_name(dest.name + ".meta.json")
        # Defect #10: orphan meta (200 with missing body)
        dest.unlink()
        hp_off = common.Http(self.cache / "http", get=w, offline=True)
        self.assertIsNone(hp_off.fetch(DOCS + "/foundry/", dest))
        self.assertEqual(hp.fetch(DOCS + "/foundry/", dest)["status"], 200)
        self.assertTrue(dest.is_file())
        # Defect #11: non-int status in meta
        meta_path.write_text('{"status": "200"}', encoding="utf-8")
        self.assertIsNone(hp_off.fetch(DOCS + "/foundry/", dest))
        # Defect #12: invalid UTF-8 and non-dict row in read_jsonl
        bad_utf8 = self.cache / "palantir-docs/bad_utf8.jsonl"
        bad_utf8.parent.mkdir(parents=True, exist_ok=True)
        bad_utf8.write_bytes(b"\xff\xfe")
        with self.assertRaises(ValueError) as cm:
            common.read_jsonl(bad_utf8)
        self.assertIn("bad_utf8.jsonl", str(cm.exception))
        bad_row = self.cache / "palantir-docs/bad_row.jsonl"
        bad_row.write_text("[]\n", encoding="utf-8")
        with self.assertRaises(ValueError) as cm2:
            common.read_jsonl(bad_row)
        self.assertIn("bad_row.jsonl:1", str(cm2.exception))
        # Defect #9: listing.json with wrong JSON types does not crash diff()
        listing_path = self.cache / "palantir-docs/listing.json"
        listing_path.write_text("[]", encoding="utf-8")
        ctx = types.SimpleNamespace(dir=self.cache / "palantir-docs", repo=self.repo, source=docs, urls=None, recheck=False, recheck_all=False, dry_run=False, show=5, say=lambda *a, **k: None, http=hp_off)
        common.write_jsonl(ctx.dir / "discovered.jsonl", [])
        self.assertIsInstance(common.diff(ctx), list)
        listing_path.write_text('{"complete": true, "incomplete_sections": "foundry/api"}', encoding="utf-8")
        self.assertIsInstance(common.diff(ctx), list)

    def test_adversary_removed_rows_not_flipped_and_self_sidebar_incomplete(self):
        docs_repo(self.repo)
        pg = common.read_jsonl(self.repo / "palantir/index/pages.jsonl")
        man = common.read_jsonl(self.repo / "palantir/index/manifest.jsonl")
        for i in range(4):
            rel = f"palantir/docs/foundry/api/p{i}.md"
            data = (docs.pages().front_matter(f"p{i}", f"/foundry/api/p{i}/", "2026-11-01") + f"# p{i}\n").encode()
            write(self.repo, rel, data)
            u = f"{DOCS}/foundry/api/p{i}/"
            pg.append({"url": u, "section": "foundry/api", "title": f"p{i}", "path": rel})
            row = {"path": rel, "sha256": sha(data), "class": "documentation", "source": u, "copied": "2026-11-01", "title": f"p{i}", "former": []}
            if i < 2:
                row["publisher_state"] = "removed"
            man.append(row)
        common.write_jsonl(self.repo / "palantir/index/pages.jsonl", sorted(pg, key=lambda r: r["url"]))
        common.write_jsonl(self.repo / "palantir/index/manifest.jsonl", sorted(man, key=lambda r: r["path"]))
        # p0,p1 already removed (404); p2 answers with self-only sidebar (missing p3) -> p2,p3 must stay incomplete (unlisted)
        w = dict(docs_site())
        w[f"{DOCS}/foundry/api/p2/"] = (200, next_page(dict(navBarProps={"items": []}, sidebarNavProps={"items": [link("p2", "/foundry/api/p2/")]}, markdown="# p2\n", metadata={"data": {"pageTitle": "p2", "slug": "/foundry/api/p2/"}})))
        self.run_all(["--source", "palantir-docs"], self._rw(w))
        plan = {r["url"]: r["state"] for r in common.read_jsonl(self.cache / "palantir-docs/plan.jsonl")}
        # Previously removed rows are excluded from fallback tries and must not flip removed -> unlisted
        self.assertEqual(plan.get(f"{DOCS}/foundry/api/p3/"), "unlisted")

    def test_atomic_write_preserves_mode_or_0644(self):
        new_f = self.tmp / "new_mode.txt"
        common.atomic_write_text(new_f, "a\n")
        self.assertEqual(new_f.stat().st_mode & 0o777, 0o644)

        f644 = self.tmp / "keep_644.jsonl"
        f644.write_text("{}\n", encoding="utf-8")
        f644.chmod(0o644)
        common.write_jsonl(f644, [{"k": 1}])
        self.assertEqual(f644.stat().st_mode & 0o777, 0o644)

        f640 = self.tmp / "keep_640.bin"
        f640.write_bytes(b"old")
        f640.chmod(0o640)
        common.atomic_write_bytes(f640, b"new")
        self.assertEqual(f640.stat().st_mode & 0o777, 0o640)

    def test_slug_collision_without_redirect_reports_failed_with_owner(self):
        docs_repo(self.repo)
        ov_url = f"{DOCS}/foundry/ontology/overview/"
        ov_path = self.repo / "palantir/docs/foundry/ontology/overview.md"
        ov_before = ov_path.read_bytes()
        alias_slug_url = f"{DOCS}/foundry/ontology/alias-slug/"
        a_url = f"{DOCS}/foundry/ontology/links-a/"
        b_url = f"{DOCS}/foundry/ontology/links-b/"
        side = ["/foundry/ontology/overview/", "/foundry/ontology/objects/", "/foundry/ontology/links/",
                "/foundry/ontology/alias-slug/", "/foundry/ontology/links-a/", "/foundry/ontology/links-b/"]
        w = dict(docs_site())
        w[f"{DOCS}/foundry/"] = (200, next_page(dict(navBarProps={"items": [link("o", "/foundry/ontology/overview/")]}, sidebarNavProps={"items": [link(u, u) for u in side]}, markdown="# F\n", metadata={"data": {"pageTitle": "F", "slug": "/foundry/"}})))
        w[ov_url] = (200, next_page(dict(navBarProps={"items": [link("o", "/foundry/ontology/overview/")]}, sidebarNavProps={"items": [link(u, u) for u in side]}, markdown="# Ontology\n\nThe ontology.\n", metadata={"data": {"pageTitle": "Documentation | Ontology > Overview", "slug": "/foundry/ontology/overview/"}})))
        # Non-redirecting new URL whose slug collides with copied overview.md
        w[alias_slug_url] = (200, next_page(dict(navBarProps={"items": []}, sidebarNavProps={"items": []}, markdown="# Wrong Body\n", metadata={"data": {"pageTitle": "Wrong", "slug": "/foundry/ontology/overview/"}})))
        # Two non-redirecting new URLs sharing slug /foundry/ontology/links-shared/
        w[a_url] = (200, next_page(dict(navBarProps={"items": []}, sidebarNavProps={"items": []}, markdown="# Body A\n", metadata={"data": {"pageTitle": "A", "slug": "/foundry/ontology/links-shared/"}})))
        w[b_url] = (200, next_page(dict(navBarProps={"items": []}, sidebarNavProps={"items": []}, markdown="# Body B\n", metadata={"data": {"pageTitle": "B", "slug": "/foundry/ontology/links-shared/"}})))

        _, out = self.run_all(["--source", "palantir-docs", "--apply"], self._rw(w))
        self.assertIn("failed 2", out)
        # Original overview.md untouched
        self.assertEqual(ov_path.read_bytes(), ov_before)
        # alias-slug reported as failed with owner overview/
        conv = {c["url"]: c for c in common.read_jsonl(self.cache / "palantir-docs/converted.jsonl")}
        self.assertEqual(conv[alias_slug_url]["state"], "failed")
        self.assertEqual(conv[alias_slug_url]["reason"], f"path taken by {ov_url}")
        # links-a added with Body A (not clobbered by Body B); links-b failed with owner links-a/
        shared_file = self.repo / "palantir/docs/foundry/ontology/links-shared.md"
        self.assertTrue(shared_file.is_file())
        self.assertIn("# Body A", shared_file.read_text(encoding="utf-8"))
        self.assertNotIn("# Body B", shared_file.read_text(encoding="utf-8"))
        self.assertEqual(conv[b_url]["state"], "failed")
        self.assertEqual(conv[b_url]["reason"], f"path taken by {a_url}")
        # No duplicate paths in pages.jsonl
        paths = [r["path"] for r in common.read_jsonl(self.repo / "palantir/index/pages.jsonl") if r.get("path")]
        self.assertEqual(len(paths), len(set(paths)), paths)
        # Rerun with same cache does not leave either colliding URL as new
        self.run_all(["--source", "palantir-docs"], self._rw(w))
        plan2 = {r["url"]: r for r in common.read_jsonl(self.cache / "palantir-docs/plan.jsonl")}
        self.assertEqual(plan2[alias_slug_url]["state"], "failed")
        self.assertEqual(plan2[b_url]["state"], "failed")
        # Direct apply_plan call with colliding converted.jsonl record reports failed + owner and omits ok fetch_log
        import types
        ctx = types.SimpleNamespace(repo=self.repo, dir=self.cache / "palantir-docs", source=docs, date=DATE, dry_run=False, show=5, say=lambda *a, **k: None)
        msgs = []
        ctx.say = msgs.append
        common.write_jsonl(ctx.dir / "converted.jsonl", [
            {"url": alias_slug_url, "state": "ok", "rel": "palantir/docs/foundry/ontology/overview.md",
             "written": ["palantir/docs/foundry/ontology/overview.md"], "title": "Wrong"}
        ])
        (ctx.dir / "out/palantir/docs/foundry/ontology").mkdir(parents=True, exist_ok=True)
        (ctx.dir / "out/palantir/docs/foundry/ontology/overview.md").write_bytes(b"bad")
        docs.apply_plan(ctx, [{"url": alias_slug_url, "state": "new", "copy": "palantir/docs/foundry/ontology/overview.md"}])
        self.assertTrue(any(f"path taken by {ov_url}" in m for m in msgs), msgs)
        self.assertEqual(ov_path.read_bytes(), ov_before)


if __name__ == "__main__":
    unittest.main()
