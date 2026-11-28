"""Move everything of Palantir into the root palantir/ and write its manifest and its page list.

  python3 -I -B tools/move_palantir.py            move, then write the indexes and rewrite the consumers
  python3 -I -B tools/move_palantir.py --plan     print the moves, one `old -> new` a line; change nothing

Every move is a rename: the bytes of a file never change. The rules, from the page of the unit that
made the root:

- a copy whose front matter gives a source URL under https://www.palantir.com/docs/ goes to
  palantir/docs/<the URL's path after /docs/, a final slash dropped>.md; the announcements excerpt
  goes to palantir/docs/foundry/announcements/2026-11-ontology-excerpt.md;
- a copy of another page of the publisher goes to palantir/writing/blog/<slug>.md for
  blog.palantir.com and to palantir/writing/site/<slug>.md otherwise (slug: the URL's last segment);
- docs/palantir/devcon/<event>/<file> goes to palantir/talks/<event>/<file>, a file directly under
  devcon/ to palantir/talks/;
- provenance goes under palantir/raw/: devcon/_work/ to raw/talks-refinement/, sources/palantir/ to
  raw/talks/, sources/1[1-9]-*.html to raw/pages/, sources/extra/palantir/ to raw/pages/extra/,
  text/1[1-9]-* to raw/text/, the routing catalog and the citation map to raw/catalogs/;
- of two copies with one source, the one copied later takes the path and the other goes to
  raw/superseded/<its old file name>.

Then it writes palantir/index/pages.jsonl (every documentation URL the routing catalog lists, and
every documentation copy's source), replaces each former path in the consumer files by its present
path, and writes palantir/index/manifest.jsonl last, with `former` kept from the manifest before.
Run again on its own result, it changes nothing.
"""
import hashlib
import json
import os
import pathlib
import re
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
P = "palantir/"
MANIFEST = "palantir/index/manifest.jsonl"
PAGES = "palantir/index/pages.jsonl"
RENDERED = ("palantir/INDEX.md", "palantir/TRENDS.md")
CATALOG = "docs/palantir/00-official-docs-routing.md"
DOCS = "https://www.palantir.com/docs/"
EXPLICIT = {
    "docs/palantir/20-foundry-announcements-2026-11-ontology-excerpt.md":
        "palantir/docs/foundry/announcements/2026-11-ontology-excerpt.md",
    CATALOG: "palantir/raw/catalogs/00-official-docs-routing.md",
    "docs/palantir/_citation_map.md": "palantir/raw/catalogs/_citation_map.md",
}
CONSUMERS = ("ROUTES.md", "llms.txt", "README.md", "docs/00-LIFE-CYCLE-DESIGN-PLAYBOOK.md",
             "docs/spec-driven-development/00-SPEC-DRIVEN-DEVELOPMENT-PLAYBOOK.md")
PAGE_NAME = re.compile(r"1[1-9]-")
DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}\Z")


class Stop(Exception):
    pass


# ---- reading -----------------------------------------------------------------------------------

def files_under(root, rel):
    d = root / rel
    if not d.is_dir():
        return []
    return sorted(p.relative_to(root).as_posix() for p in d.rglob("*") if p.is_file())


def front_matter(path):
    """The top-level `key: value` pairs of a Markdown file's front matter, or {}."""
    if path.suffix != ".md":
        return {}
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    if not lines or lines[0].rstrip() != "---":
        return {}
    out = {}
    for line in lines[1:]:
        if line.rstrip() == "---":
            return out
        m = re.match(r"([A-Za-z_][A-Za-z0-9_-]*):(.*)\Z", line)
        if m:
            v = m.group(2).strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                v = v[1:-1]
            out[m.group(1)] = v
    return {}


def first_heading(path):
    if path.suffix != ".md":
        return None
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("# "):
            return line[2:].strip() or None
    return None


def source_of(fm):
    for key in ("source_url", "url"):
        v = fm.get(key, "")
        if v.startswith(("https://", "http://")):
            return v
    return None


def canonical(url):
    """A documentation URL as one key: no query, no fragment, one final slash."""
    u = urllib.parse.urlsplit(url)
    path = u.path if u.path.endswith("/") else u.path + "/"
    return urllib.parse.urlunsplit((u.scheme, u.netloc, path, "", ""))


def is_doc(url):
    return url.startswith(DOCS)


def doc_path(url):
    rest = urllib.parse.urlsplit(url).path[len("/docs/"):].strip("/")
    return f"palantir/docs/{rest}.md"


def class_of(path):
    parts = path[len(P):].split("/")
    if len(parts) == 1:
        return "index" if parts[0] in ("README.md", "INDEX.md", "TRENDS.md") else None
    top = parts[0]
    if top == "docs":
        return "documentation"
    if top == "writing":
        return "writing"
    if top == "talks":
        return "index" if len(parts) == 2 or parts[-1] == "README.md" else "talk"
    return top if top in ("index", "raw") else None


# ---- the plan ------------------------------------------------------------------------------------

def copy_target(root, old):
    """The place of a copy of a publisher's page, and its source and copy date."""
    fm = front_matter(root / old)
    src = source_of(fm)
    copied = fm.get("date_copied") if DATE.match(fm.get("date_copied", "")) else None
    if old in EXPLICIT:
        return EXPLICIT[old], src, copied
    if src is None:
        raise Stop(f"no_source@{old}")
    host = urllib.parse.urlsplit(src).netloc
    if is_doc(src):
        return doc_path(src), src, copied
    if host == "blog.palantir.com" or host.endswith(".palantir.com") or host == "palantir.com":
        slug = [s for s in urllib.parse.urlsplit(src).path.split("/") if s]
        slug = slug[-1] if slug else "index"
        kind = "blog" if host == "blog.palantir.com" else "site"
        return f"palantir/writing/{kind}/{slug}.md", src, copied
    raise Stop(f"source_not_the_publisher@{old}")


def plan(root):
    """[(old, new)] for every file of Palantir outside the root."""
    moves, copies = [], []
    for old in files_under(root, "docs/palantir"):
        rest = old[len("docs/palantir/"):]
        if rest.startswith("devcon/_work/"):
            moves.append((old, "palantir/raw/talks-refinement/" + rest[len("devcon/_work/"):]))
        elif rest.startswith("devcon/"):
            moves.append((old, "palantir/talks/" + rest[len("devcon/"):]))
        elif old in EXPLICIT and EXPLICIT[old].startswith("palantir/raw/"):
            moves.append((old, EXPLICIT[old]))
        elif "/" in rest and not rest.startswith("extra/"):
            raise Stop(f"no_rule@{old}")
        else:
            copies.append((old,) + copy_target(root, old))
    for old in files_under(root, "sources/palantir"):
        moves.append((old, "palantir/raw/talks/" + old[len("sources/palantir/"):]))
    for old in files_under(root, "sources/extra/palantir"):
        moves.append((old, "palantir/raw/pages/extra/" + old[len("sources/extra/palantir/"):]))
    for top, kind in (("sources", "pages"), ("text", "text")):
        d = root / top
        if d.is_dir():
            for p in sorted(d.iterdir()):
                if p.is_file() and PAGE_NAME.match(p.name):
                    moves.append((f"{top}/{p.name}", f"palantir/raw/{kind}/{p.name}"))
    # Of two copies with one source, the later copy takes the path; ties keep the later old path.
    by_target = {}
    for old, new, src, copied in copies:
        by_target.setdefault(new, []).append((copied or "", old))
    superseded = []
    for new, group in sorted(by_target.items()):
        group.sort()
        for _, old in group[:-1]:
            moves.append((old, "palantir/raw/superseded/" + old.rsplit("/", 1)[-1]))
            superseded.append((old, group[-1][1]))
        moves.append((group[-1][1], new))
    targets = [new for _, new in moves]
    dup = sorted({t for t in targets if targets.count(t) > 1})
    if dup:
        raise Stop(f"target_twice@{dup[0]}")
    return sorted(moves), superseded


def move(root, moves):
    for old, new in moves:
        if (root / new).exists():
            raise Stop(f"target_exists@{new}")
    for old, new in moves:
        (root / new).parent.mkdir(parents=True, exist_ok=True)
        os.rename(root / old, root / new)
    for top in ("docs/palantir", "sources/palantir", "sources/extra/palantir"):
        d = root / top
        if d.is_dir():
            for sub in sorted((p for p in d.rglob("*") if p.is_dir()), reverse=True):
                sub.rmdir()
            d.rmdir()


# ---- the records ---------------------------------------------------------------------------------

def former_before(root):
    out = {}
    f = root / MANIFEST
    if f.is_file():
        for line in f.read_text(encoding="utf-8").splitlines():
            obj = json.loads(line)
            out[obj["path"]] = obj["former"]
    return out


def present_of(formers, old):
    for path, former in formers.items():
        if old in former:
            return path
    return None


def manifest(root, formers):
    paths = set(files_under(root, "palantir")) - {MANIFEST}
    paths |= set(RENDERED)
    out = []
    for path in sorted(paths):
        f = root / path
        cls = class_of(path)
        if cls is None:
            raise Stop(f"place_unknown@{path}")
        fm = front_matter(f) if f.is_file() else {}
        src = source_of(fm)
        if src is not None and cls == "documentation" and is_doc(src):
            src = canonical(src)
        copied = fm.get("date_copied") if DATE.match(fm.get("date_copied", "")) else None
        title = fm.get("title") or (first_heading(f) if f.is_file() else None)
        if path in RENDERED:
            sha, title = None, None
        else:
            sha = hashlib.sha256(f.read_bytes()).hexdigest()
        out.append({"path": path, "sha256": sha, "class": cls, "source": src, "copied": copied,
                    "title": title, "former": formers.get(path, [])})
    return out


LINK = re.compile(r"\[([^\]]*)\]\((https://www\.palantir\.com/docs/[^)\s]*)\)")
BARE = re.compile(r"https://www\.palantir\.com/docs/[^)\s|`>\"\]]*")


def catalog_pages(text):
    """{canonical url: title or ""} of every documentation page the catalog lists, first title kept."""
    pages = {}
    for line in text.splitlines():
        titled = {}
        for m in LINK.finditer(line):
            t = m.group(1).replace("↗", "").strip()
            if t.startswith(("http://", "https://")) or t.endswith(".md") or not t:
                t = ""
            titled.setdefault(m.group(2), t)
        for m in BARE.finditer(line):
            url = m.group(0)
            leaf = urllib.parse.urlsplit(url).path.rstrip("/").rsplit("/", 1)[-1]
            if leaf == "404" or "." in leaf:
                continue
            key = canonical(url)
            t = titled.get(url, "")
            if key not in pages or (not pages[key] and t):
                pages[key] = t
    return pages


def section_of(url):
    parts = urllib.parse.urlsplit(url).path[len("/docs/"):].strip("/").split("/")
    return "/".join(parts[:-1]) if len(parts) > 1 else parts[0]


def page_records(root, records, catalog):
    pages = catalog_pages((root / catalog).read_text(encoding="utf-8"))
    copy_of = {}
    for r in records:
        if r["class"] == "documentation" and r["source"] is not None:
            copy_of[r["source"]] = r["path"]
            pages.setdefault(r["source"], "")
    return [{"url": url, "section": section_of(url), "title": pages[url],
             "path": copy_of.get(url)}
            for url in sorted(pages, key=lambda u: u.encode("utf-8"))]


def write_jsonl(path, objs):
    text = "".join(json.dumps(o, ensure_ascii=False) + "\n" for o in objs)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.is_file() or path.read_text(encoding="utf-8") != text:
        path.write_text(text, encoding="utf-8")


def rewrite_consumers(root, formers):
    """Replace every former path in the consumer files by its present path, in one pass."""
    present = {old: path for path, former in formers.items() for old in former}
    if not present:
        return
    alt = "|".join(re.escape(o) for o in sorted(present, key=len, reverse=True))
    pattern = re.compile(r"(?:(?<=reference-docs/)|(?<![\w./-]))(" + alt + r")(?![\w/-])")
    for rel in CONSUMERS:
        f = root / rel
        text = f.read_text(encoding="utf-8")
        new = pattern.sub(lambda m: present[m.group(1)], text)
        if new != text:
            f.write_text(new, encoding="utf-8")


# ---- the command -----------------------------------------------------------------------------------

def main(argv, root=ROOT):
    if argv not in ([], ["--plan"]):
        print(__doc__.strip(), file=sys.stderr)
        return 2
    try:
        moves, superseded = plan(root)
        if argv == ["--plan"]:
            print("\n".join(f"{o} -> {n}" for o, n in moves))
            print("\n".join(f"superseded: {o} by {n}" for o, n in superseded))
            return 0
        formers = former_before(root)
        move(root, moves)
        for old, new in moves:
            formers.setdefault(new, []).append(old)
        catalog = present_of(formers, CATALOG)
        if catalog is None:
            raise Stop(f"catalog_missing@{CATALOG}")
        records = manifest(root, formers)
        write_jsonl(root / PAGES, page_records(root, records, catalog))
        rewrite_consumers(root, formers)
        write_jsonl(root / MANIFEST, manifest(root, formers))
    except Stop as e:
        print(f"move_palantir: {e}", file=sys.stderr)
        return 1
    print(f"move_palantir: {len(moves)} moved, {len(superseded)} superseded")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
