"""Fetch pages of the publisher's documentation, turn them into copies, compare copies with the publisher.

  python3 -I -B tools/pages.py fetch --urls <file> --out <dir> --scrapling <program> [--pause <seconds>]
  python3 -I -B tools/pages.py extract --raw <dir> --out <dir> --date <YYYY-MM-DD>
  python3 -I -B tools/pages.py compare --manifest <file> --raw <dir>
  python3 -I -B tools/pages.py releases --raw <dir> --out <dir> --date <YYYY-MM-DD>
  python3 -I -B tools/pages.py api --raw <dir> --out <dir> --date <YYYY-MM-DD>
  python3 -I -B tools/pages.py site --input <html-file> --url <url> --out <md-file> --date <YYYY-MM-DD>
  python3 -I -B tools/pages.py community --input <json-file> --out <md-file> --date <YYYY-MM-DD> [--mode staff|op-only|all]
  python3 -I -B tools/pages.py blog --input <html-or-rss-file> --url <post-url> --out <md-file> --date <YYYY-MM-DD> [--via <raw-url>] [--rss]

fetch     runs `<program> extract get <url> <out>/palantir/raw/pages/<path>.html --timeout 40` for each
          URL of the file (one a line) and appends one line {url, state, bytes, sha256, fetched_at} to
          <out>/fetch.jsonl. <path> is the URL's path after /docs/, a final slash dropped. The program is
          the only one this tool starts; the tool sends no header, cookie or account of its own.
extract   reads from each <raw>/palantir/raw/pages/**/*.html the JSON of the script element
          __NEXT_DATA__ and writes <out>/palantir/docs/<slug>.md: a front matter, then the page's own
          Markdown unchanged. It never overwrites a file. Lines on standard output, paths relative to
          <raw> (the page) or <out> (the copy):
            exists <copy>             the copy's path is taken; nothing was written
            slug_differs <page> <slug>  the slug's path is not the page's own path; the copy is at the slug
            no_markdown <page>        no element, Markdown, title or usable slug; no copy
compare   for each manifest record of class documentation with a source, prints one JSON line
          {source, path, state, detector}; state is not_fetched, gone, not_comparable, same or differs.
          It writes nothing.
releases  renders pageProps.releases JSON from <raw>/palantir/raw/pages/**/*.html into
          <out>/palantir/docs/<page-path>.md with each entry's text unchanged. Never overwrites.
api       renders a REST API reference page from <raw>/palantir/raw/pages/**/*.html into
          <out>/palantir/docs/<page-path>.md: a page of Markdown unchanged; an endpoint (or another
          object) as its description text, ending with the line "Content as served (<kind>), as JSON:
          palantir/raw/api-json/<page-path>.json", and that file, the whole content object as served
          (specs/palantir.md R57). Never overwrites.
site      renders Contentful pageProps.page JSON from a fetched www.palantir.com HTML file into Markdown.
community renders Discourse topic JSON (staff-authored OP) into Markdown without usernames.
blog      renders a Medium post of blog.palantir.com, from its page's <article> (fetched as is, or from a
          Wayback Machine snapshot named by --via) or, with --rss, from its item of the publication's feed,
          into Markdown: title, subtitle, author line and date as published, then the body; Medium's
          header, buttons and footer left out, images by URL. Prints no_post when the input holds no post.

Python 3, standard library only.
"""
import argparse
import datetime
import hashlib
import html.parser
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse
import xml.etree.ElementTree

DETECTOR = "corpus-pages-compare"
PUBLISHER = "Palantir (Foundry documentation)"
SITE_PUBLISHER = "Palantir (palantir.com)"
COMMUNITY_PUBLISHER = "Palantir Community (community.palantir.com)"
DOCS_URL = "https://www.palantir.com/docs"
SITE_URL = "https://www.palantir.com"
COMMUNITY_URL = "https://community.palantir.com"
NOTE = "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
RELEASES_NOTE = "Rendered from pageProps.releases; each entry's title, metadata and description/longDescription text are unchanged."
NOT_SHOWN = "not shown on the page"
RAW_PAGES = "palantir/raw/pages"
COPIES = "palantir/docs"
API_JSON = "palantir/raw/api-json"
FETCH_TIMEOUT = "40"
RUN_LIMIT = 180  # seconds a program may run, beyond its own --timeout
KEYS = ("title", "source_url", "publisher", "date_published", "date_copied", "note")
WRITING_KEYS = ("title", "source_url", "publisher", "kind", "date_published", "date_copied",
                "content_type", "raw_sha256", "extractor", "authenticity", "use_restriction", "notes")
HEX = re.compile(r"[0-9a-f]{64}\Z")


def page_path(url):
    """The URL's path after /docs/, a final slash dropped; None when the URL has no such path."""
    try:
        u = urllib.parse.urlparse(url)
    except ValueError:
        return None
    if u.scheme not in ("http", "https") or not u.netloc or not u.path.startswith("/docs/"):
        return None
    return clean_path(u.path[len("/docs/"):].removesuffix("/"))


def clean_path(p):
    """p when it is a plain relative path of non-empty segments; else None."""
    if not p or "\\" in p or "\0" in p:
        return None
    if any(s in ("", ".", "..") for s in p.split("/")):
        return None
    return p


class _NextData(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.inside = False
        self.parts = []
        self.found = False

    def handle_starttag(self, tag, attrs):
        if tag == "script" and not self.found and dict(attrs).get("id") == "__NEXT_DATA__":
            self.inside = True

    def handle_endtag(self, tag):
        if tag == "script" and self.inside:
            self.inside = False
            self.found = True

    def handle_data(self, data):
        if self.inside:
            self.parts.append(data)


def read_next_data(raw_bytes):
    """props.pageProps dict from __NEXT_DATA__ script element, or None."""
    try:
        parser = _NextData()
        parser.feed(raw_bytes.decode("utf-8"))
        parser.close()
        if not parser.found:
            return None
        props = json.loads("".join(parser.parts))["props"]["pageProps"]
        return props if isinstance(props, dict) else None
    except (ValueError, KeyError, TypeError, AttributeError):
        return None


def read_page(raw_bytes):
    """(markdown, title, slug) of a fetched page, or None when it holds no copyable Markdown."""
    props = read_next_data(raw_bytes)
    if props is None:
        return None
    try:
        markdown = props["markdown"]
        data = props["metadata"]["data"]
        title, slug = data["pageTitle"], data["slug"]
        markdown.encode("utf-8")
        title.encode("utf-8")
    except (ValueError, KeyError, TypeError, AttributeError):
        return None
    if not all(isinstance(x, str) and x for x in (markdown, title, slug)):
        return None
    return markdown, title, slug


def read_releases(raw_bytes):
    """(rendered_markdown, title) of a release-notes page, or None when it holds no releases array."""
    props = read_next_data(raw_bytes)
    if props is None:
        return None
    items = props.get("releases")
    if not isinstance(items, list) or not items:
        return None
    if not any(isinstance(g, dict) and isinstance(g.get("releaseNotes"), list) for g in items):
        return None
    year = props.get("year")
    product = props.get("productId") if isinstance(props.get("productId"), str) and props.get("productId") else "Foundry"
    title = f"{product} Release Notes ({year})" if year is not None and str(year).strip() else f"{product} Release Notes"
    parts = [f"# {title}"]
    entry_count = 0
    for grp in items:
        if not isinstance(grp, dict):
            continue
        grp_date = grp.get("date") if isinstance(grp.get("date"), str) else ""
        for rn in grp.get("releaseNotes") or []:
            if not isinstance(rn, dict):
                continue
            entry_count += 1
            r_title = (rn.get("title") or "").strip() if isinstance(rn.get("title"), str) else ""
            r_title = r_title or "(Untitled)"
            r_date = (rn.get("date") if isinstance(rn.get("date"), str) and rn.get("date").strip() else grp_date).strip()
            r_cat = (rn.get("categoryTitle") or rn.get("categoryId") or "").strip()
            r_app = (rn.get("applicationTitle") or rn.get("applicationId") or "").strip()
            r_type = (rn.get("type") or "").strip()
            r_ver = (rn.get("releaseVersion") or "").strip()
            meta = []
            if r_date:
                meta.append(f"Date: {r_date}")
            if r_cat:
                meta.append(f"Category: {r_cat}")
            if r_app:
                meta.append(f"Application: {r_app}")
            if r_type:
                meta.append(f"Type: {r_type}")
            if r_ver:
                meta.append(f"Version: {r_ver}")
            body_raw = rn.get("longDescription") or rn.get("description") or ""
            body_text = body_raw.rstrip() if isinstance(body_raw, str) else ""
            block = [f"## {r_title}"]
            if meta:
                block.append("- " + " | ".join(meta))
            if body_text:
                block.append(body_text)
            parts.append("\n\n".join(block))
    if entry_count == 0:
        return None
    return "\n\n".join(parts) + "\n", title


def slug_path(slug):
    """The slug without its first and last slash, when it is a usable path; else None."""
    if slug.startswith("/"):
        slug = slug[1:]
    if slug.endswith("/"):
        slug = slug[:-1]
    return clean_path(slug)


def front_matter(title, slug, date, note=NOTE):
    values = {
        "title": title,
        "source_url": DOCS_URL + slug,
        "publisher": PUBLISHER,
        "date_published": NOT_SHOWN,
        "date_copied": date,
        "note": note,
    }
    lines = ["---"] + [f"{k}: {json.dumps(values[k], ensure_ascii=False)}" for k in KEYS] + ["---"]
    return "".join(line + "\n" for line in lines)


def writing_front_matter(values):
    lines = ["---"] + [f"{k}: {json.dumps(values[k], ensure_ascii=False)}" for k in WRITING_KEYS] + ["---"]
    return "".join(line + "\n" for line in lines)


NOTE_LINE = f"note: {json.dumps(NOTE, ensure_ascii=False)}\n".encode("utf-8")
RELEASES_NOTE_LINE = f"note: {json.dumps(RELEASES_NOTE, ensure_ascii=False)}\n".encode("utf-8")


def body_of(copy, expected_note=NOTE_LINE):
    """The bytes after the closing --- line of a front matter that carries expected_note; else None."""
    if not copy.startswith(b"---\n"):
        return None
    pos = 4
    carries = False
    while True:
        end = copy.find(b"\n", pos)
        if end < 0:
            return None
        line = copy[pos:end + 1]
        pos = end + 1
        if line == b"---\n":
            return copy[pos:] if carries else None
        if line == expected_note:
            carries = True


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch(args):
    with open(args.urls, encoding="utf-8") as f:
        urls = [line.strip() for line in f if line.strip()]
    os.makedirs(args.out, exist_ok=True)
    log_path = os.path.join(args.out, "fetch.jsonl")
    failed = 0
    for n, url in enumerate(urls):
        if n and args.pause > 0:
            time.sleep(args.pause)
        path = page_path(url)
        target = None
        ok = False
        if path is not None:
            target = os.path.join(args.out, RAW_PAGES, path + ".html")
            try:
                os.makedirs(os.path.dirname(target), exist_ok=True)
                done = subprocess.run(
                    [args.scrapling, "extract", "get", url, target, "--timeout", FETCH_TIMEOUT],
                    stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                    timeout=RUN_LIMIT)
                ok = done.returncode == 0
            except (OSError, subprocess.SubprocessError):
                ok = False
        size = digest = None
        if target is not None and os.path.isfile(target):
            size = os.path.getsize(target)
            digest = sha256(target)
        if ok and not size:
            ok = False
        if not ok:
            failed += 1
        record = {
            "url": url,
            "state": "ok" if ok else "failed",
            "bytes": size,
            "sha256": digest,
            "fetched_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        }
        with open(log_path, "a", encoding="utf-8") as log:
            log.write(json.dumps(record, ensure_ascii=False) + "\n")
    print(f"fetch: {len(urls)} urls, {failed} failed", file=sys.stderr)
    return 0


def extract(args):
    pages = os.path.join(args.raw, RAW_PAGES)
    written = 0
    for dirpath, dirnames, filenames in os.walk(pages):
        dirnames.sort()
        for name in sorted(filenames):
            if not name.endswith(".html"):
                continue
            file = os.path.join(dirpath, name)
            rel = os.path.relpath(file, args.raw).replace(os.sep, "/")
            own = os.path.relpath(file, pages).replace(os.sep, "/")[:-len(".html")]
            try:
                with open(file, "rb") as f:
                    page = read_page(f.read())
            except OSError:
                page = None
            trimmed = slug_path(page[2]) if page else None
            if trimmed is None:
                print(f"no_markdown {rel}")
                continue
            markdown, title, slug = page
            if trimmed != own:
                print(f"slug_differs {rel} {slug}")
            copy_rel = f"{COPIES}/{trimmed}.md"
            copy = os.path.join(args.out, copy_rel)
            data = (front_matter(title, slug, args.date) + markdown).encode("utf-8")
            try:
                os.makedirs(os.path.dirname(copy), exist_ok=True)
                with open(copy, "xb") as f:
                    f.write(data)
                written += 1
            except FileExistsError:
                print(f"exists {copy_rel}")
    print(f"extract: {written} copies written", file=sys.stderr)
    return 0


def compare(args):
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(args.manifest))))
    with open(args.manifest, encoding="utf-8") as f:
        records = [json.loads(line) for line in f if line.strip()]
    for rec in records:
        source = rec.get("source")
        if rec.get("class") != "documentation" or not source:
            continue
        state = compare_one(root, args.raw, source, rec.get("path"), rec.get("markdown_sha256"))
        print(json.dumps({"source": source, "path": rec.get("path"), "state": state,
                          "detector": DETECTOR}, ensure_ascii=False))
    return 0


def compare_one(root, raw, source, path, markdown_sha256=None):
    own = page_path(source)
    page_file = os.path.join(raw, RAW_PAGES, own + ".html") if own else None
    if page_file is None or not os.path.isfile(page_file):
        return "not_fetched"
    try:
        with open(page_file, "rb") as f:
            raw_bytes = f.read()
    except OSError:
        return "gone"
    page = read_page(raw_bytes)
    rel_page = None if page is not None else read_releases(raw_bytes)
    api_page = (None if page is not None or rel_page is not None
                else read_api(raw_bytes, path if isinstance(path, str) else ""))
    if page is None and rel_page is None and api_page is None:
        return "gone"
    raw_copy = None
    if isinstance(path, str) and clean_path(path):
        try:
            with open(os.path.join(root, path), "rb") as f:
                raw_copy = f.read()
        except OSError:
            raw_copy = None
    if raw_copy is None:
        return "not_comparable"
    if page is not None:
        fetched = page[0].encode("utf-8")
        body = body_of(raw_copy, NOTE_LINE)
        if body is not None:
            return "same" if body == fetched else "differs"
        if isinstance(markdown_sha256, str) and HEX.match(markdown_sha256):
            return "same" if hashlib.sha256(fetched).hexdigest() == markdown_sha256 else "differs"
        return "not_comparable"
    if rel_page is not None:
        fetched = rel_page[0].encode("utf-8")
        body = body_of(raw_copy, RELEASES_NOTE_LINE)
        if body is not None:
            return "same" if body == fetched else "differs"
        return "not_comparable"
    fetched = api_page[0].encode("utf-8")
    note_line = f"note: {json.dumps(api_page[2], ensure_ascii=False)}\n".encode("utf-8")
    body = body_of(raw_copy, note_line)
    if body is not None:
        return "same" if body == fetched else "differs"
    return "not_comparable"


def releases(args):
    pages = os.path.join(args.raw, RAW_PAGES)
    written = 0
    for dirpath, dirnames, filenames in os.walk(pages):
        dirnames.sort()
        for name in sorted(filenames):
            if not name.endswith(".html"):
                continue
            file = os.path.join(dirpath, name)
            rel = os.path.relpath(file, args.raw).replace(os.sep, "/")
            own = clean_path(os.path.relpath(file, pages).replace(os.sep, "/")[:-len(".html")])
            try:
                with open(file, "rb") as f:
                    parsed = read_releases(f.read())
            except OSError:
                parsed = None
            if own is None or parsed is None:
                print(f"no_releases {rel}")
                continue
            body_md, title = parsed
            copy_rel = f"{COPIES}/{own}.md"
            copy = os.path.join(args.out, copy_rel)
            data = (front_matter(title, "/" + own + "/", args.date, note=RELEASES_NOTE) + body_md).encode("utf-8")
            try:
                os.makedirs(os.path.dirname(copy), exist_ok=True)
                with open(copy, "xb") as f:
                    f.write(data)
                written += 1
            except FileExistsError:
                print(f"exists {copy_rel}")
    print(f"releases: {written} copies written", file=sys.stderr)
    return 0


API_MD_NOTE = "The body is pageProps.page.content.markdown of the API reference page as the publisher serves it, nothing rewritten."
API_DATA_NOTE = ("The body is rendered from pageProps.page.content of the API reference page: its description "
                 "text unchanged, then the whole content object as served, as JSON.")


def _fence(text, ch="`"):
    """A code fence one longer than the longest run of the fence character in text, at least three."""
    longest = max((len(m) for m in re.findall(re.escape(ch) + "+", text)), default=0)
    return ch * max(3, longest + 1)


def api_json_rel(copy_rel):
    """The raw file of an API page's JSON body (specs/palantir.md R57):
    palantir/raw/api-json/<the copy's path under palantir/ without .md>.json."""
    rel = copy_rel[len("palantir/"):] if copy_rel.startswith("palantir/") else copy_rel
    return f"{API_JSON}/{rel[:-3] if rel.endswith('.md') else rel}.json"


def read_api(raw_bytes, copy_rel):
    """(body, title, note, json) of a fetched REST API reference page, or None. A page of Markdown is
    its body (json None); else the body is its description, ending with the line that names
    api_json_rel(copy_rel), and json the whole content object as served (R57)."""
    props = read_next_data(raw_bytes)
    page = props.get("page") if isinstance(props, dict) else None
    if not isinstance(page, dict):
        return None
    title = page.get("title")
    content = page.get("content")
    if not (isinstance(title, str) and title.strip() and isinstance(content, dict)):
        return None
    if content.get("type") == "markdown" and isinstance(content.get("markdown"), str):
        return content["markdown"], title, API_MD_NOTE, None
    kind = content.get("type")
    data = content.get(kind) if isinstance(kind, str) else None
    parts = [f"# {title}"]
    if isinstance(data, dict):
        op = data.get("operationType")
        method = op.get("type") if isinstance(op, dict) else None
        if isinstance(data.get("path"), str):
            parts.append(f"`{(method or '').upper()} {data['path']}`".replace("` ", "`"))
        if isinstance(data.get("operationId"), str):
            parts.append(f"Operation: `{data['operationId']}`")
        if isinstance(data.get("description"), str) and data["description"].strip():
            parts.append(data["description"].strip())
    dump = json.dumps(content, ensure_ascii=False, indent=2)
    parts.append(f"Content as served ({kind}), as JSON: {api_json_rel(copy_rel)}")
    return "\n\n".join(parts) + "\n", title, API_DATA_NOTE, dump + "\n"


def api(args):
    pages = os.path.join(args.raw, RAW_PAGES)
    written = 0
    for dirpath, dirnames, filenames in os.walk(pages):
        dirnames.sort()
        for name in sorted(filenames):
            if not name.endswith(".html"):
                continue
            file = os.path.join(dirpath, name)
            rel = os.path.relpath(file, args.raw).replace(os.sep, "/")
            own = clean_path(os.path.relpath(file, pages).replace(os.sep, "/")[:-len(".html")])
            try:
                with open(file, "rb") as f:
                    parsed = read_api(f.read(), f"{COPIES}/{own}.md" if own else "")
            except OSError:
                parsed = None
            if own is None or parsed is None:
                print(f"no_api_page {rel}")
                continue
            body, title, note, dump = parsed
            copy_rel = f"{COPIES}/{own}.md"
            copy = os.path.join(args.out, copy_rel)
            data = (front_matter(title, "/" + own + "/", args.date, note=note) + body).encode("utf-8")
            try:
                os.makedirs(os.path.dirname(copy), exist_ok=True)
                with open(copy, "xb") as f:
                    f.write(data)
                written += 1
            except FileExistsError:
                print(f"exists {copy_rel}")
            if dump is not None:
                json_rel = api_json_rel(copy_rel)
                try:
                    os.makedirs(os.path.dirname(os.path.join(args.out, json_rel)), exist_ok=True)
                    with open(os.path.join(args.out, json_rel), "xb") as f:
                        f.write(dump.encode("utf-8"))
                except FileExistsError:
                    print(f"exists {json_rel}")
    print(f"api: {written} copies written", file=sys.stderr)
    return 0


def _norm_site_url(u):
    if not isinstance(u, str) or not u.strip():
        return ""
    u = u.strip()
    if u.startswith("//"):
        return "https:" + u
    if u.startswith("/"):
        return SITE_URL + u
    return u


def _render_rich_inline(nodes):
    out = []
    for n in nodes or []:
        if not isinstance(n, dict):
            continue
        nt = n.get("nodeType")
        if nt == "text":
            val = n.get("value") or ""
            if not val:
                continue
            marks = {m.get("type") for m in (n.get("marks") or []) if isinstance(m, dict)}
            if "code" in marks:
                val = f"`{val}`"
            if "bold" in marks:
                val = f"**{val}**"
            if "italic" in marks:
                val = f"*{val}*"
            out.append(val)
        elif nt == "hyperlink":
            uri = _norm_site_url((n.get("data") or {}).get("uri", ""))
            txt = _render_rich_inline(n.get("content")).strip()
            out.append(f"[{txt or uri}]({uri})" if uri else txt)
        elif nt in ("asset-hyperlink", "entry-hyperlink"):
            target = (n.get("data") or {}).get("target") or {}
            tfields = target.get("fields") or {}
            uri = _norm_site_url((tfields.get("file") or {}).get("url") or tfields.get("url") or "")
            txt = _render_rich_inline(n.get("content")).strip()
            out.append(f"[{txt or uri}]({uri})" if uri else txt)
        elif "content" in n:
            out.append(_render_rich_inline(n.get("content")))
    return "".join(out)


def _render_rich(node, parts):
    if not isinstance(node, dict):
        return
    nt = node.get("nodeType")
    if nt == "document":
        for child in node.get("content") or []:
            _render_rich(child, parts)
    elif nt and nt.startswith("heading-"):
        lvl = nt.split("-", 1)[1]
        hashes = "#" * (int(lvl) if lvl.isdigit() and 1 <= int(lvl) <= 6 else 2)
        txt = _render_rich_inline(node.get("content")).strip()
        if txt:
            parts.append(f"{hashes} {txt}")
    elif nt == "paragraph":
        txt = _render_rich_inline(node.get("content")).strip()
        if txt:
            parts.append(txt)
        _render_embedded(node.get("content"), parts)
    elif nt == "embedded-entry-block":
        _render_cf_block((node.get("data") or {}).get("target"), parts)
    elif nt == "blockquote":
        inner = []
        for child in node.get("content") or []:
            _render_rich(child, inner)
        if inner:
            parts.append("\n".join("> " + line for blk in inner for line in blk.splitlines()))
    elif nt in ("unordered-list", "ordered-list"):
        items = []
        for idx, li in enumerate(node.get("content") or [], 1):
            inner = []
            for child in (li.get("content") or []):
                _render_rich(child, inner)
            text = " ".join(inner).strip()
            if text:
                prefix = f"{idx}. " if nt == "ordered-list" else "- "
                items.append(prefix + text)
        if items:
            parts.append("\n".join(items))
    elif nt == "hr":
        parts.append("---")


def _render_embedded(nodes, parts):
    """An entry embedded inline in rich text (an accordion, a card) is rendered after its paragraph."""
    for n in nodes or []:
        if isinstance(n, dict) and n.get("nodeType") == "embedded-entry-inline":
            _render_cf_block((n.get("data") or {}).get("target"), parts)


def _render_cta(cta):
    if not isinstance(cta, dict):
        return ""
    f = cta.get("fields") or {}
    text = (f.get("text") or "").strip() if isinstance(f.get("text"), str) else ""
    url = _norm_site_url(f.get("url") or "")
    ltf = f.get("linkToFile")
    if not url and isinstance(ltf, dict):
        lf = ltf.get("fields") or {}
        url = _norm_site_url((lf.get("file") or {}).get("url") or "")
        if not text:
            text = (lf.get("title") or lf.get("description") or "").strip()
    if url:
        return f"[{text or url}]({url})"
    return text


def _render_cf_block(entry, parts):
    if not isinstance(entry, dict):
        return
    ct = (((entry.get("sys") or {}).get("contentType") or {}).get("sys") or {}).get("id") or ""
    f = entry.get("fields") or {}
    if not isinstance(f, dict):
        return
    if ct == "section":
        for sub in f.get("blocks") or []:
            _render_cf_block(sub, parts)
        return
    if ct == "heading":
        sem = f.get("semantics") or "h2"
        lvl = int(sem[1]) if isinstance(sem, str) and len(sem) == 2 and sem[0] == "h" and sem[1].isdigit() else 2
        txt = (f.get("text") or "").strip() if isinstance(f.get("text"), str) else ""
        if txt:
            parts.append("#" * max(1, min(6, lvl)) + " " + txt)
        if isinstance(f.get("subheadingText"), dict):
            _render_rich(f["subheadingText"], parts)
        elif isinstance(f.get("subheadingText"), str) and f["subheadingText"].strip():
            parts.append(f["subheadingText"].strip())
        return
    if ct == "paragraph":
        _render_cf_fields(f, parts)
        return
    if ct == "layoutImpactStudyCarousel":
        t = (f.get("title") or "").strip() if isinstance(f.get("title"), str) else ""
        if t:
            parts.append(f"## {t}")
        for item in f.get("impactStudies") or []:
            _render_cf_block(item, parts)
        return
    if ct == "iconGrid":
        t = (f.get("title") or "").strip() if isinstance(f.get("title"), str) else ""
        if t:
            parts.append(f"## {t}")
        for card in f.get("cards") or []:
            _render_cf_block(card, parts)
        return
    if ct == "iconGridItem":
        t = (f.get("title") or "").strip() if isinstance(f.get("title"), str) else ""
        if t:
            parts.append(f"### {t}")
        desc = f.get("description")
        if isinstance(desc, dict):
            _render_rich(desc, parts)
        elif isinstance(desc, str) and desc.strip():
            parts.append(desc.strip())
        link = _render_cta(f.get("cta"))
        if link:
            parts.append(f"- Link: {link}")
        return
    if ct == "multiCard":
        t = (f.get("headlineText") or f.get("title") or "").strip()
        if t:
            parts.append(f"## {t}")
        for card in f.get("cards") or []:
            _render_cf_block(card, parts)
        return
    if ct == "card":
        t = (f.get("headingText") or f.get("title") or "").strip()
        if t:
            parts.append(f"### {t}")
        copy = f.get("copy")
        if isinstance(copy, dict):
            _render_rich(copy, parts)
        elif isinstance(copy, str) and copy.strip():
            parts.append(copy.strip())
        link = _render_cta(f.get("cta"))
        if link:
            parts.append(f"- Link: {link}")
        return
    if ct == "marketoForm":
        h = (f.get("headingText") or "").strip() if isinstance(f.get("headingText"), str) else ""
        if h:
            parts.append(f"## {h}")
        return
    if ct in ("fullBleedImage", "image"):
        return
    if ct == "quotation":
        q = f.get("value") if isinstance(f.get("value"), str) else ""
        if q.strip():
            parts.append("> " + " ".join(q.split()))
        who = f.get("attribution") if isinstance(f.get("attribution"), str) else ""
        if who.strip():
            parts.append("> -- " + who.strip())
        return
    if ct == "link":
        link = _render_cta(entry)
        if link:
            parts.append(f"- {link}")
        return
    # An entry type without a rule of its own: its headline, then its fields in the
    # order served (rich text, display text, links, nested entries). Editor names
    # (title, internal names, file names, alt text) and SEO fields are left out.
    head = next((f[k].strip() for k in _CF_HEAD if isinstance(f.get(k), str) and f[k].strip()), "")
    if head:
        parts.append(f"### {head}")
    _render_cf_fields(f, parts)


_CF_HEAD = ("headlineText", "headingText", "heading", "label", "eyebrow")
_CF_TEXT = ("text", "text2", "description", "copy", "body", "subheadingText", "subtitle",
            "value", "content", "quote", "attribution", "caption", "summary", "dataPoint",
            "stat", "statistic", "number", "detail", "details")
_CF_SKIP = {"title", "internalTitle", "internalName", "name", "fileName", "altText", "slug",
            "id", "url", "theme", "variant", "file", "contentType"}


def _render_cf_fields(f, parts):
    for k, v in f.items():
        if k in _CF_HEAD or k in _CF_SKIP or k.lower().startswith(("seo", "social", "commonseo")):
            continue
        if k == "cta":
            link = _render_cta(v)
            if link:
                parts.append(f"- Link: {link}")
        elif isinstance(v, dict) and v.get("nodeType") == "document":
            _render_rich(v, parts)
        elif isinstance(v, dict) and isinstance(v.get("sys"), dict) and "contentType" in v["sys"]:
            _render_cf_block(v, parts)
        elif isinstance(v, list):
            for sub in v:
                if isinstance(sub, dict) and isinstance(sub.get("sys"), dict) and "contentType" in sub["sys"]:
                    _render_cf_block(sub, parts)
        elif isinstance(v, str) and k in _CF_TEXT and v.strip() and not v.strip().startswith(("http", "/")):
            parts.append(v.strip())


def render_site_page(page):
    """(markdown_body, title, date_published, space_id) from a Contentful page object."""
    fields = page.get("fields") or {}
    sys_obj = page.get("sys") or {}
    seo_fields = (fields.get("seo") or {}).get("fields") or {}
    title = (fields.get("pageTitle") or seo_fields.get("seoTitle") or seo_fields.get("title") or "").strip()
    date_pub = (sys_obj.get("updatedAt") or "")[:10] if isinstance(sys_obj.get("updatedAt"), str) else ""
    space_id = ((sys_obj.get("space") or {}).get("sys") or {}).get("id") or "unknown"
    parts = []
    header = (fields.get("customHeader") or {}).get("fields") or {}
    hero_title = (header.get("title") or title).strip()
    if hero_title:
        parts.append(f"# {hero_title}")
    subtitle = (header.get("subtitle") or "").strip() if isinstance(header.get("subtitle"), str) else ""
    if subtitle:
        parts.append(f"**{subtitle}**")
    desc = (fields.get("description") or "").strip() if isinstance(fields.get("description"), str) else ""
    if desc and desc != subtitle:
        parts.append(desc)
    for blk in fields.get("blocks") or []:
        _render_cf_block(blk, parts)
    body = "\n\n".join(p for p in parts if p.strip()) + "\n"
    return body, (title or hero_title or "Untitled"), (date_pub or NOT_SHOWN), space_id


def site(args):
    if os.path.exists(args.out):
        print(f"exists {args.out}")
        return 0
    try:
        with open(args.input, "rb") as f:
            raw_bytes = f.read()
    except OSError:
        print(f"no_page {args.input}")
        return 0
    props = read_next_data(raw_bytes)
    page = props.get("page") if isinstance(props, dict) else None
    if not isinstance(page, dict) or not isinstance(page.get("fields"), dict):
        print(f"no_page {args.input}")
        return 0
    body_md, title, date_pub, space_id = render_site_page(page)
    raw_sha = hashlib.sha256(raw_bytes).hexdigest()
    fm = writing_front_matter({
        "title": title,
        "source_url": args.url,
        "publisher": SITE_PUBLISHER,
        "kind": "site",
        "date_published": date_pub,
        "date_copied": args.date,
        "content_type": "contentful __NEXT_DATA__ -> markdown",
        "raw_sha256": raw_sha,
        "extractor": f"tools/pages.py site {sha256(__file__)}",
        "authenticity": f"host www.palantir.com (Contentful space {space_id})",
        "use_restriction": "none",
        "notes": "Rendered from __NEXT_DATA__ props.pageProps.page; publisher prose and links preserved.",
    })
    parent = os.path.dirname(args.out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(args.out, "xb") as f:
        f.write((fm + body_md).encode("utf-8"))
    return 0


class _CookedToMd(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []
        self.hrefs = []
        self.pre = False
        self.in_table = False
        self.in_cell = False
        self.cell_buf = []
        self.row_cells = []
        self.row_is_header = False
        self.table_rows = []
        self.list_stack = []
        self.blockquote = False
        self.quote_aside = False
        self.skip = 0
        self.mention = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = (a.get("class") or "").split()
        if self.skip:
            if tag == "div":
                self.skip += 1
            return
        if tag == "aside" and "quote" in cls:
            self.quote_aside = True
        elif tag == "div" and "title" in cls and self.quote_aside:
            self.skip = 1  # a quote's title holds the quoted poster's avatar and username
            return
        elif tag == "a" and "mention" in cls:
            self.mention = True  # a mention of a user names that user: kept as @user only
            (self.cell_buf if self.in_cell else self.out).append("@user")
            return
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.out.append("\n\n" + "#" * int(tag[1]) + " ")
        elif tag == "p":
            if not self.in_cell:
                self.out.append("\n\n> " if self.blockquote else "\n\n")
        elif tag == "br":
            if self.in_cell:
                self.cell_buf.append(" ")
            else:
                self.out.append("\n")
        elif tag == "hr":
            self.out.append("\n\n---\n\n")
        elif tag == "blockquote":
            self.blockquote = True
        elif tag == "ul":
            self.list_stack.append(("ul", 0))
            self.out.append("\n")
        elif tag == "ol":
            self.list_stack.append(("ol", 0))
            self.out.append("\n")
        elif tag == "li":
            indent = "  " * max(0, len(self.list_stack) - 1)
            if self.list_stack and self.list_stack[-1][0] == "ol":
                kind, num = self.list_stack[-1]
                self.list_stack[-1] = (kind, num + 1)
                self.out.append(f"\n{indent}{num + 1}. ")
            else:
                self.out.append(f"\n{indent}- ")
        elif tag == "pre":
            self.pre = True
            self.out.append("\n\n```\n")
        elif tag == "code" and not self.pre:
            (self.cell_buf if self.in_cell else self.out).append("`")
        elif tag in ("strong", "b"):
            (self.cell_buf if self.in_cell else self.out).append("**")
        elif tag in ("em", "i"):
            (self.cell_buf if self.in_cell else self.out).append("*")
        elif tag == "a":
            cls = a.get("class", "")
            href = a.get("href", "")
            if "anchor" in cls.split():
                self.hrefs.append(None)
            else:
                self.hrefs.append(href)
                (self.cell_buf if self.in_cell else self.out).append("[")
        elif tag == "img":
            alt = a.get("alt", "")
            src = a.get("src", "")
            if src:
                (self.cell_buf if self.in_cell else self.out).append(f"![{alt}]({src})")
        elif tag == "table":
            self.in_table = True
            self.table_rows = []
        elif tag == "tr" and self.in_table:
            self.row_cells = []
            self.row_is_header = False
        elif tag in ("th", "td") and self.in_table:
            self.in_cell = True
            self.cell_buf = []
            if tag == "th":
                self.row_is_header = True

    def handle_endtag(self, tag):
        if self.skip:
            if tag == "div":
                self.skip -= 1
            return
        if tag == "aside":
            self.quote_aside = False
        elif tag == "a" and self.mention:
            self.mention = False
            return
        if tag == "blockquote":
            self.blockquote = False
        elif tag in ("ul", "ol"):
            if self.list_stack:
                self.list_stack.pop()
            self.out.append("\n")
        elif tag == "pre":
            self.pre = False
            self.out.append("\n```\n")
        elif tag == "code" and not self.pre:
            (self.cell_buf if self.in_cell else self.out).append("`")
        elif tag in ("strong", "b"):
            (self.cell_buf if self.in_cell else self.out).append("**")
        elif tag in ("em", "i"):
            (self.cell_buf if self.in_cell else self.out).append("*")
        elif tag == "a":
            href = self.hrefs.pop() if self.hrefs else ""
            if href is not None:
                (self.cell_buf if self.in_cell else self.out).append(f"]({href})")
        elif tag in ("th", "td") and self.in_cell:
            self.in_cell = False
            cell = re.sub(r"\s+", " ", "".join(self.cell_buf)).strip().replace("|", "\\|")
            self.row_cells.append(cell)
        elif tag == "tr" and self.in_table:
            if self.row_cells:
                self.table_rows.append((self.row_is_header, self.row_cells))
        elif tag == "table" and self.in_table:
            self.in_table = False
            if self.table_rows:
                cols = max(len(r[1]) for r in self.table_rows)
                lines = []
                for idx, (is_hdr, cells) in enumerate(self.table_rows):
                    padded = cells + [""] * (cols - len(cells))
                    lines.append("| " + " | ".join(padded) + " |")
                    if idx == 0:
                        lines.append("| " + " | ".join(["---"] * cols) + " |")
                self.out.append("\n\n" + "\n".join(lines) + "\n\n")

    def handle_data(self, data):
        if self.skip or self.mention:
            return
        if self.in_cell:
            self.cell_buf.append(data)
        else:
            self.out.append(data)

    def markdown(self):
        return re.sub(r"\n{3,}", "\n\n", "".join(self.out)).strip()


def _is_staff_post(post):
    if not isinstance(post, dict):
        return False
    return (post.get("primary_group_name") == "Palantirians"
            or post.get("flair_name") == "Palantirians"
            or post.get("admin") is True
            or post.get("moderator") is True)


# Common English words that are also usernames of the forum: an occurrence is the word, not the user.
_COMMON_WORDS = frozenset("""a about after all also an and any are as at be been but by can could did do does
each for from get had has have he her here him his how i if in into is it its just like make many may me
might more most much must my new no not now of on one only or other our out over said same see she should
so some such than that the their them then there these they this those through to too up us use very was
way we were what when where which while who will with would you your max min top key data set test user
admin support help team system""".split())


def _redact_people(posts, body):
    """Each username and each full display name of the topic's posters, as a whole word, becomes [user]."""
    names = set()
    for p in posts:
        if not isinstance(p, dict):
            continue
        u = p.get("username")
        if isinstance(u, str) and len(u) >= 2 and u.lower() not in _COMMON_WORDS:
            names.add(u)
        n = p.get("name")
        if isinstance(n, str) and len(n.split()) >= 2:
            names.add(n.strip())
    for name in sorted(names, key=len, reverse=True):
        body = re.sub(r"(?<![A-Za-z0-9_])" + re.escape(name) + r"(?![A-Za-z0-9_])", "[user]", body)
    return body


def community(args):
    if os.path.exists(args.out):
        print(f"exists {args.out}")
        return 0
    try:
        with open(args.input, "rb") as f:
            raw_bytes = f.read()
        data = json.loads(raw_bytes.decode("utf-8"))
    except (OSError, ValueError):
        print(f"not_staff {args.input}")
        return 0
    posts = (data.get("post_stream") or {}).get("posts") if isinstance(data, dict) else None
    if not isinstance(posts, list) or not posts:
        print(f"not_staff {args.input}")
        return 0
    op = next((p for p in posts if isinstance(p, dict) and p.get("post_number") == 1), posts[0])
    if not _is_staff_post(op):
        print(f"not_staff {args.input}")
        return 0
    regular = [p for p in posts if isinstance(p, dict) and p.get("post_type", 1) == 1]
    if args.mode == "op-only":
        kept = [p for p in regular if p.get("post_number") == 1]
    elif args.mode == "all":
        kept = regular
    else:
        kept = [p for p in regular if p.get("post_number") == 1 or _is_staff_post(p)]
    tid = data.get("id")
    title = (data.get("title") or f"Topic {tid}").strip()
    date_pub = (data.get("created_at") or op.get("created_at") or "")[:10] or NOT_SHOWN
    raw_sha = hashlib.sha256(raw_bytes).hexdigest()
    fm = writing_front_matter({
        "title": title,
        "source_url": f"{COMMUNITY_URL}/t/{tid}",
        "publisher": COMMUNITY_PUBLISHER,
        "kind": "community",
        "date_published": date_pub,
        "date_copied": args.date,
        "content_type": "discourse-json cooked -> markdown",
        "raw_sha256": raw_sha,
        "extractor": f"tools/pages.py community {sha256(__file__)}",
        "authenticity": (f"discourse OP primary_group_name={op.get('primary_group_name')} "
                         f"flair_name={op.get('flair_name')} admin={bool(op.get('admin'))} "
                         f"moderator={bool(op.get('moderator'))}"),
        "use_restriction": "none",
        "notes": f"Rendered mode={args.mode} ({len(kept)} of {len(regular)} regular posts); usernames omitted.",
    })
    sections = [f"# {title}"]
    for p in kept:
        conv = _CookedToMd()
        conv.feed(p.get("cooked") or "")
        conv.close()
        hdr = (f"<!-- post {p.get('post_number')} group={p.get('primary_group_name')} "
               f"admin={bool(p.get('admin'))} moderator={bool(p.get('moderator'))} "
               f"created={p.get('created_at')} updated={p.get('updated_at')} -->")
        sections.append(hdr + "\n\n" + conv.markdown())
    body = _redact_people(posts, "\n\n---\n\n".join(sections) + "\n")
    parent = os.path.dirname(args.out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(args.out, "xb") as f:
        f.write((fm + body).encode("utf-8"))
    return 0


BLOG_PUBLISHER = "Palantir Blog (blog.palantir.com, Medium)"
BLOG_URL = "https://blog.palantir.com"
BLOG_KEYS = ("title", "subtitle", "author", "source_url", "publisher", "kind", "date_published", "date_copied",
             "content_type", "raw_sha256", "raw_url", "extractor", "authenticity", "use_restriction", "notes")
_VOID = frozenset("area base br col embed hr img input link meta param source track wbr".split())
_BLOCK = frozenset("p h1 h2 h3 h4 h5 h6 ul ol li pre blockquote figure figcaption div section table hr".split())
_TEXT_TAGS = frozenset("p h1 h2 h3 h4 h5 h6".split())
_SKIP_TAGS = frozenset("svg button input label script style noscript template".split())
_CHROME_TESTIDS = frozenset(("storyTitle", "authorPhoto", "authorName", "storyReadTime", "storyPublishDate",
                             "headerClapButton", "headerBookmarkButton", "headerSocialShareButton",
                             "audioPlayButton", "publicationName", "publicationPhoto"))
_MONTHS = {m: i + 1 for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}


class _Node:
    __slots__ = ("tag", "attrs", "children", "parent")

    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.children, self.parent = tag, attrs, [], parent

    def cls(self):
        return (self.attrs.get("class") or "").split()

    def text(self):
        return "".join(c if isinstance(c, str) else c.text() for c in self.children)

    def iter(self):
        yield self
        for c in self.children:
            if isinstance(c, _Node):
                yield from c.iter()


class _Tree(html.parser.HTMLParser):
    """A plain element tree; an end tag closes the nearest open element of its name."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = _Node("#root", {}, None)
        self.cur = self.root

    def handle_starttag(self, tag, attrs):
        node = _Node(tag, {k: (v or "") for k, v in attrs}, self.cur)
        self.cur.children.append(node)
        if tag not in _VOID:
            self.cur = node

    def handle_startendtag(self, tag, attrs):
        self.cur.children.append(_Node(tag, {k: (v or "") for k, v in attrs}, self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n is not None and n.tag != tag:
            n = n.parent
        if n is not None and n.parent is not None:
            self.cur = n.parent

    def handle_data(self, data):
        self.cur.children.append(data)


def _tree(text):
    t = _Tree()
    t.feed(text)
    t.close()
    return t.root


def _abs_url(href, base=BLOG_URL + "/"):
    href = (href or "").strip()
    if not href or href.startswith(("data:", "javascript:")):
        return ""
    if href.startswith("mailto:"):
        return href
    u = urllib.parse.urljoin(base, href)
    p = urllib.parse.urlsplit(u)
    if p.netloc.endswith(("medium.com", "blog.palantir.com")) and p.query:
        q = [(k, v) for k, v in urllib.parse.parse_qsl(p.query, keep_blank_values=True) if k not in ("source", "sk", "gi")]
        u = urllib.parse.urlunsplit((p.scheme, p.netloc, p.path, urllib.parse.urlencode(q), p.fragment))
    return u.replace(" ", "%20").replace("(", "%28").replace(")", "%29")


def _img_url(fig):
    """The largest image URL of a figure or picture: an img src, else the last srcset entry of a source."""
    for n in fig.iter():
        if n.tag == "img":
            src = n.attrs.get("src", "")
            if src and not src.startswith("data:"):
                return _abs_url(src), n.attrs.get("alt", "")
    alt = next((n.attrs.get("alt", "") for n in fig.iter() if n.tag == "img"), "")
    sources = [n for n in fig.iter() if n.tag == "source" and n.attrs.get("srcset")]
    sources.sort(key=lambda n: n.attrs.get("type", "") == "image/webp")  # the original format first
    for n in sources:
        entries = [e.strip().split(" ")[0] for e in n.attrs.get("srcset", "").split(",") if e.strip()]
        if entries and not entries[-1].startswith("data:"):
            return _abs_url(entries[-1]), alt
    return "", alt


class _BlogMd:
    """Renders a Medium post body (its article element, or an RSS content:encoded) as Markdown."""

    def __init__(self, heading_shift, ids_required=False):
        self.shift = heading_shift  # level of a body heading hN in the copy is N + shift
        self.ids_required = ids_required  # a page's paragraphs and headings of the post carry an id

    def inline(self, node):
        out = []
        for c in node.children:
            if isinstance(c, str):
                out.append(c)
                continue
            if self.skipped(c):
                continue
            t = c.tag
            if t == "br":
                out.append("\n")
            elif t in ("strong", "b"):
                out.append(self.wrap(self.inline(c), "**"))
            elif t in ("em", "i"):
                out.append(self.wrap(self.inline(c), "*"))
            elif t == "code":
                out.append(self.wrap(c.text(), "`"))
            elif t == "a":
                inner = self.inline(c)
                href = _abs_url(c.attrs.get("href", ""))
                if href and inner.strip():
                    lead = inner[:len(inner) - len(inner.lstrip())]
                    trail = inner[len(inner.rstrip()):]
                    out.append(f"{lead}[{inner.strip()}]({href}){trail}")
                else:
                    out.append(inner)
            elif t in ("img", "figure", "picture"):
                url, alt = _img_url(c)
                alt = self.clean(alt).replace("\n", " ")
                if url:
                    out.append(f"![{alt}]({url})")
            else:
                out.append(self.inline(c))
        return "".join(out)

    @staticmethod
    def wrap(inner, mark):
        s = inner.strip()
        if not s:
            return inner
        lead = inner[:len(inner) - len(inner.lstrip())]
        trail = inner[len(inner.rstrip()):]
        return f"{lead}{mark}{s}{mark}{trail}"

    def skipped(self, n):
        if n.tag in _SKIP_TAGS:
            return True
        if n.attrs.get("data-testid") in _CHROME_TESTIDS:
            return True
        if self.ids_required and n.tag in _TEXT_TAGS and not n.attrs.get("id"):
            return True  # a box of Medium's inside the article (subscribe, sign in)
        c = n.cls()
        return any(k in c for k in ("speechify-ignore", "pw-subtitle-paragraph", "pw-post-title", "pw-author",
                                     "pw-published-date", "pw-reading-time"))

    @staticmethod
    def clean(s):
        s = re.sub(r"[ \t]*\n[ \t]*", "\n", s.replace(" ", " "))
        s = re.sub(r"[ \t]+", " ", s)
        return s.strip()

    def blocks(self, node, out):
        """Appends the Markdown blocks of node's children to out."""
        run = []

        # on a page, the post's text is in its paragraphs, headings, list items, quotes and figures:
        # loose text beside them (a byline, a read time, a button's label) is Medium's
        loose = not self.ids_required or node.tag in ("blockquote", "li", "figcaption")

        def flush():
            text = self.clean("".join(run))
            if text and loose:
                out.append(text)
            run.clear()

        for c in node.children:
            if isinstance(c, str):
                run.append(c)
                continue
            if self.skipped(c):
                continue
            if c.tag not in _BLOCK and c.tag != "iframe" and not (c.tag == "a" and self.has_block(c)) \
                    and c.attrs.get("role") != "separator":
                run.append(self.inline(_Wrap(c)))
                continue
            flush()
            self.block(c, out)
        flush()

    @staticmethod
    def has_block(n):
        return any(d.tag in _BLOCK for d in n.iter() if d is not n)

    def block(self, c, out):
        t = c.tag
        if t in ("h1", "h2", "h3", "h4", "h5", "h6"):
            text = self.clean(self.inline(c)).replace("\n", " ")
            if text:
                out.append("#" * max(2, min(6, int(t[1]) + self.shift)) + " " + text)
        elif t in ("p", "figcaption"):
            text = self.clean(self.inline(c))
            if text:
                out.append(text)
        elif t in ("ul", "ol"):
            text = self.list_md(c, 0)
            if text.strip():
                out.append(text)
        elif t == "pre":
            code = self.pre_text(c).strip("\n")
            fence = "```"
            while fence in code:
                fence += "`"
            out.append(f"{fence}\n{code}\n{fence}")
        elif t == "blockquote":
            inner = []
            self.blocks(c, inner)
            if inner:
                out.append("\n>\n".join("\n".join("> " + ln if ln else ">" for ln in b.split("\n")) for b in inner))
        elif t == "hr" or c.attrs.get("role") == "separator":
            out.append("* * *")
        elif t == "iframe":
            src = _abs_url(c.attrs.get("src", "") or c.attrs.get("data-src", ""))
            if src:
                out.append(f"[{self.clean(c.attrs.get('title', '')) or 'Embedded media'}]({src})")
        elif t == "figure":
            frame = next((n for n in c.iter() if n.tag == "iframe"), None)
            if frame is not None:
                self.block(frame, out)
            else:
                url, alt = _img_url(c)
                if url:
                    out.append(f"![{self.clean(alt)}]({url})")
            for n in c.iter():
                if n.tag == "figcaption":
                    self.block(n, out)
        elif t == "a":
            parts = [self.clean(self.inline(h)) for h in c.iter() if h.tag in ("h1", "h2", "h3", "h4", "p")]
            text = " — ".join(p.replace("\n", " ") for p in parts if p) or self.clean(c.text())
            href = _abs_url(c.attrs.get("href", ""))
            if text and href:
                out.append(f"[{text}]({href})")
        elif t == "table":
            rows = [[self.clean(self.inline(td)).replace("\n", " ").replace("|", "\\|") for td in tr.iter()
                     if td.tag in ("td", "th")] for tr in c.iter() if tr.tag == "tr"]
            rows = [r for r in rows if r]
            if rows:
                cols = max(len(r) for r in rows)
                lines = ["| " + " | ".join(r + [""] * (cols - len(r))) + " |" for r in rows]
                lines.insert(1, "| " + " | ".join(["---"] * cols) + " |")
                out.append("\n".join(lines))
        else:  # div, section, li outside a list
            self.blocks(c, out)

    def pre_text(self, n):
        out = []
        for c in n.children:
            if isinstance(c, str):
                out.append(c)
            elif c.tag == "br":
                out.append("\n")
            elif not self.skipped(c):
                out.append(self.pre_text(c))
        return "".join(out)

    def list_md(self, lst, depth):
        lines = []
        num = 0
        for li in lst.children:
            if not isinstance(li, _Node) or li.tag != "li":
                continue
            num += 1
            mark = f"{num}. " if lst.tag == "ol" else "- "
            pad = "  " * depth
            flat = _Node("li", {}, None)
            flat.children = [n for n in li.children if not (isinstance(n, _Node) and n.tag in ("ul", "ol"))]
            text = self.clean(self.inline(flat)).replace("\n", "\n" + pad + " " * len(mark))
            lines.append(pad + mark + text)
            for n in li.children:
                if isinstance(n, _Node) and n.tag in ("ul", "ol"):
                    lines.append(self.list_md(n, depth + 1))
        return "\n".join(lines)


class _Wrap(_Node):
    """A node seen as the only child of a parent, so inline() renders the node itself."""
    __slots__ = ()

    def __init__(self, node):
        super().__init__("#wrap", {}, None)
        self.children = [node]


def _heading_shift(nodes):
    """The shift that makes the largest heading level of a post's body a level-2 heading of the copy."""
    levels = [int(n.tag[1]) for n in nodes if n.tag in _TEXT_TAGS and n.tag != "p"]
    return 2 - min(levels) if levels else 0


def _iso_date(text):
    """YYYY-MM-DD of an ISO timestamp, an RFC 822 date or a Medium date like "Jun 19, 2024"; else None."""
    text = (text or "").strip()
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", text)
    if m:
        return m.group(0)
    m = re.search(r"(\d{1,2}) ([A-Z][a-z]{2}) (\d{4})", text)
    if m and m.group(2) in _MONTHS:
        return f"{m.group(3)}-{_MONTHS[m.group(2)]:02d}-{int(m.group(1)):02d}"
    m = re.match(r"([A-Z][a-z]{2})[a-z]* (\d{1,2}), (\d{4})\Z", text)
    if m and m.group(1) in _MONTHS:
        return f"{m.group(3)}-{_MONTHS[m.group(1)]:02d}-{int(m.group(2)):02d}"
    return None


def _ld_json(text):
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', text, re.S):
        try:
            obj = json.loads(m.group(1))
        except ValueError:
            continue
        if isinstance(obj, dict) and obj.get("datePublished"):
            return obj
    return {}


def read_blog_html(text):
    """(title, subtitle, author, date shown, ISO date, body Markdown) of a Medium post page; None without one."""
    root = _tree(text)
    art = next((n for n in root.iter() if n.tag == "article"), None)
    if art is None:
        return None
    title_node = next((n for n in art.iter() if n.attrs.get("data-testid") == "storyTitle"
                       or "pw-post-title" in n.cls()), None)
    if title_node is None:
        return None
    clean = _BlogMd.clean
    sub = next((n for n in art.iter() if "pw-subtitle-paragraph" in n.cls()), None)
    # the byline: data-testid in Medium's markup since 2023, pw- classes before
    author = next((n for n in art.iter() if n.attrs.get("data-testid") == "authorName"), None) \
        or next((a for n in art.iter() if "pw-author" in n.cls() for a in n.iter() if a.tag == "a"), None)
    shown = next((n for n in art.iter() if n.attrs.get("data-testid") == "storyPublishDate"
                  or "pw-published-date" in n.cls()), None)
    out = []
    _BlogMd(_heading_shift(n for n in art.iter() if n.attrs.get("id") and "pw-post-title" not in n.cls()
                           and "pw-subtitle-paragraph" not in n.cls()), True).blocks(art, out)
    shown_text = clean(shown.text()) if shown is not None else ""
    iso = _iso_date(_ld_json(text).get("datePublished", "")) or _iso_date(shown_text)
    # an embed (a video, a gist) is a figure the browser fills: the page as served holds it empty
    embeds = sum(1 for n in art.iter() if n.tag == "figure" and not clean(n.text())
                 and not any(d.tag in ("img", "source", "iframe") for d in n.iter()))
    return (clean(title_node.text()).replace("\n", " "),
            clean(sub.text()).replace("\n", " ") if sub is not None else "",
            clean(author.text()) if author is not None else "", shown_text, iso, "\n\n".join(out), embeds)


def read_blog_rss(raw_bytes, url):
    """(title, subtitle, author, date shown, ISO date, body Markdown) of the feed's item for url; None without one."""
    try:
        channel = xml.etree.ElementTree.fromstring(raw_bytes)
    except xml.etree.ElementTree.ParseError:
        return None
    ns = {"content": "http://purl.org/rss/1.0/modules/content/", "dc": "http://purl.org/dc/elements/1.1/"}
    for item in channel.iter("item"):
        link = urllib.parse.unquote((item.findtext("link") or "").split("?")[0])
        if link != urllib.parse.unquote(url):
            continue
        tree = _tree(item.findtext("content:encoded", namespaces=ns) or "")
        for n in list(tree.iter()):
            if n.tag == "img" and "/_/stat" in n.attrs.get("src", ""):  # the feed's view counter
                n.attrs["src"] = ""
        # the feed gives a post's subtitle as the small heading that opens the body
        first = next((c for c in tree.children if isinstance(c, _Node) or c.strip()), None)
        subtitle = ""
        if isinstance(first, _Node) and first.tag == "h4":
            subtitle = _BlogMd.clean(first.text()).replace("\n", " ")
            tree.children.remove(first)
        out = []
        _BlogMd(_heading_shift(tree.iter())).blocks(tree, out)
        if out and " was originally published in " in out[-1]:  # the feed's own footer line
            out.pop()
            if out and out[-1] == "* * *":
                out.pop()
        shown = (item.findtext("pubDate") or "").strip()
        return ((item.findtext("title") or "").strip(), subtitle, (item.findtext("dc:creator", namespaces=ns) or "").strip(),
                shown, _iso_date(shown), "\n\n".join(out), 0)
    return None


def blog(args):
    if os.path.exists(args.out):
        print(f"exists {args.out}")
        return 0
    try:
        with open(args.input, "rb") as f:
            raw_bytes = f.read()
    except OSError:
        print(f"no_post {args.input}")
        return 0
    if args.rss:
        post = read_blog_rss(raw_bytes, args.url)
        content_type = "medium rss content:encoded -> markdown"
    else:
        post = read_blog_html(raw_bytes.decode("utf-8", errors="replace"))
        content_type = "medium article html -> markdown"
    if post is None or not post[5].strip():
        print(f"no_post {args.input}")
        return 0
    title, subtitle, author, shown, iso, body_md, embeds = post
    raw_url = args.via or args.url
    if args.rss:
        how = "the publication's RSS feed"
    elif "web.archive.org/web/" in raw_url:
        how = "a Wayback Machine snapshot of the post's URL"
    else:
        how = "the post's URL"
    values = {
        "title": title,
        "subtitle": subtitle or NOT_SHOWN,
        "author": author or NOT_SHOWN,
        "source_url": args.url,
        "publisher": BLOG_PUBLISHER,
        "kind": "blog",
        "date_published": iso or NOT_SHOWN,
        "date_copied": args.date,
        "content_type": content_type,
        "raw_sha256": hashlib.sha256(raw_bytes).hexdigest(),
        "raw_url": raw_url,
        "extractor": f"tools/pages.py blog {sha256(__file__)}",
        "authenticity": f"post of the Medium publication at blog.palantir.com, read from {how}",
        "use_restriction": "none",
        "notes": ("The post's title, subtitle, author line and date as published, then its body; Medium's"
                  " header, clap, follow, share, sign-in, related posts and footer left out; images by URL."
                  + (f" {embeds} embedded media element(s), empty in the page as served, are not in the copy."
                     if embeds else "")),
    }
    fm = "".join(line + "\n" for line in
                 ["---"] + [f"{k}: {json.dumps(values[k], ensure_ascii=False)}" for k in BLOG_KEYS] + ["---"])
    head = [f"# {title}"]
    if subtitle:
        head.append(f"*{subtitle}*")
    shown = shown or iso or ""  # a page captured soon after the post says "4 days ago": its structured date then
    byline = "\n".join(s for s in (f"Author: {author}" if author else "", f"Published: {shown}" if shown else "") if s)
    if byline:
        head.append(byline)
    body = "\n\n".join(head + [body_md]) + "\n"
    parent = os.path.dirname(args.out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(args.out, "xb") as f:
        f.write((fm + body).encode("utf-8"))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog="pages.py", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="command", required=True)
    p = sub.add_parser("fetch")
    p.add_argument("--urls", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--scrapling", required=True)
    p.add_argument("--pause", type=float, default=1.0)
    p.set_defaults(run=fetch)
    p = sub.add_parser("extract")
    p.add_argument("--raw", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--date", required=True)
    p.set_defaults(run=extract)
    p = sub.add_parser("compare")
    p.add_argument("--manifest", required=True)
    p.add_argument("--raw", required=True)
    p.set_defaults(run=compare)
    p = sub.add_parser("releases")
    p.add_argument("--raw", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--date", required=True)
    p.set_defaults(run=releases)
    p = sub.add_parser("api")
    p.add_argument("--raw", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--date", required=True)
    p.set_defaults(run=api)
    p = sub.add_parser("site")
    p.add_argument("--input", required=True)
    p.add_argument("--url", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--date", required=True)
    p.set_defaults(run=site)
    p = sub.add_parser("community")
    p.add_argument("--input", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--date", required=True)
    p.add_argument("--mode", choices=("staff", "op-only", "all"), default="staff")
    p.set_defaults(run=community)
    p = sub.add_parser("blog")
    p.add_argument("--input", required=True)
    p.add_argument("--url", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--date", required=True)
    p.add_argument("--via", default="")
    p.add_argument("--rss", action="store_true")
    p.set_defaults(run=blog)
    args = ap.parse_args(argv)
    if args.command in ("extract", "releases", "site", "community", "blog") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", args.date):
        ap.error("--date must be YYYY-MM-DD")
    return args.run(args)


if __name__ == "__main__":
    sys.exit(main())
