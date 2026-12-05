"""Check the root palantir/ of this corpus against specs/palantir.md, and render its three indexes.

  python3 -I -B ci/check_palantir.py             check; one line `<code>@<path>[:<line>]` per refusal
  python3 -I -B ci/check_palantir.py --render    write palantir/INDEX.md, palantir/TRENDS.md,
                                                 palantir/SOURCES.md, palantir/talks/INDEX.md and their
                                                 lines of SHA256SUMS, then check
  python3 -I -B ci/check_palantir.py --former P  print the present path of the file that had path P

The tree checked is the directory that holds this file's ci/. While palantir/index/manifest.jsonl
does not exist, nothing is checked: the program prints `palantir: no root` and exits 0.
"""
import datetime
import hashlib
import json
import pathlib
import re
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent

P = "palantir/"
MANIFEST = "palantir/index/manifest.jsonl"
PAGES = "palantir/index/pages.jsonl"
SOURCES_INDEX = "palantir/index/sources.jsonl"
CONCEPTS = "palantir/index/concepts.json"
DECISIONS = "palantir/index/decisions.jsonl"
ROUTES = "palantir/index/routes.jsonl"
INDEX = "palantir/INDEX.md"
TRENDS = "palantir/TRENDS.md"
SOURCES = "palantir/SOURCES.md"
TALKS_INDEX = "palantir/talks/INDEX.md"
TALKS_README = "palantir/talks/README.md"
RENDERED = (INDEX, TRENDS, SOURCES, TALKS_INDEX)
REQUIRED = ("palantir/README.md", CONCEPTS, PAGES, SOURCES_INDEX, DECISIONS, ROUTES)
INDEX_FILES = frozenset((MANIFEST, CONCEPTS, PAGES, SOURCES_INDEX, DECISIONS, ROUTES))

CLASSES = ("documentation", "writing", "talk", "index", "raw")
SOURCE_KINDS = ("blog", "site", "whitepaper", "community", "talk-video")
CELL_IDS = frozenset(["why", "method", "agents"] + [
    f"{layer}-{facet}" for layer in ("language", "engine", "toolchain")
    for facet in ("data", "logic", "action", "security")])
TALK_KEYS = ("event", "title", "session_type", "duration", "video_id", "url", "transcript_source",
             "writer_model", "synthesized")
TRANSCRIPT_SOURCES = ("asr", "youtube-captions", "gemini-video")
ABSOLUTE = re.compile(r"(/|~/|[A-Za-z]:[\\/]|\\\\)")
HEADING = re.compile(r"(#{1,6})[ \t]+(.*?)[ \t]*#*[ \t]*\Z")
ROLES = ("decides", "also", "said")
HEX = re.compile(r"[0-9a-f]{64}\Z")
DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}\Z")
OUTSIDE_NAME = re.compile(r"1[1-9]-")
RENDER_COMMAND = "python3 -I -B ci/check_palantir.py --render"


# ---- reading ---------------------------------------------------------------------------------

def class_of(path):
    """The class of a path from the corpus root, decided by its place alone; None: no place."""
    if not path.startswith(P):
        return None
    parts = path[len(P):].split("/")
    if len(parts) == 1:
        return "index" if parts[0] in ("README.md", "INDEX.md", "TRENDS.md", "SOURCES.md") else None
    top = parts[0]
    if top == "docs":
        return "documentation"
    if top == "writing":
        return "writing"
    if top == "talks":
        return "index" if len(parts) == 2 or parts[-1] == "README.md" else "talk"
    if top == "index":
        return "index"
    if top == "raw":
        return "raw"
    return None


def unquote(value):
    if len(value) >= 2 and value[0] == value[-1] == '"':
        try:
            out = json.loads(value)
            return out if isinstance(out, str) else value[1:-1]
        except ValueError:
            return value[1:-1]
    if len(value) >= 2 and value[0] == value[-1] == "'":
        return value[1:-1].replace("''", "'")
    return value


def front_matter(text):
    """The top-level `key: value` pairs between a first line `---` and the next `---`, or None."""
    lines = text.splitlines()
    if not lines or lines[0].rstrip() != "---":
        return None
    out = {}
    for line in lines[1:]:
        if line.rstrip() == "---":
            return out
        m = re.match(r"([A-Za-z_][A-Za-z0-9_-]*):(.*)\Z", line)
        if m:
            out[m.group(1)] = unquote(m.group(2).strip())
    return None


def flow_list(value):
    """The items of a flow list `[a, b]` of front matter, or None when the value is not one."""
    if not isinstance(value, str) or not (value.startswith("[") and value.endswith("]")):
        return None
    return [unquote(x.strip()) for x in value[1:-1].split(",") if x.strip()]


def talk_ok(fm):
    return (fm is not None and all(fm.get(k) for k in TALK_KEYS)
            and fm["transcript_source"] in TRANSCRIPT_SOURCES and bool(flow_list(fm["synthesized"])))


def body_of(text):
    """The text after the front matter (all of it when there is none)."""
    lines = text.split("\n")
    if lines and lines[0].rstrip() == "---":
        for i in range(1, len(lines)):
            if lines[i].rstrip() == "---":
                return "\n".join(lines[i + 1:])
    return text


def synthesized_ranges(text, names):
    """[first, last] line numbers of each section whose heading is one of names."""
    lines = text.splitlines()
    start = 0
    if lines and lines[0].rstrip() == "---":
        start = next((i + 1 for i in range(1, len(lines)) if lines[i].rstrip() == "---"), 0)
    heads = []
    for i in range(start, len(lines)):
        m = HEADING.match(lines[i])
        if m:
            heads.append((i + 1, len(m.group(1)), m.group(2)))
    out = []
    for k, (n, level, name) in enumerate(heads):
        if name in names:
            end = next((m for m, lv, _ in heads[k + 1:] if lv <= level), len(lines) + 1)
            out.append((n, end - 1))
    return out


def read_text(path):
    return path.read_text(encoding="utf-8", errors="replace")


def jsonl(root, rel):
    """(line number, object or None) for every line of a JSON Lines file."""
    out = []
    for n, line in enumerate(read_text(root / rel).splitlines(), 1):
        try:
            obj = json.loads(line)
        except ValueError:
            obj = None
        out.append((n, obj))
    return out


def is_str(v):
    return isinstance(v, str)


def is_text(v):
    return isinstance(v, str) and v.strip() != ""


def is_str_or_null(v):
    return v is None or isinstance(v, str)


def is_int(v):
    return isinstance(v, int) and not isinstance(v, bool)


def is_lines(v):
    return isinstance(v, list) and len(v) == 2 and all(is_int(x) for x in v)


def is_former(v):
    return isinstance(v, list) and all(is_text(x) for x in v)


def is_silent(v):
    return v is False or is_text(v)


def is_terms(v):
    return isinstance(v, list) and len(v) > 0 and all(is_text(x) for x in v)


MANIFEST_FIELDS = {"path": is_text, "sha256": is_str_or_null, "class": is_str,
                   "source": is_str_or_null, "copied": is_str_or_null,
                   "title": is_str_or_null, "former": is_former}
MANIFEST_OPTIONAL = {"markdown_sha256": is_str, "same_as": is_text}
PAGE_FIELDS = {"url": is_text, "section": is_str, "title": is_str, "path": is_str_or_null}
SOURCE_FIELDS = {"url": is_text, "kind": is_str, "title": is_str,
                 "date_published": is_str_or_null, "path": is_str_or_null}
DECISION_FIELDS = {"id": is_text, "cell": is_str, "question": is_text, "silent": is_silent}
DECISION_OPTIONAL = {"search": is_terms}
ROUTE_FIELDS = {"decision": is_str, "role": is_str, "path": is_str, "lines": is_lines,
                "quote": is_str}
SAID_FIELDS = {"event": is_text, "date": is_str_or_null, "confirms": is_str}
CELL_FIELDS = {"id": is_text, "title": is_text, "definition": is_text}


def shaped(obj, fields):
    return (isinstance(obj, dict) and set(obj) == set(fields)
            and all(check(obj[k]) for k, check in fields.items()))


def manifest_shaped(obj):
    if not isinstance(obj, dict):
        return False
    base = {k: obj[k] for k in MANIFEST_FIELDS if k in obj}
    rest = {k: v for k, v in obj.items() if k not in MANIFEST_FIELDS}
    if not shaped(base, MANIFEST_FIELDS):
        return False
    if not rest:
        return True
    if not set(rest) <= set(MANIFEST_OPTIONAL):
        return False
    if "markdown_sha256" in rest and obj["class"] != "documentation":
        return False
    if "same_as" in rest and obj["class"] not in ("documentation", "writing"):
        return False
    return all(MANIFEST_OPTIONAL[k](v) for k, v in rest.items())


def decision_shaped(obj):
    if not isinstance(obj, dict):
        return False
    base = {k: obj[k] for k in DECISION_FIELDS if k in obj}
    rest = {k: v for k, v in obj.items() if k not in DECISION_FIELDS}
    if not shaped(base, DECISION_FIELDS):
        return False
    return not rest or (obj["silent"] is not False and shaped(rest, DECISION_OPTIONAL))


def route_shaped(obj):
    if not isinstance(obj, dict):
        return False
    base = {k: obj[k] for k in ROUTE_FIELDS if k in obj}
    rest = {k: v for k, v in obj.items() if k not in ROUTE_FIELDS}
    if not shaped(base, ROUTE_FIELDS):
        return False
    if obj["role"] == "said":
        return shaped(rest, SAID_FIELDS)
    if obj["role"] in ("decides", "also"):
        return not rest
    return not rest or shaped(rest, SAID_FIELDS)


def date_ok(v):
    if not DATE.match(v):
        return False
    try:
        datetime.date.fromisoformat(v)
    except ValueError:
        return False
    return True


def normal(text):
    return re.sub(r"\s+", " ", text).strip()


# ---- the check -------------------------------------------------------------------------------

class State:
    """What the check read; the rendering reads it too."""

    def __init__(self, root):
        self.root = root
        self.errors = []
        self.files = []
        self.records = {}
        self.fm = {}
        self.cells = []
        self.decisions = []
        self.routes = []
        self.pages = []
        self.sources = []

    def refuse(self, code, path, line=None):
        self.errors.append(f"{code}@{path}" + (f":{line}" if line is not None else ""))


def check(root, rendering=False):
    """Read and check the tree at root; None when it has no manifest.

    rendering: the two rendered files count as present, since the rendering is about to write them.
    """
    root = pathlib.Path(root)
    if not (root / MANIFEST).is_file():
        return None
    s = State(root)
    base = root / "palantir"
    s.files = sorted(p.relative_to(root).as_posix() for p in base.rglob("*") if p.is_file())
    for d in sorted(p for p in (root / "palantir" / "index").rglob("*") if p.is_dir()):
        s.refuse("index_directory", d.relative_to(root).as_posix())
    check_places(s)
    for rel in REQUIRED:
        if not (root / rel).is_file():
            s.refuse("index_file_missing", rel)
    check_manifest(s, rendering)
    if (root / PAGES).is_file():
        check_pages(s)
    if (root / SOURCES_INDEX).is_file():
        check_sources(s)
    if (root / CONCEPTS).is_file():
        check_concepts(s)
    if (root / DECISIONS).is_file():
        check_decisions(s)
    if (root / ROUTES).is_file():
        check_routes(s)
    check_duplicates(s)
    check_outside(s)
    return s


def check_places(s):
    for rel in s.files:
        if rel.startswith("palantir/index/") and rel not in INDEX_FILES:
            s.refuse("index_file_unknown", rel)
        parts = rel.split("/")
        if len(parts) == 3 and parts[1] == "talks" and rel not in (TALKS_README, TALKS_INDEX):
            s.refuse("hand_index", rel)
        cls = class_of(rel)
        fm = None
        if rel.endswith(".md"):
            fm = front_matter(read_text(s.root / rel))
            if fm is not None and any(ABSOLUTE.match(v) for v in fm.values()):
                s.refuse("foreign_path", rel)
        if cls is None:
            s.refuse("place_unknown", rel)
        elif cls == "talk":
            s.fm[rel] = fm
            if not talk_ok(fm):
                s.refuse("talk_front_matter_missing", rel)


def check_manifest(s, rendering):
    present = set(s.files) - {MANIFEST}
    if rendering:
        present |= set(RENDERED)
    prev = None
    for n, obj in jsonl(s.root, MANIFEST):
        if not manifest_shaped(obj):
            s.refuse("record_invalid", MANIFEST, n)
            continue
        path = obj["path"]
        if prev is not None and path <= prev:
            s.refuse("unsorted", MANIFEST, n)
        prev = path
        s.records.setdefault(path, (n, obj))
        cls = class_of(path)
        if obj["class"] not in CLASSES or (cls is not None and obj["class"] != cls):
            s.refuse("class_differs", MANIFEST, n)
        if obj["copied"] is not None and not date_ok(obj["copied"]):
            s.refuse("date_invalid", MANIFEST, n)
        if path in RENDERED:
            if obj["sha256"] is not None:
                s.refuse("sha256_invalid", MANIFEST, n)
        elif obj["sha256"] is None or not HEX.match(obj["sha256"]):
            s.refuse("sha256_invalid", MANIFEST, n)
        if "markdown_sha256" in obj and not HEX.match(obj["markdown_sha256"]):
            s.refuse("sha256_invalid", MANIFEST, n)
        if path not in present:
            s.refuse("manifest_file_missing", MANIFEST, n)
        elif path not in RENDERED and obj["sha256"] is not None and HEX.match(obj["sha256"]):
            if hashlib.sha256((s.root / path).read_bytes()).hexdigest() != obj["sha256"]:
                s.refuse("checksum_differs", path)
    for rel in sorted(present - set(s.records)):
        s.refuse("manifest_record_missing", rel)
    sources, held = {}, {}
    for path, (n, obj) in s.records.items():
        for f in obj["former"]:
            held[f] = held.get(f, 0) + 1
    for path, (n, obj) in sorted(s.records.items(), key=lambda kv: kv[1][0]):
        if class_of(path) in ("documentation", "writing") and obj["source"] is not None:
            if obj["source"] in sources:
                s.refuse("source_duplicate", MANIFEST, n)
            sources.setdefault(obj["source"], path)
        for f in dict.fromkeys(obj["former"]):
            if held[f] > 1:
                s.refuse("former_duplicate", MANIFEST, n)
            if (s.root / f).exists():
                s.refuse("former_exists", MANIFEST, n)


def check_pages(s):
    prev = None
    for n, obj in jsonl(s.root, PAGES):
        if not shaped(obj, PAGE_FIELDS):
            s.refuse("record_invalid", PAGES, n)
            continue
        if prev is not None and obj["url"] <= prev:
            s.refuse("unsorted", PAGES, n)
        prev = obj["url"]
        path = obj["path"]
        if path is not None:
            rec = s.records.get(path)
            if rec is None or class_of(path) != "documentation" or rec[1]["source"] != obj["url"]:
                s.refuse("page_path_invalid", PAGES, n)
        s.pages.append(obj)


def check_sources(s):
    prev = None
    for n, obj in jsonl(s.root, SOURCES_INDEX):
        if not shaped(obj, SOURCE_FIELDS):
            s.refuse("record_invalid", SOURCES_INDEX, n)
            continue
        if prev is not None and obj["url"] <= prev:
            s.refuse("unsorted", SOURCES_INDEX, n)
        prev = obj["url"]
        if obj["kind"] not in SOURCE_KINDS:
            s.refuse("source_kind_unknown", SOURCES_INDEX, n)
        path = obj["path"]
        if path is not None:
            rec = s.records.get(path)
            if rec is None or class_of(path) not in ("writing", "talk") or rec[1]["source"] != obj["url"]:
                s.refuse("source_path_invalid", SOURCES_INDEX, n)
        s.sources.append(obj)


def check_concepts(s):
    try:
        data = json.loads(read_text(s.root / CONCEPTS))
    except ValueError:
        data = None
    cells = data if isinstance(data, list) else []
    s.cells = [c for c in cells if isinstance(c, dict) and is_text(c.get("id"))]
    ids = [c.get("id") for c in cells if isinstance(c, dict)]
    ok = (isinstance(data, list) and all(shaped(c, CELL_FIELDS) for c in cells)
          and len(ids) == len(set(ids)) and set(ids) == CELL_IDS)
    if not ok:
        s.refuse("concepts_invalid", CONCEPTS)


def check_decisions(s):
    cell_ids = {c["id"] for c in s.cells}
    prev = None
    for n, obj in jsonl(s.root, DECISIONS):
        if not decision_shaped(obj):
            s.refuse("record_invalid", DECISIONS, n)
            continue
        if prev is not None and obj["id"] == prev:
            s.refuse("decision_duplicate", DECISIONS, n)
        elif prev is not None and obj["id"] < prev:
            s.refuse("unsorted", DECISIONS, n)
        prev = obj["id"]
        if obj["cell"] not in cell_ids:
            s.refuse("cell_unknown", DECISIONS, n)
        if len(obj["question"].encode("utf-8")) > 160:
            s.refuse("question_too_long", DECISIONS, n)
        s.decisions.append((n, obj))


def check_routes(s):
    ids = {d["id"] for _, d in s.decisions}
    decided = set()
    prev = None
    lengths = {}
    synthesized = {}
    for n, obj in jsonl(s.root, ROUTES):
        if not route_shaped(obj):
            s.refuse("record_invalid", ROUTES, n)
            continue
        s.routes.append((n, obj))
        key = (obj["decision"], obj["path"], obj["lines"])
        if prev is not None and key <= prev:
            s.refuse("unsorted", ROUTES, n)
        prev = key
        if obj["decision"] not in ids:
            s.refuse("route_decision_unknown", ROUTES, n)
        role, path = obj["role"], obj["path"]
        if role not in ROLES:
            s.refuse("role_unknown", ROUTES, n)
        if "date" in obj and obj["date"] is not None and not date_ok(obj["date"]):
            s.refuse("date_invalid", ROUTES, n)
        if "confirms" in obj and obj["confirms"] != "not_documented":
            c = obj["confirms"]
            if c not in s.records or class_of(c) != "documentation":
                s.refuse("confirms_invalid", ROUTES, n)
        a, b = obj["lines"]
        if b - a > 80:
            s.refuse("lines_too_long", ROUTES, n)
        words = len(obj["quote"].split())
        if not 6 <= words <= 30:
            s.refuse("quote_length", ROUTES, n)
        if path not in s.records:
            s.refuse("route_path_unknown", ROUTES, n)
            continue
        cls = class_of(path)
        if cls not in ("documentation", "writing", "talk"):
            s.refuse("route_class_refused", ROUTES, n)
            continue
        if role in ("decides", "also") and cls not in ("documentation", "writing"):
            s.refuse("role_requires_copy", ROUTES, n)
        if role == "said" and cls != "talk":
            s.refuse("role_requires_talk", ROUTES, n)
        if role == "said" and cls == "talk":
            fm = s.fm.get(path)
            if fm is not None and fm.get("event") and fm["event"] != obj["event"]:
                s.refuse("said_event_differs", ROUTES, n)
        if s.records[path][1].get("same_as") is not None:
            s.refuse("same_as_routed", ROUTES, n)
        if role == "decides" and cls == "documentation":
            decided.add(obj["decision"])
        f = s.root / path
        if not f.is_file():
            continue
        lines = lengths.setdefault(path, read_text(f).splitlines())
        names = flow_list((s.fm.get(path) or {}).get("synthesized")) if cls == "talk" else None
        if names:
            spans = synthesized.setdefault(path, synthesized_ranges("\n".join(lines), names))
            if any(a <= last and first <= b for first, last in spans):
                s.refuse("route_into_synthesis", ROUTES, n)
        if not 1 <= a <= b <= len(lines):
            s.refuse("lines_out_of_range", ROUTES, n)
        elif 6 <= words <= 30 and normal(obj["quote"]) not in normal("\n".join(lines[a - 1:b])):
            s.refuse("quote_not_found", ROUTES, n)
    for n, d in s.decisions:
        if d["silent"] is False and d["id"] not in decided:
            s.refuse("decision_undecided", DECISIONS, n)
        if d["silent"] is not False and d["id"] in decided:
            s.refuse("silent_decided", DECISIONS, n)


def check_duplicates(s):
    """Files of class documentation or writing with one body must lead by same_as to one file."""
    same_as = {p: obj.get("same_as") for p, (_, obj) in s.records.items()}

    def primary(p):
        seen = set()
        while same_as.get(p) is not None and p not in seen:
            seen.add(p)
            p = same_as[p]
        return p

    groups = {}
    for rel in s.files:
        if class_of(rel) in ("documentation", "writing") and rel in s.records:
            body = normal(body_of(read_text(s.root / rel)))
            key = hashlib.sha256(body.encode("utf-8")).hexdigest()
            groups.setdefault(key, []).append(rel)
    for paths in groups.values():
        if len(paths) < 2:
            continue
        first = primary(paths[0])
        for rel in paths[1:]:
            if primary(rel) != first:
                s.refuse("duplicate_body", rel)


def check_outside(s):
    for top in ("docs", "sources", "text"):
        d = s.root / top
        if not d.is_dir():
            continue
        for p in sorted(d.rglob("*")):
            if not p.is_file():
                continue
            rel = p.relative_to(s.root).as_posix()
            if "palantir" in rel.lower() or (top != "docs" and OUTSIDE_NAME.match(p.name)):
                s.refuse("outside_root", rel)


def check_rendered(s):
    for rel, text in render(s).items():
        f = s.root / rel
        if not f.is_file() or f.read_bytes() != text.encode("utf-8"):
            s.refuse("render_differs", rel)


# ---- rendering -------------------------------------------------------------------------------

def cell_text(v):
    return str(v).replace("\\", "\\\\").replace("|", "\\|").replace("\n", " ")


def ref(route):
    a, b = route["lines"]
    return f"{route['path']}:{a}-{b}"


def latest(said):
    """The said route of the greatest event, then the greatest date, null dates last; ties: first."""
    best = None
    for r in said:
        k = (r["event"], r["date"] is not None, r["date"] or "")
        if best is None or k > best[0]:
            best = (k, r)
    return best[1] if best else None


def render(s):
    by_decision = {}
    for _, r in s.routes:
        by_decision.setdefault(r["decision"], []).append(r)
    question = {d["id"]: d["question"] for _, d in s.decisions}

    def label(i):
        q = question.get(i)
        return f"`{cell_text(i)}`: {cell_text(q)}" if q is not None else f"`{cell_text(i)}`"

    def refs(i, role):
        return "; ".join(ref(r) for r in by_decision.get(i, []) if r["role"] == role)

    def last_said(i):
        r = latest([r for r in by_decision.get(i, []) if r["role"] == "said"])
        return ref(r) if r else ""

    out = [f"Rendered by `{RENDER_COMMAND}` from {CONCEPTS}, {DECISIONS} and {ROUTES};"
           " do not edit it by hand.", "",
           "# Palantir: decisions by the order of use", "",
           "One row a decision: the passages that decide it, those that add to it, and what"
           " Palantir most recently said of it in a talk. Read only the lines a route names.", ""]
    for c in s.cells:
        out += [f"## {cell_text(c.get('title', ''))} (`{c['id']}`)", "",
                cell_text(c.get("definition", "")), ""]
        rows = [d for _, d in s.decisions if d["cell"] == c["id"] and d["silent"] is False]
        if not rows:
            out += ["No decision yet.", ""]
            continue
        out += ["| Decision | Decides | Also | Latest said |", "| --- | --- | --- | --- |"]
        for d in rows:
            i = d["id"]
            out.append(f"| {label(i)} | {refs(i, 'decides')} | {refs(i, 'also')} | {last_said(i)} |")
        out.append("")
    out += ["## Silent decisions", "",
            "The publisher decides none of these; each names the search that showed it.", ""]
    silent = [d for _, d in s.decisions if d["silent"] is not False]
    if silent:
        out += ["| Decision | Cell | Search | Also | Latest said |",
                "| --- | --- | --- | --- | --- |"]
        for d in silent:
            i = d["id"]
            out.append(f"| {label(i)} | `{cell_text(d['cell'])}` | {cell_text(d['silent'])}"
                       f" | {refs(i, 'also')} | {last_said(i)} |")
        out.append("")
    else:
        out += ["None.", ""]
    index = "\n".join(out[:-1]) + "\n"

    talks = [(rel, fm) for rel, fm in sorted(s.fm.items()) if fm is not None and fm.get("event")]
    events = sorted({fm["event"] for _, fm in talks}, key=lambda e: e.encode("utf-8"), reverse=True)
    cell_of = {d["id"]: d["cell"] for _, d in s.decisions}
    out = [f"Rendered by `{RENDER_COMMAND}` from the front matter of the session files under"
           f" palantir/talks/ and from {ROUTES}; do not edit it by hand.", "",
           "# Palantir: what was said, by event", "",
           "From the newest event: its session files, then the routes of role said by cell, each"
           " with the documentation that confirms it.", ""]
    if not events:
        out += ["No session file yet.", ""]
    for e in events:
        out += [f"## {cell_text(e)}", "", "| File | Title | Session type | Duration |",
                "| --- | --- | --- | --- |"]
        for rel, fm in talks:
            if fm["event"] == e:
                out.append(f"| {rel} | {cell_text(fm.get('title', ''))} |"
                           f" {cell_text(fm.get('session_type', ''))} |"
                           f" {cell_text(fm.get('duration', ''))} |")
        out += ["", "### Said, by cell", ""]
        said = [r for _, r in s.routes if r["role"] == "said" and r.get("event") == e]
        any_cell = False
        for c in s.cells:
            rows = [r for r in said if cell_of.get(r["decision"]) == c["id"]]
            if not rows:
                continue
            any_cell = True
            out += [f"#### {cell_text(c.get('title', ''))} (`{c['id']}`)", "",
                    "| Decision | Said | Confirmed by |", "| --- | --- | --- |"]
            for r in rows:
                conf = r.get("confirms")
                conf = "not documented yet" if conf == "not_documented" else cell_text(conf)
                out.append(f"| {label(r['decision'])} | {ref(r)} | {conf} |")
            out.append("")
        if not any_cell:
            out += ["No route of role said yet.", ""]
    trends = "\n".join(out[:-1]) + "\n"

    out = [f"Rendered by `{RENDER_COMMAND}` from the front matter of the session files under"
           " palantir/talks/; do not edit it by hand.", "",
           "# Palantir talks: session files by event", "",
           f"{len(talks)} session files of {len(events)} events, from the newest event. Cite only"
           " a file's transcript: the sections its `synthesized` names were written by a model"
           " and are never cited.", ""]
    if not events:
        out += ["No session file yet.", ""]
    for e in events:
        rows = [(rel, fm) for rel, fm in talks if fm["event"] == e]
        out += [f"## {cell_text(e)} ({len(rows)} session{'' if len(rows) == 1 else 's'})", "",
                "| File | Title | Session type | Duration | Video | Transcript source | Writer model"
                " | Synthesized |", "| --- | --- | --- | --- | --- | --- | --- | --- |"]
        for rel, fm in rows:
            synth = ", ".join(flow_list(fm.get("synthesized")) or [])
            out.append(f"| {rel} | {cell_text(fm.get('title', ''))} |"
                       f" {cell_text(fm.get('session_type', ''))} |"
                       f" {cell_text(fm.get('duration', ''))} | {cell_text(fm.get('url', ''))} |"
                       f" {cell_text(fm.get('transcript_source', ''))} |"
                       f" {cell_text(fm.get('writer_model', ''))} | {cell_text(synth)} |")
        out.append("")
    talks_index = "\n".join(out[:-1]) + "\n"

    def product_of(page):
        p = urllib.parse.urlparse(page["url"]).path.lstrip("/")
        if p.startswith("docs/"):
            p = p[len("docs/"):]
        seg = p.split("/", 1)[0]
        if seg:
            return seg
        return page["section"].split("/", 1)[0] if page["section"] else "other"

    by_prod = {}
    for p in s.pages:
        prod = product_of(p)
        by_prod.setdefault(prod, {}).setdefault(p["section"], []).append(p)
    by_kind = {}
    for src in s.sources:
        by_kind.setdefault(src["kind"], []).append(src)

    out = [f"Rendered by `{RENDER_COMMAND}` from {PAGES} and {SOURCES_INDEX};"
           " do not edit it by hand.", "",
           "# Palantir: sources by product, section and kind", "",
           "Hierarchical catalog of documentation pages and other official publications.", ""]
    out += ["## Summary", ""]
    if by_prod or by_kind:
        out += ["| Group | Copied | Total |", "| --- | --- | --- |"]
        for prod in sorted(by_prod, key=lambda x: x.encode("utf-8")):
            all_p = [p for sec in by_prod[prod].values() for p in sec]
            copied = sum(1 for p in all_p if p["path"] is not None)
            out.append(f"| `docs/{cell_text(prod)}` | {copied} | {len(all_p)} |")
        for kind in sorted(by_kind, key=lambda x: x.encode("utf-8")):
            all_s = by_kind[kind]
            copied = sum(1 for r in all_s if r["path"] is not None)
            out.append(f"| `{cell_text(kind)}` | {copied} | {len(all_s)} |")
        out.append("")
    else:
        out += ["No sources yet.", ""]

    out += ["## Documentation", ""]
    if not by_prod:
        out += ["No documentation page cataloged yet.", ""]
    for prod in sorted(by_prod, key=lambda x: x.encode("utf-8")):
        out += [f"### {cell_text(prod)}", ""]
        for sec in sorted(by_prod[prod], key=lambda x: x.encode("utf-8")):
            rows = by_prod[prod][sec]
            copied = sum(1 for p in rows if p["path"] is not None)
            sec_label = sec if sec else "(root)"
            out += [f"#### {cell_text(sec_label)} ({copied}/{len(rows)} copied)", "",
                    "| Title | Copy | URL |", "| --- | --- | --- |"]
            for p in rows:
                copy_cell = cell_text(p["path"]) if p["path"] is not None else "not copied"
                out.append(f"| {cell_text(p['title'])} | {copy_cell} | {cell_text(p['url'])} |")
            out.append("")

    out += ["## Other publications", ""]
    if not by_kind:
        out += ["No other publication cataloged yet.", ""]
    for kind in sorted(by_kind, key=lambda x: x.encode("utf-8")):
        rows = sorted(by_kind[kind], key=lambda r: r["url"].encode("utf-8"))
        dated = sorted([r for r in rows if r["date_published"] is not None],
                       key=lambda r: r["date_published"].encode("utf-8"), reverse=True)
        undated = [r for r in rows if r["date_published"] is None]
        ordered = dated + undated
        copied = sum(1 for r in ordered if r["path"] is not None)
        out += [f"### {cell_text(kind)} ({copied}/{len(ordered)} copied)", "",
                "| Date | Title | Copy | URL |", "| --- | --- | --- | --- |"]
        for r in ordered:
            date_cell = cell_text(r["date_published"]) if r["date_published"] is not None else "—"
            copy_cell = cell_text(r["path"]) if r["path"] is not None else "not copied"
            out.append(f"| {date_cell} | {cell_text(r['title'])} | {copy_cell} | {cell_text(r['url'])} |")
        out.append("")

    sources = "\n".join(out[:-1]) + "\n"
    return {INDEX: index, TRENDS: trends, SOURCES: sources, TALKS_INDEX: talks_index}


def write_sums(root, texts):
    """Write the lines of SHA256SUMS of the given files anew, keeping the list's order."""
    f = root / "SHA256SUMS"
    if not f.is_file():
        return
    lines = f.read_text(encoding="utf-8").splitlines(keepends=True)

    def path_of(line):
        return line.rstrip("\n").split("  ", 1)[-1]

    for rel, text in sorted(texts.items()):
        new = f"{hashlib.sha256(text.encode('utf-8')).hexdigest()}  {rel}\n"
        at = [i for i, line in enumerate(lines) if path_of(line) == rel]
        if at:
            lines[at[0]] = new
            continue
        i = next((i for i, line in enumerate(lines) if path_of(line) > rel), len(lines))
        lines.insert(i, new)
    f.write_text("".join(lines), encoding="utf-8")


# ---- the command -----------------------------------------------------------------------------

def report(s):
    print("\n".join(s.errors + [f"palantir: {len(s.files)} files, {len(s.routes)} routes,"
                                f" {len(s.errors)} errors"]))
    return 1 if s.errors else 0


def former(root, path):
    if not (root / MANIFEST).is_file():
        return None
    for _, obj in jsonl(root, MANIFEST):
        if manifest_shaped(obj) and (obj["path"] == path or path in obj["former"]):
            return obj["path"]
    return None


def main(argv, root=ROOT):
    if len(argv) == 2 and argv[0] == "--former":
        present = former(root, argv[1])
        if present is None:
            print(f"palantir: no file had {argv[1]}", file=sys.stderr)
            return 1
        print(present)
        return 0
    if argv not in ([], ["--render"]):
        print(__doc__.strip(), file=sys.stderr)
        return 2
    s = check(root, rendering=argv == ["--render"])
    if s is None:
        print("palantir: no root")
        return 0
    if argv == ["--render"]:
        if s.errors:
            return report(s)
        texts = render(s)
        for rel, text in texts.items():
            (root / rel).write_bytes(text.encode("utf-8"))
        write_sums(root, texts)
        s = check(root)
    check_rendered(s)
    return report(s)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
