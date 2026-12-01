"""Fetch pages of the publisher's documentation, turn them into copies, compare copies with the publisher.

  python3 -I -B tools/pages.py fetch --urls <file> --out <dir> --scrapling <program> [--pause <seconds>]
  python3 -I -B tools/pages.py extract --raw <dir> --out <dir> --date <YYYY-MM-DD>
  python3 -I -B tools/pages.py compare --manifest <file> --raw <dir>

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

DETECTOR = "corpus-pages-compare"
PUBLISHER = "Palantir (Foundry documentation)"
DOCS_URL = "https://www.palantir.com/docs"
NOTE = "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
NOT_SHOWN = "not shown on the page"
RAW_PAGES = "palantir/raw/pages"
COPIES = "palantir/docs"
FETCH_TIMEOUT = "40"
RUN_LIMIT = 180  # seconds a program may run, beyond its own --timeout
KEYS = ("title", "source_url", "publisher", "date_published", "date_copied", "note")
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


def read_page(raw_bytes):
    """(markdown, title, slug) of a fetched page, or None when it holds no copyable Markdown."""
    try:
        parser = _NextData()
        parser.feed(raw_bytes.decode("utf-8"))
        parser.close()
        if not parser.found:
            return None
        props = json.loads("".join(parser.parts))["props"]["pageProps"]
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


def slug_path(slug):
    """The slug without its first and last slash, when it is a usable path; else None."""
    if slug.startswith("/"):
        slug = slug[1:]
    if slug.endswith("/"):
        slug = slug[:-1]
    return clean_path(slug)


def front_matter(title, slug, date):
    values = {
        "title": title,
        "source_url": DOCS_URL + slug,
        "publisher": PUBLISHER,
        "date_published": NOT_SHOWN,
        "date_copied": date,
        "note": NOTE,
    }
    lines = ["---"] + [f"{k}: {json.dumps(values[k], ensure_ascii=False)}" for k in KEYS] + ["---"]
    return "".join(line + "\n" for line in lines)


NOTE_LINE = f"note: {json.dumps(NOTE, ensure_ascii=False)}\n".encode("utf-8")


def body_of(copy):
    """The bytes after the closing --- line of a front matter that carries this tool's note; else None."""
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
        if line == NOTE_LINE:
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
            page = read_page(f.read())
    except OSError:
        page = None
    if page is None:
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
    fetched = page[0].encode("utf-8")
    body = body_of(raw_copy)
    if body is not None:
        return "same" if body == fetched else "differs"
    if isinstance(markdown_sha256, str) and HEX.match(markdown_sha256):
        return "same" if hashlib.sha256(fetched).hexdigest() == markdown_sha256 else "differs"
    return "not_comparable"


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
    args = ap.parse_args(argv)
    if args.command == "extract" and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", args.date):
        ap.error("--date must be YYYY-MM-DD")
    return args.run(args)


if __name__ == "__main__":
    sys.exit(main())
