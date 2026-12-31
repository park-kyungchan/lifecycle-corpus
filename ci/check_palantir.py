"""Check the root palantir/ of this corpus against specs/palantir.md, and render its navigation.

  python3 -I -B ci/check_palantir.py             check; one line `<code>@<path>[:<line>]` per refusal
  python3 -I -B ci/check_palantir.py --render    write palantir/START.md, INDEX.md, TRENDS.md,
                                                 SOURCES.md, talks/INDEX.md and every file under
                                                 palantir/maps/ (removing a map no longer rendered)
                                                 and their lines of SHA256SUMS, then check
  python3 -I -B ci/check_palantir.py --former P  print the present path of the file that had path P

The tree checked is the directory that holds this file's ci/. While palantir/index/manifest.jsonl
does not exist, nothing is checked: the program prints `palantir: no root` and exits 0.
"""
import datetime
import hashlib
import json
import pathlib
import os
import tempfile
import re
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent


class Root:
    """A root of the corpus, as the engine of this program reads it (designs/anthropic.md section 3).

    name: the root's directory; places: the class of each directory directly under it (a place not
    named has no class, R4); top_index: the files directly under it of class index; cells: the ids of
    concepts.json; source_kinds: the kinds of sources.jsonl, and kind_class the label of each kind;
    required: the index files that must exist; index_files: every file index/ may hold; deciding: the
    classes on which a route of role decides decides its decision (R25) and whose titles and headings a
    silent decision's search reads (R50); rendered: the rendered files outside maps/ (sha256 null,
    R13), bounded: those of them with a byte bound (R41); outside: (word, name pattern) of R38, or None;
    renderer: the class that renders the navigation (Render, or a subclass of it); program: the path of
    the program that renders it; sources_title: the heading of a kind's sources map; usage: the text
    printed on a usage error (None: this module's own).
    """

    def __init__(self, name, *, places, top_index, cells, source_kinds, kind_class, required, index_files,
                 deciding, rendered, bounded, outside=None, renderer=None, program="ci/check_palantir.py",
                 sources_title="Other publications", usage=None):
        self.name, self.places, self.top_index, self.cells = name, dict(places), tuple(top_index), frozenset(cells)
        self.source_kinds, self.kind_class = tuple(source_kinds), dict(kind_class)
        self.required, self.index_files = tuple(required), tuple(index_files)
        self.deciding, self.rendered, self.bounded = tuple(deciding), tuple(rendered), tuple(bounded)
        self.outside, self.renderer, self.program = outside, renderer, program
        self.sources_title, self.usage = sources_title, usage


PALANTIR = Root(
    "palantir",
    places={"docs": "documentation", "writing": "writing", "talks": "talk", "index": "index", "maps": "index",
            "raw": "raw"},
    top_index=("README.md", "START.md", "INDEX.md", "TRENDS.md", "SOURCES.md"),
    cells=["why", "method", "agents"] + [f"{layer}-{facet}" for layer in ("language", "engine", "toolchain")
                                         for facet in ("data", "logic", "action", "security")],
    source_kinds=("blog", "site", "whitepaper", "community", "talk-video"),
    kind_class={"blog": "publisher writing", "site": "publisher writing", "whitepaper": "publisher writing",
                "community": "community threads", "talk-video": "talk transcripts"},
    required=("README.md", "index/concepts.json", "index/pages.jsonl", "index/sources.jsonl",
              "index/decisions.jsonl", "index/routes.jsonl"),
    index_files=("manifest.jsonl", "concepts.json", "pages.jsonl", "sources.jsonl", "decisions.jsonl",
                 "routes.jsonl", "aliases.jsonl", "conflicts.jsonl", "changes.jsonl", "cards.jsonl", "items.jsonl"),
    deciding=("documentation",),
    rendered=("INDEX.md", "TRENDS.md", "SOURCES.md", "talks/INDEX.md", "START.md"),
    bounded=("INDEX.md", "TRENDS.md", "SOURCES.md", "START.md"),
    outside=("palantir", re.compile(r"1[1-9]-")))


def use(root):
    """Bind the names of the root-dependent paths, patterns and sets of this module to a root: every
    function below reads them when it runs. The module binds PALANTIR when it loads."""
    p = root.name + "/"
    g = globals()
    g.update(
        ROOT_CONFIG=root, ROOT_NAME=root.name, P=p,
        ITEMS=p + "index/items.jsonl", MANIFEST=p + "index/manifest.jsonl", PAGES=p + "index/pages.jsonl",
        SOURCES_INDEX=p + "index/sources.jsonl", CONCEPTS=p + "index/concepts.json",
        DECISIONS=p + "index/decisions.jsonl", ROUTES=p + "index/routes.jsonl",
        ALIASES=p + "index/aliases.jsonl", CONFLICTS=p + "index/conflicts.jsonl",
        CHANGES=p + "index/changes.jsonl", CARDS=p + "index/cards.jsonl", SUPERSEDED=p + "raw/superseded/",
        INDEX=p + "INDEX.md", TRENDS=p + "TRENDS.md", SOURCES=p + "SOURCES.md", TALKS_INDEX=p + "talks/INDEX.md",
        TALKS_README=p + "talks/README.md", START=p + "START.md", MAPS=p + "maps/",
        ALIASES_MAP=p + "maps/aliases.md",
        RENDERED=tuple(p + x for x in root.rendered), BOUNDED=frozenset(p + x for x in root.bounded),
        REQUIRED=tuple(p + x for x in root.required),
        INDEX_FILES=frozenset(p + "index/" + x for x in root.index_files),
        PLACES=root.places, TOP_INDEX=root.top_index, SOURCE_KINDS=root.source_kinds, CELL_IDS=root.cells,
        KIND_CLASS=root.kind_class, DECIDING=root.deciding, OUTSIDE=root.outside,
        RENDER_COMMAND=f"python3 -I -B {root.program} --render",
        NAME=re.compile(re.escape(p) + r"[^\s`|;:,()\[\]<>\"'*]+"),
        MONTH_FILE=re.compile(re.escape(p) + r"docs/([^/]+)/announcements/([0-9]{4}-[0-9]{2})\.md\Z"),
        YEAR_FILE=re.compile(re.escape(p) + r"docs/([^/]+)/release-notes/([0-9]{4})\.md\Z"),
        API_JSON=p + "raw/api-json/", API_PAGE=re.compile(re.escape(p) + r"docs/[^/]+/api/.+\.md\Z"))


use(PALANTIR)
BOUND = 40960
LINE_MAX = 400
START_LINES = 150
START_MONTHS = 6
START_ALIAS_LINES = 6

CLASSES = ("documentation", "writing", "talk", "index", "raw")
TALK_KEYS = ("event", "title", "session_type", "duration", "video_id", "url", "transcript_source",
             "writer_model", "synthesized")
TRANSCRIPT_SOURCES = ("asr", "youtube-captions", "gemini-video")
ABSOLUTE = re.compile(r"(/|~/|[A-Za-z]:[\\/]|\\\\)")
HEADING = re.compile(r"(#{1,6})[ \t]+(.*?)[ \t]*#*[ \t]*\Z")
ROLES = ("decides", "also", "said")
HEX = re.compile(r"[0-9a-f]{64}\Z")
DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}\Z")
FENCE = re.compile(r" {0,3}(`{3,}|~{3,})")
PUBLISHED = re.compile(r"Date published:[\s*_]*([0-9]{4}-[0-9]{2}-[0-9]{2})")
RELEASE_DATE = re.compile(r"- Date: ([A-Z][a-z]+) ([0-9]{1,2}), ([0-9]{4})((?: \|[^|]*)*)\Z")
MONTH_NAMES = {name: i for i, name in enumerate(
    ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
     "November", "December"), 1)}
MARKS = (("rename", re.compile(r"(?i:\brenam|\bnow (?:called|named|known as)\b|\bformerly\b"
                               r"|\bpreviously (?:called|named|known))")),
         ("deprecation", re.compile(r"(?i:deprecat|\bsunset|end[- ]of[- ](?:life|support)"
                                    r"|\bretir(?:e|ed|es|ing|ement)\b|\bno longer (?:available|supported))")),
         ("GA", re.compile(r"\bGA\b|(?i:generally available|general availability)")))
SERVED = "## Content as served"
POINTER = re.compile(r"Content as served \(([^)\n]*)\), as JSON: (\S*)\Z")
_NAMED = r"(?:[\"“*_`]+[A-Za-z.]|\[?[A-Z])"
_CAPITAL = r"[\"“*_`]*\[?[A-Z]"
RENAME = re.compile("|".join((
    r"(?i:\bformerly)(?:\s+(?:known\s+as|called|named))?\s+(?:an?\s+|the\s+)?" + _NAMED,
    r"(?i:\bpreviously)\s+(?:known\s+as|called|named)\s+(?:an?\s+|the\s+)?" + _NAMED,
    r"\b(?:was|were|is|are|be|been)\s+renamed(?:\s+from\s+[^.;:,]{1,60}?)?(?:\s+(?:to|as))?\s+(?:the\s+)?" + _NAMED,
    r"\b(?:is|are)\s+now\s+(?:called|named|known\s+as)\s+(?:the\s+)?" + _CAPITAL,
    r"(?:^#{1,6}[ \t]+[^.;:]*?|^[ \t]*|\b(?:and|[Ww]e)[ \t]+)(?i:renamed)[ \t]+(?:[^.;:,]{0,60}?[ \t])?(?:to|as)[ \t]+"
    r"(?:the[ \t]+)?" + _NAMED)))
RENAME_WORD = re.compile(r"(?i:formerly|previously|renamed|now (?:called|named|known))")
LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
MARKUP = re.compile(r"[*_`\"“”'’\\\[\]]")
WRITING_KINDS = {"blog": "blog", "site": "site", "whitepapers": "whitepaper"}
CELL_LEGEND = ("Each decision: its routes as `role: path:a-b · class · § the heading the lines are"
               " under`. decides: the docs passage that decides it; also: a passage that adds to it;"
               " said: what a talk said (a talk, never documentation), the latest first. Read only those"
               " lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by"
               " that conflict: every value with its lines, date and class, which value is current and"
               " why; the conflicts of this cell close the map.")
ALIASES_LEGEND = ("One line a name and an earlier name of it, as a docs copy says: the name, the earlier"
                  " name, and each passage `path:a-b` that says so. Search for both names; a source that"
                  " uses the earlier name speaks of the same thing.")
DOCS_LEGEND = ("One line a copy: path, title, copy date, length; then its level-2 headings as `line"
               " heading` and its level-3 headings as `line › heading`. A section runs from its"
               " heading's line to the line before the next heading. Read only those lines (`sed -n"
               " 'a,bp' path`) and cite `path:a-b`; a copy marked \"same body as\" is cited by"
               " the copy it names.")
DOCS_API = (" API endpoint pages are listed by title and path only: each holds its description lines"
            " and ends with a line naming the raw file of its JSON body (palantir/raw/api-json/, never"
            " cited).")
CHANGES_LEGEND = ("Each entry: the date it was published, its `path:a-b` in a docs copy, its"
                  " heading, [rename], [deprecation] or [GA] where its heading or type says so, and for a"
                  " release note its application and type. Give that date when you cite a change, and"
                  " say which older passage it supersedes; a docs copy of a page shows the page as of"
                  " its copy date.")
TALKS_LEGEND = ("Each route of role said: the decision, the transcript lines, and the docs copy that"
                " confirms it or `not documented yet`. Cite a talk as a talk (\"said at <event>\"),"
                " never as documentation.")
SOURCES_DOCS_LEGEND = ("By section of the catalog: one line a page, its title, its copy (or"
                       " `not copied`) and its URL.")
SOURCES_KIND_LEGEND = ("Newest first, undated last: one line a publication, its date, title, copy (or"
                       " `not copied`) and URL.")
START_ORDER = [
    "1. Read this file. Then run the search (\"Search\" below) with the question's key words and read the",
    "   indented notes under each hit.",
    "2. Open the map of the question's cell (table \"Cells\" below): each decision with the lines that",
    "   decide it, add to it and what a talk said, each with its source's class and the heading it is under.",
    "3. Then, for what a product does, the docs map of its section (\"Maps and indexes\" below lists one",
    "   file per product, which lists its sections); for what changed and when, the changes map of the",
    "   month (\"Newest months of changes\" below; every month in palantir/TRENDS.md).",
    "4. Read only the line ranges a map names: `sed -n '<a>,<b>p' <path>`. Never read a copy whole.",
    "5. Cite each passage you use as `path:a-b`, with its class and, for a change, its date.",
]
START_RULES = [
    "Write every answer in this form: the five parts, numbered, in this order; a part with nothing in it says \"none"
    " found\". First go through the `answer checklist:` that ends the output of tools/find.py, line by line.",
    "",
    "1. Answer: the current value, with the date it became current (GA, available, renamed, deprecated) when find.py"
    " gave one (`announced:`, `published:`).",
    "2. Out of date: each older or conflicting statement (an older page, announcement, release note, talk, writing or"
    " community post): what it says, `path:a-b`, its date, and why it is superseded.",
    "3. Qualifiers: the scope, the exceptions and the kind of limit of each passage cited, and the second half of a"
    " two-part answer, worded as the passage words them (\"only\", \"except\", \"not\", \"applies to\").",
    "4. Sources: the class of each claim (documentation, announcement, release note, talk, writing, community); for a"
    " claim only a talk or a writing makes, also what the documentation says on it, or that it says nothing.",
    "5. Not in the corpus: what was searched for (the words given to find.py) and not found; say \"not in the corpus\""
    " only after the maps and the search below found nothing.",
    "",
    "- Run tools/find.py first. For every hit you use, read its indented notes and act on them:",
    "  - `announced:` dates the changes to the page: give that date (announcement, GA, deprecation). When the oldest",
    "    announced entry says what the page no longer says (a stage, a limit, a name), name that older statement and",
    "    say it is out of date. `published:` dates an announcement or a release note.",
    "  - `conflict`: the passages disagree: cite both, and say which is current and why (its `Current:` and `Why:`).",
    "    `also known as:` gives the earlier names: give both. `<n> lines` is the length of the file: never cite a",
    "    line past it.",
    "- Name the class of each source: docs copy (palantir/docs/; an announcement or a release note under its",
    "  announcements/ or release-notes/), talk transcript (the `## Transcript` section of a file under",
    "  palantir/talks/<event>/), publisher writing (blog, site or whitepaper under palantir/writing/), community thread",
    "  (palantir/writing/community/). Prefer docs copies for what the product does, and talks for what Palantir said",
    "  or plans. When a talk or a writing says more than the docs, say which class says it.",
    "- Give the date of any change and say which older passage it supersedes; cite both. A docs copy shows its page",
    "  as of its copy date; a statement older than a dated change is out of date: say so. When two passages disagree,",
    "  cite both and say which is current and why (the later dated one; a docs copy over a talk or a writing for what",
    "  the product does). Each fact under \"Known conflicts\" below is such a pair.",
    "- Never cite palantir/index/, palantir/maps/, palantir/raw/, this file or another index, a talk's synthesized",
    "  sections (its front matter's `synthesized`: TL;DR, Outline, Key facts, Corrections log; nor its `summary`),",
    "  or a copy that a docs map marks \"same body as\" another: cite that one.",
    "- A talk was transcribed from its video: a name or a number can be misheard. Where a talk and a docs copy",
    "  differ, the copy says what is documented.",
]


# ---- reading ---------------------------------------------------------------------------------

def class_of(path):
    """The class of a path from the corpus root, decided by its place alone; None: no place."""
    if not path.startswith(P):
        return None
    parts = path[len(P):].split("/")
    if len(parts) == 1:
        return "index" if parts[0] in TOP_INDEX else None
    cls = PLACES.get(parts[0])
    if cls == "talk" and (len(parts) == 2 or parts[-1] == "README.md"):
        return "index"
    return cls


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


def is_hex(v):
    return isinstance(v, str) and bool(HEX.match(v))


def is_basis(v):
    """A non-empty list of {path, sha256}, one item a path."""
    return (isinstance(v, list) and len(v) > 0
            and all(isinstance(x, dict) and set(x) == {"path", "sha256"} and is_text(x["path"])
                    and is_hex(x["sha256"]) for x in v)
            and len({x["path"] for x in v}) == len(v))


def is_shas(v):
    return isinstance(v, list) and len(v) > 0 and all(is_hex(x) for x in v) and len(set(v)) == len(v)


def is_values(v):
    return isinstance(v, list) and len(v) >= 2 and all(shaped(x, VALUE_FIELDS) for x in v)


MANIFEST_FIELDS = {"path": is_text, "sha256": is_str_or_null, "class": is_str,
                   "source": is_str_or_null, "copied": is_str_or_null,
                   "title": is_str_or_null, "former": is_former}
MANIFEST_OPTIONAL = {"markdown_sha256": is_str, "same_as": is_text, "former_sha": is_shas}
COPY_CLASSES = ("documentation", "writing", "talk")
# R59: the members a record of a copy may hold beside those above; check_manifest holds their form
IDENTITY = ("item", "aliases", "publisher_state", "duplicate_of")
PUBLISHER_STATES = ("listed", "removed", "unlisted")
REMOVED_SHOWN = "removed by its publisher"
PAGE_FIELDS = {"url": is_text, "section": is_str, "title": is_str, "path": is_str_or_null}
SOURCE_FIELDS = {"url": is_text, "kind": is_str, "title": is_str,
                 "date_published": is_str_or_null, "path": is_str_or_null}
DECISION_FIELDS = {"id": is_text, "cell": is_str, "question": is_text, "silent": is_silent,
                   "basis": is_basis}
SILENT_FIELDS = {"search": is_terms}
ROUTE_FIELDS = {"decision": is_str, "role": is_str, "path": is_str, "lines": is_lines,
                "quote": is_str}
SAID_FIELDS = {"event": is_text, "date": is_str_or_null, "confirms": is_str}
DECIDES_FIELDS = {"basis": is_basis}
CELL_FIELDS = {"id": is_text, "title": is_text, "definition": is_text}
VALUE_FIELDS = {"value": is_text, "path": is_text, "lines": is_lines, "date": is_str_or_null,
                "class": is_str}
CONFLICT_FIELDS = {"id": is_text, "fact": is_text, "values": is_values, "current": is_text,
                   "why": is_text, "basis": is_basis}
ALIAS_FIELDS = {"old": is_text, "new": is_text, "path": is_text, "lines": is_lines, "basis": is_basis}
CHANGE_FIELDS = {"path": is_text, "old_sha": is_hex, "new_sha": is_hex, "date": is_str}
# R62: the kind a change row may hold beside CHANGE_FIELDS
CHANGE_KINDS = ("publisher", "rendition")


def shaped(obj, fields):
    return (isinstance(obj, dict) and set(obj) == set(fields)
            and all(check(obj[k]) for k, check in fields.items()))


def manifest_shaped(obj):
    if not isinstance(obj, dict):
        return False
    base = {k: obj[k] for k in MANIFEST_FIELDS if k in obj}
    rest = {k: v for k, v in obj.items() if k not in MANIFEST_FIELDS and k not in IDENTITY}
    if not shaped(base, MANIFEST_FIELDS):
        return False
    if not rest:
        return True
    if not set(rest) <= set(MANIFEST_OPTIONAL):
        return False
    if "markdown_sha256" in rest and obj["class"] != "documentation":
        return False
    if ("same_as" in rest or "former_sha" in rest) and obj["class"] not in ("documentation", "writing"):
        return False
    return all(MANIFEST_OPTIONAL[k](v) for k, v in rest.items())


def identity_shaped(obj):
    """R59: the form of the members of IDENTITY a record holds (publisher_state a string here; its value
    is R60's): item and each alias a non-empty string, aliases a list without a repeat or the copy's own
    item, duplicate_of a non-empty string."""
    if "item" in obj and not is_text(obj["item"]):
        return False
    if "aliases" in obj:
        v = obj["aliases"]
        if not is_former(v) or len(set(v)) != len(v) or item_key(obj) in v:
            return False
    if "publisher_state" in obj and not is_str(obj["publisher_state"]):
        return False
    return "duplicate_of" not in obj or is_text(obj["duplicate_of"])


def removed(obj):
    """R61: a record of a copy whose publisher removed it."""
    return obj.get("class") in COPY_CLASSES and obj.get("publisher_state") == "removed"


def decision_shaped(obj):
    if not isinstance(obj, dict):
        return False
    base = {k: obj[k] for k in DECISION_FIELDS if k in obj}
    rest = {k: v for k, v in obj.items() if k not in DECISION_FIELDS}
    if not shaped(base, DECISION_FIELDS):
        return False
    return not rest if obj["silent"] is False else shaped(rest, SILENT_FIELDS)


def route_shaped(obj):
    if not isinstance(obj, dict):
        return False
    base = {k: obj[k] for k in ROUTE_FIELDS if k in obj}
    rest = {k: v for k, v in obj.items() if k not in ROUTE_FIELDS}
    if not shaped(base, ROUTE_FIELDS):
        return False
    if obj["role"] == "said":
        return shaped(rest, SAID_FIELDS)
    if obj["role"] == "decides":
        return shaped(rest, DECIDES_FIELDS)
    if obj["role"] == "also":
        return not rest
    return not rest or shaped(rest, SAID_FIELDS) or shaped(rest, DECIDES_FIELDS)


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


def plain(text):
    """A text compared for a name: links reduced to their text, emphasis, quotes and brackets left out,
    white space runs as one space, lower case."""
    return normal(MARKUP.sub("", LINK.sub(r"\1", text))).lower()


def superseded_path(path, sha):
    """The place of a copy replaced by a refresh: palantir/raw/superseded/<path under palantir/>@<sha12>."""
    rel = path[len(P):] if path.startswith(P) else path
    stem, dot, ext = rel.rpartition(".")
    if not dot or "/" in ext:
        stem, ext = rel, ""
    return f"{SUPERSEDED}{stem}@{sha[:12]}" + (f".{ext}" if ext else "")


def api_json_path(path):
    """R57: the raw file of an API endpoint page's JSON body: palantir/raw/api-json/<path under palantir/>
    with .json for its .md."""
    rel = path[len(P):] if path.startswith(P) else path
    return f"{API_JSON}{rel[:-3] if rel.endswith('.md') else rel}.json"


def prose(text):
    """(line number, line) of a Markdown text outside its front matter and code fences, up to the
    JSON body of an API page (a line beginning `## Content as served`)."""
    lines = text.split("\n")
    start = 0
    if lines and lines[0].rstrip() == "---":
        start = next((i + 1 for i in range(1, len(lines)) if lines[i].rstrip() == "---"), 0)
    fence = None
    for i in range(start, len(lines)):
        line = lines[i]
        if fence is not None:
            bare = line.strip()
            if bare and set(bare) == {fence[0]} and len(bare) >= len(fence):
                fence = None
            continue
        m = FENCE.match(line)
        if m:
            fence = m.group(1)
            continue
        if line.startswith(SERVED):
            return
        yield i + 1, line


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
        self.conflicts = []
        self.aliases = []
        self.changes = []
        self.texts = {}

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
    base = root / P
    s.files = sorted(p.relative_to(root).as_posix() for p in base.rglob("*") if p.is_file())
    for d in sorted(p for p in (root / P / "index").rglob("*") if p.is_dir()):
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
    if (root / CONFLICTS).is_file():
        check_conflicts(s)
    if (root / ALIASES).is_file():
        check_aliases(s)
    check_changes(s)
    if (root / CARDS).is_file():
        check_cards(s)
    check_silence(s)
    check_duplicates(s)
    check_api(s)
    check_outside(s)
    return s


def check_places(s):
    for rel in s.files:
        if rel.startswith(P + "index/") and rel not in INDEX_FILES:
            s.refuse("index_file_unknown", rel)
        parts = rel.split("/")
        if len(parts) == 3 and parts[1] == "talks" and "talks" in PLACES and rel not in (TALKS_README, TALKS_INDEX):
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
    present = {rel for rel in s.files if not rel.startswith(MAPS)} - {MANIFEST, ITEMS}
    if rendering:
        present |= set(RENDERED)
    prev = None
    for n, obj in jsonl(s.root, MANIFEST):
        if not manifest_shaped(obj):
            s.refuse("record_invalid", MANIFEST, n)
            continue
        path = obj["path"]
        if path.startswith(MAPS) or path == ITEMS:
            s.refuse("record_invalid", MANIFEST, n)
            continue
        if prev is not None and path <= prev:
            s.refuse("unsorted", MANIFEST, n)
        prev = path
        cls = class_of(path)
        differs = obj["class"] not in CLASSES or (cls is not None and obj["class"] != cls)
        if differs:
            s.refuse("class_differs", MANIFEST, n)
        if any(k in obj for k in IDENTITY):
            # R59, R60: a record refused class_differs is refused for nothing else; a member refused is
            # not held, so that nothing after reads it
            held = {k: v for k, v in obj.items() if k not in IDENTITY}
            if differs:
                pass
            elif obj["class"] not in COPY_CLASSES or not identity_shaped(obj):
                s.refuse("record_invalid", MANIFEST, n)
            else:
                held.update((k, obj[k]) for k in IDENTITY if k in obj)
                if "publisher_state" in held and held["publisher_state"] not in PUBLISHER_STATES:
                    s.refuse("publisher_state_unknown", MANIFEST, n)
                    del held["publisher_state"]
            obj = held
        s.records.setdefault(path, (n, obj))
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
    for path, (n, obj) in sorted(s.records.items(), key=lambda kv: kv[1][0]):
        if "duplicate_of" not in obj:
            continue
        target = s.records.get(obj["duplicate_of"])
        if ("same_as" in obj or target is None or obj["duplicate_of"] == path
                or target[1]["class"] not in COPY_CLASSES or class_of(obj["duplicate_of"]) != target[1]["class"]
                or "same_as" in target[1] or "duplicate_of" in target[1]):
            s.refuse("duplicate_of_invalid", MANIFEST, n)
    sources, held = {}, {}
    for path, (n, obj) in s.records.items():
        for f in obj["former"]:
            held[f] = held.get(f, 0) + 1
    for path, (n, obj) in sorted(s.records.items(), key=lambda kv: kv[1][0]):
        if obj["class"] in ("documentation", "writing", "talk") and obj["source"] is not None:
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
        if role == "decides" and cls in DECIDING:
            decided.add(obj["decision"])
        if role == "decides" and stale(s, obj["basis"], [path]):
            s.refuse("basis_stale", ROUTES, n)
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
    rests = {}
    for _, r in s.routes:
        if r["role"] == "decides":
            rests.setdefault(r["decision"], set()).add(r["path"])
    for n, d in s.decisions:
        if d["silent"] is False and d["id"] not in decided:
            s.refuse("decision_undecided", DECISIONS, n)
        if d["silent"] is not False and d["id"] in decided:
            s.refuse("silent_decided", DECISIONS, n)
        if stale(s, d["basis"], rests.get(d["id"], ())):
            s.refuse("basis_stale", DECISIONS, n)


def stale(s, basis, needed=()):
    """True when a basis does not hold, as the manifest holds it, the sha256 of each path it names and
    of every path the record rests on."""
    have = {b["path"]: b["sha256"] for b in basis}
    for path in set(have) | set(needed):
        rec = s.records.get(path)
        if path not in have or rec is None or rec[1]["sha256"] != have[path]:
            return True
    return False


def passage(s, path, lines, classes, codes):
    """Check a passage path:lines that a record names; codes collects the refusals. The text of the
    file, or None."""
    rec = s.records.get(path)
    if rec is None:
        codes.add("route_path_unknown")
        return None
    if class_of(path) not in classes:
        codes.add("route_class_refused")
        return None
    if rec[1].get("same_as") is not None:
        codes.add("same_as_routed")
    a, b = lines
    if b - a > 80:
        codes.add("lines_too_long")
    f = s.root / path
    if not f.is_file():
        return None
    text = s.texts.get(path)
    if text is None:
        text = s.texts[path] = read_text(f)
    if not 1 <= a <= b <= len(text.splitlines()):
        codes.add("lines_out_of_range")
        return None
    return text


def check_conflicts(s):
    cell_ids = {c["id"] for c in s.cells}
    prev = None
    for n, obj in jsonl(s.root, CONFLICTS):
        if not shaped(obj, CONFLICT_FIELDS):
            s.refuse("record_invalid", CONFLICTS, n)
            continue
        codes = set()
        if prev is not None and obj["id"] <= prev:
            codes.add("unsorted")
        prev = obj["id"]
        if obj["id"].split(".", 1)[0] not in cell_ids or "." not in obj["id"]:
            codes.add("cell_unknown")
        for v in obj["values"]:
            if v["date"] is not None and not date_ok(v["date"]):
                codes.add("date_invalid")
            if v["class"] != class_of(v["path"]):
                codes.add("class_differs")
            passage(s, v["path"], v["lines"], ("documentation", "writing", "talk"), codes)
        if stale(s, obj["basis"], [v["path"] for v in obj["values"]]):
            codes.add("basis_stale")
        for code in sorted(codes):
            s.refuse(code, CONFLICTS, n)
        s.conflicts.append(obj)


def check_aliases(s):
    prev = None
    for n, obj in jsonl(s.root, ALIASES):
        if not shaped(obj, ALIAS_FIELDS) or plain(obj["old"]) == plain(obj["new"]):
            s.refuse("record_invalid", ALIASES, n)
            continue
        codes = set()
        key = (obj["new"], obj["old"], obj["path"])
        if prev is not None and key <= prev:
            codes.add("unsorted")
        prev = key
        text = passage(s, obj["path"], obj["lines"], ("documentation", "writing"), codes)
        if text is not None:
            a, b = obj["lines"]
            span = plain("\n".join(text.splitlines()[a - 1:b]))
            if plain(obj["old"]) not in span or plain(obj["new"]) not in span:
                codes.add("quote_not_found")
        if stale(s, obj["basis"], [obj["path"]]):
            codes.add("basis_stale")
        for code in sorted(codes):
            s.refuse(code, ALIASES, n)
        s.aliases.append(obj)


def check_changes(s):
    """R56: each former_sha of a copy has its change, and each change its replaced copy; R62: a change's
    kind, where present, is publisher or rendition."""
    seen = set()
    if (s.root / CHANGES).is_file():
        prev = None
        for n, obj in jsonl(s.root, CHANGES):
            held = {k: v for k, v in obj.items() if k != "kind"} if isinstance(obj, dict) else obj
            if not shaped(held, CHANGE_FIELDS):
                s.refuse("record_invalid", CHANGES, n)
                continue
            if "kind" in obj and not (isinstance(obj["kind"], str) and obj["kind"] in CHANGE_KINDS):
                s.refuse("change_kind_unknown", CHANGES, n)
            key = (obj["date"], obj["path"], obj["old_sha"])
            if prev is not None and key <= prev:
                s.refuse("unsorted", CHANGES, n)
            prev = key
            if not date_ok(obj["date"]):
                s.refuse("date_invalid", CHANGES, n)
            rec = s.records.get(obj["path"])
            shas = (rec[1].get("former_sha") or []) if rec else []
            if obj["old_sha"] not in shas:
                s.refuse("change_invalid", CHANGES, n)
            else:
                i = shas.index(obj["old_sha"])
                if obj["new_sha"] != (shas[i + 1] if i + 1 < len(shas) else rec[1]["sha256"]):
                    s.refuse("change_invalid", CHANGES, n)
                seen.add((obj["path"], obj["old_sha"]))
            old = s.records.get(superseded_path(obj["path"], obj["old_sha"]))
            if old is None or old[1]["sha256"] != obj["old_sha"]:
                s.refuse("superseded_missing", CHANGES, n)
            s.changes.append(obj)
    for path, (n, obj) in sorted(s.records.items(), key=lambda kv: kv[1][0]):
        if any((path, sha) not in seen for sha in obj.get("former_sha") or []):
            s.refuse("change_invalid", MANIFEST, n)


def check_cards(s):
    for n, obj in jsonl(s.root, CARDS):
        if not isinstance(obj, dict) or not is_basis(obj.get("basis")):
            s.refuse("record_invalid", CARDS, n)
        elif stale(s, obj["basis"]):
            s.refuse("basis_stale", CARDS, n)


def check_silence(s):
    """R50: no term of a silent decision's search is in the title or a level-1 to level-3 heading of a
    copy of a deciding class (documentation for palantir/)."""
    silent = [(n, d) for n, d in s.decisions if d["silent"] is not False and d.get("search")]
    if not silent:
        return
    names = []
    for rel in s.files:
        rec = s.records.get(rel)
        if class_of(rel) not in DECIDING or rec is None or rec[1].get("same_as"):
            continue
        names.append(rec[1].get("title") or "")
        names += [h for _, level, h in outline(read_text(s.root / rel))[1] if level <= 3]
    names = "\n".join(names)
    for n, d in silent:
        for term in d["search"]:
            if re.search(r"(?<![A-Za-z0-9])" + re.escape(term.strip()) + r"(?![A-Za-z0-9])", names, re.I):
                s.refuse("silent_has_hits", DECISIONS, n)
                break


def check_rename(s, rel, text, held):
    """R52: a line of a documentation copy saying a name was formerly, previously or is now known as
    another, or was renamed, needs an alias record of that copy."""
    rec = s.records.get(rel)
    if (class_of(rel) != "documentation" or rec is None or rec[1].get("same_as") or rel in held
            or not rel.endswith(".md") or not RENAME_WORD.search(text.split("\n" + SERVED, 1)[0])):
        return
    for n, line in prose(text):
        if RENAME.search(line):
            s.refuse("alias_missing", rel, n)
            return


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
    held = {a["path"] for a in s.aliases}
    for rel in s.files:
        if class_of(rel) in ("documentation", "writing") and rel in s.records:
            text = read_text(s.root / rel)
            check_rename(s, rel, text, held)
            body = normal(body_of(text))
            key = hashlib.sha256(body.encode("utf-8")).hexdigest()
            groups.setdefault(key, []).append(rel)
    for paths in groups.values():
        if len(paths) < 2:
            continue
        first = primary(paths[0])
        for rel in paths[1:]:
            if primary(rel) != first:
                s.refuse("duplicate_body", rel)


def check_api(s):
    """R57: an API endpoint page holds no JSON body; its last line names the raw file that holds it."""
    for rel in s.files:
        if not API_PAGE.match(rel):
            continue
        lines = read_text(s.root / rel).split("\n")
        if lines and lines[-1] == "":
            lines.pop()
        for n, line in enumerate(lines, 1):
            if line.startswith(SERVED):
                s.refuse("api_json_inline", rel, n)
                break
            if line.startswith("Content as served ("):
                m = POINTER.match(line)
                if (m is None or n != len(lines) or m.group(2) != api_json_path(rel)
                        or not (s.root / m.group(2)).is_file()):
                    s.refuse("api_json_missing", rel, n)
                break


def check_outside(s):
    if OUTSIDE is None:
        return
    word, outside_name = OUTSIDE
    for top in ("docs", "sources", "text"):
        d = s.root / top
        if not d.is_dir():
            continue
        for p in sorted(d.rglob("*")):
            if not p.is_file():
                continue
            rel = p.relative_to(s.root).as_posix()
            if word in rel.lower() or (top != "docs" and outside_name.match(p.name)):
                s.refuse("outside_root", rel)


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


def by_bytes(x):
    return x.encode("utf-8")


def rendered_line(sources):
    return f"Rendered by `{RENDER_COMMAND}` from {sources}; do not edit it by hand."


def size_of(lines):
    return sum(len(line.encode("utf-8")) + 1 for line in lines)


def wrap_line(line, indent="  "):
    """A line over LINE_MAX characters broken at spaces into continuation lines, indented; nothing is
    cut, so a word longer than the bound stays whole (and is refused size_exceeded)."""
    if len(line) <= LINE_MAX:
        return [line]
    body = line.lstrip(" ")
    lead = line[:len(line) - len(body)]
    words = body.split(" ")
    out, cur = [], lead + words[0]
    for word in words[1:]:
        if len(cur) + 1 + len(word) > LINE_MAX and cur.strip():
            out.append(cur)
            cur = lead + indent + word
        else:
            cur += " " + word
    out.append(cur)
    return out


def pack(prefix, items, sep=" · "):
    """Items joined by sep into lines of at most LINE_MAX characters, each beginning with prefix."""
    out, cur = [], None
    for item in items:
        if cur is not None and len(cur) + len(sep) + len(item) <= LINE_MAX:
            cur += sep + item
            continue
        if cur is not None:
            out += wrap_line(cur)
        cur = prefix + item
    if cur is not None:
        out += wrap_line(cur)
    return out


def outline(text):
    """(number of lines, [(line, level, heading)]) of a Markdown text: its headings outside the front
    matter and the code fences, with lines numbered as `sed -n` numbers them."""
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    start = 0
    if lines and lines[0].rstrip() == "---":
        start = next((i + 1 for i in range(1, len(lines)) if lines[i].rstrip() == "---"), 0)
    heads, fence = [], None
    for i in range(start, len(lines)):
        line = lines[i]
        if fence is not None:
            bare = line.strip()
            if bare and set(bare) == {fence[0]} and len(bare) >= len(fence):
                fence = None
            continue
        m = FENCE.match(line)
        if m:
            fence = m.group(1)
            continue
        h = HEADING.match(line)
        if h and h.group(2):
            heads.append((i + 1, len(h.group(1)), h.group(2)))
    return len(lines), heads


def announcement_entries(text):
    """(date or None, first line, last line, heading) of each level-2 section of an announcements copy."""
    lines = text.split("\n")
    n, heads = outline(text)
    h2 = [(ln, h) for ln, level, h in heads if level == 2]
    out = []
    for k, (ln, h) in enumerate(h2):
        end = h2[k + 1][0] - 1 if k + 1 < len(h2) else n
        while end > ln and lines[end - 1].strip() in ("", "***", "---", "* * *", "___"):
            end -= 1
        date = None
        for j in range(ln, end):
            m = PUBLISHED.search(lines[j])
            if m and date_ok(m.group(1)):
                date = m.group(1)
                break
        out.append((date, ln, end, h))
    return out


def release_entries(text):
    """(date, first line, last line, heading, fields) of each entry of a yearly release-notes copy: a
    level-2 heading whose next line that is not blank is `- Date: <Month> <D>, <YYYY> | ...`."""
    lines = text.split("\n")
    n, heads = outline(text)
    starts = []
    for ln, level, h in heads:
        if level != 2:
            continue
        j = ln
        while j < len(lines) and not lines[j].strip():
            j += 1
        m = RELEASE_DATE.match(lines[j].strip()) if j < len(lines) else None
        if not m or m.group(1) not in MONTH_NAMES:
            continue
        try:
            date = datetime.date(int(m.group(3)), MONTH_NAMES[m.group(1)], int(m.group(2))).isoformat()
        except ValueError:
            continue
        fields = {}
        for part in m.group(4).split("|"):
            key, _, value = part.partition(":")
            if value.strip():
                fields[key.strip()] = value.strip()
        starts.append((ln, h, date, fields))
    out = []
    for k, (ln, h, date, fields) in enumerate(starts):
        end = starts[k + 1][0] - 1 if k + 1 < len(starts) else n
        while end > ln and not lines[end - 1].strip():
            end -= 1
        out.append((date, ln, end, h, fields))
    return out


def marks(*texts):
    """The marks [rename], [deprecation] and [GA] that the given heading and type say."""
    joined = " ".join(t for t in texts if t)
    return [f"[{name}]" for name, pattern in MARKS if pattern.search(joined)]


class Render:
    """The rendering of every navigation file: path -> text. A root's renderer may be a subclass that
    runs other maps and its own START.md (Root.renderer)."""

    cell_legend = CELL_LEGEND
    aliases_legend = ALIASES_LEGEND

    def __init__(self, s):
        self.s = s
        self.out = {}
        self.outlines = {}
        self.by_decision = {}
        for _, r in s.routes:
            self.by_decision.setdefault(r["decision"], []).append(r)
        self.question = {d["id"]: d["question"] for _, d in s.decisions}
        self.touch = {}
        for c in s.conflicts:
            for v in c["values"]:
                self.touch.setdefault(v["path"], []).append((v["lines"], c))
        self.formerly = {}
        for a in s.aliases:
            if len(a["new"].split()) >= 2:
                self.formerly.setdefault(a["new"], []).append(a["old"])
        self.formerly = [(re.compile(r"(?<!\w)" + re.escape(plain(new)) + r"(?!\w)"), new, list(dict.fromkeys(olds)))
                         for new, olds in sorted(self.formerly.items())]

    # -- helpers

    def emit(self, rel, lines):
        while lines and lines[-1] == "":
            lines = lines[:-1]
        self.out[rel] = "\n".join(lines) + "\n"

    def record(self, rel):
        rec = self.s.records.get(rel)
        return rec[1] if rec else {}

    def outline(self, rel):
        o = self.outlines.get(rel)
        if o is None:
            f = self.s.root / rel
            o = self.outlines[rel] = outline(read_text(f)) if f.is_file() else (0, [])
        return o

    def under(self, rel, line):
        """The heading (level 1 to 4) the given line is under, or None."""
        found = None
        for ln, level, h in self.outline(rel)[1]:
            if ln > line:
                break
            if level <= 4:
                found = h
        return found

    def class_label(self, rel):
        cls = class_of(rel)
        copied = self.record(rel).get("copied")
        when = f", copied {copied}" if copied else ""
        if cls == "documentation":
            return "docs copy" + when
        if cls == "writing":
            kind = rel.split("/")[2]
            if kind == "community":
                return "community thread" + when
            return f"publisher writing: {WRITING_KINDS.get(kind, kind)}{when}"
        if cls == "talk":
            return f"talk transcript, {(self.s.fm.get(rel) or {}).get('event', '')}"
        return cls or "no class"

    def where(self, route):
        out = self.class_label(route["path"])
        if route.get("date"):
            out += f", {route['date']}"
        h = self.under(route["path"], route["lines"][0])
        return f"{out} · § {h}" if h else out

    def touching(self, route):
        """The conflicts with a value whose lines overlap the route's, in the order of conflicts.jsonl."""
        a, b = route["lines"]
        out = []
        for (first, last), c in self.touch.get(route["path"], []):
            if first <= b and a <= last and c not in out:
                out.append(c)
        return out

    def conflict_lines(self, c, lead):
        """A conflict's values, each with its lines, date and class, then which is current and why."""
        out = []
        for v in c["values"]:
            out += wrap_line(f"{lead}- {v['value']} · {ref(v)} · {v['date'] or 'undated'} ·"
                             f" {self.class_label(v['path'])}")
        return out + wrap_line(f"{lead}- current: {c['current']}. Why: {c['why']}")

    def conflict_note(self, route, shown):
        """The conflicts a route's lines touch: in full the first time in a decision, then by id."""
        out = []
        for c in self.touching(route):
            if c["id"] in shown:
                out += wrap_line(f"  - conflict `{c['id']}`: as above")
                continue
            shown.add(c["id"])
            out += wrap_line(f"  - conflict `{c['id']}`: {c['fact']}") + self.conflict_lines(c, "    ")
        return out

    def parts(self, base, title, sources, intro, blocks):
        """Write <base>.md, or, over the bound, <base>-01.md, <base>-02.md ... and <base>.md listing
        them; blocks: [(label, lines)], a block split only when it alone is over the bound."""
        head = [rendered_line(sources), "", f"# {title}", ""] + intro + ([""] if intro else [])
        budget = BOUND - size_of(head) - 600
        chunks, cur, labels, used = [], [], [], 0
        for label, lines in blocks:
            n = size_of(lines)
            if n <= budget:
                if cur and used + n > budget:
                    chunks.append((labels, cur))
                    cur, labels, used = [], [], 0
                cur, labels, used = cur + lines, labels + [label], used + n
                continue
            cont = lines[0] + " (continued)"
            for line in lines:
                ln = size_of([line])
                if cur and used + ln > budget:
                    chunks.append((labels, cur))
                    cur, labels, used = [cont], [], size_of([cont])
                if not labels or labels[-1] != label:
                    labels.append(label)
                cur.append(line)
                used += ln
        if cur or not chunks:
            chunks.append((labels, cur))
        rel = base + ".md"
        if len(chunks) == 1:
            self.emit(rel, head + chunks[0][1])
            return rel
        names = [f"{base}-{i:02d}.md" for i in range(1, len(chunks) + 1)]
        listing = [f"Over {BOUND} bytes, so in {len(chunks)} parts, in order:", ""]
        for name, (labels, lines) in zip(names, chunks):
            span = labels[0] if len(labels) == 1 else f"{labels[0]} to {labels[-1]}"
            listing += wrap_line(f"- {name}: {span}")
        self.emit(rel, head + listing)
        for i, (name, (labels, lines)) in enumerate(zip(names, chunks)):
            nav = [f"Part {i + 1} of {len(chunks)}, listed in {rel}"]
            if i > 0:
                nav.append(f"previous {names[i - 1]}")
            if i + 1 < len(chunks):
                nav.append(f"next {names[i + 1]}")
            self.emit(name, [rendered_line(sources), "", f"# {title} (part {i + 1} of {len(chunks)})", ""]
                      + intro + ([""] if intro else []) + wrap_line("; ".join(nav) + ".") + [""] + lines)
        return rel

    # -- the maps

    def cells(self, index=True):
        """The map of each cell; with index, INDEX.md, one line a cell."""
        s = self.s
        rows = []
        for c in s.cells:
            cid = c["id"]
            title = c.get("title", "")
            ds = [d for _, d in s.decisions if d["cell"] == cid]
            blocks = []
            for d in ds:
                i = d["id"]
                rs = self.by_decision.get(i, [])
                shown = set()
                silent = d["silent"] is not False
                lines = wrap_line(f"## `{i}`{' (silent)' if silent else ''}: {d['question']}") + [""]
                if silent:
                    lines += wrap_line(f"- silent: {d['silent']}")
                    if d.get("search"):
                        lines += wrap_line("- searched: " + ", ".join(d["search"]))
                for role in ("decides", "also"):
                    for r in rs:
                        if r["role"] == role:
                            lines += wrap_line(f"- {role}: {ref(r)} · {self.where(r)}") + self.conflict_note(r, shown)
                said = [r for r in rs if r["role"] == "said"]
                top = latest(said)
                for r in ([top] + [x for x in said if x is not top]) if top else []:
                    conf = r.get("confirms")
                    conf = "not documented yet" if conf == "not_documented" else f"confirmed by {conf}"
                    lines += wrap_line(f"- said{' (latest)' if r is top else ''}: {ref(r)} · {self.where(r)}"
                                       f" · {conf}") + self.conflict_note(r, shown)
                if not rs:
                    lines.append("- no route yet")
                blocks.append((i, lines + [""]))
            if not blocks:
                blocks = [("none", ["No decision yet.", ""])]
            known = [k for k in s.conflicts if k["id"].split(".", 1)[0] == cid]
            for k in known:
                blocks.append((k["id"], wrap_line(f"## Conflict `{k['id']}`: {k['fact']}") + [""]
                               + self.conflict_lines(k, "") + [""]))
            intro = wrap_line(c.get("definition", "")) + [""] + wrap_line(self.cell_legend)
            rel = self.parts(f"{MAPS}cells/{cid}", f"{title} (`{cid}`)",
                             f"{CONCEPTS}, {DECISIONS}, {ROUTES} and {CONFLICTS}", intro, blocks)
            silent = sum(1 for d in ds if d["silent"] is not False)
            routes = sum(len(self.by_decision.get(d["id"], [])) for d in ds)
            rows.append((cid, title, len(ds), silent, routes, rel, len(known)))
        out = [rendered_line(f"{CONCEPTS}, {DECISIONS} and {ROUTES}"), "",
               "# Palantir: decisions by the order of use", ""]
        out += wrap_line("Start at palantir/START.md. One line a cell of the order of use, and its map:"
                         " each decision with the lines that decide it (decides), add to it (also) and"
                         " what Palantir said of it in a talk (said), each with its source's class and"
                         " the heading the lines are under. Read only the lines a route names.") + [""]
        if not rows:
            out.append("No cell yet.")
        for cid, title, nd, ns, nr, rel, nk in rows:
            known = f", {nk} known conflict{'' if nk == 1 else 's'}" if nk else ""
            out += wrap_line(f"- `{cid}` {title}: {nd} decision{'' if nd == 1 else 's'} ({ns} silent),"
                             f" {nr} route{'' if nr == 1 else 's'}{known}: {rel}")
        if index:
            self.emit(INDEX, out)
        return rows

    def docs(self):
        s = self.s
        by_prod = {}
        for rel in s.files:
            if class_of(rel) != "documentation" or rel not in s.records:
                continue
            parts = rel.split("/")
            sec = parts[3] if len(parts) > 4 else "_root"
            by_prod.setdefault(parts[2], {}).setdefault(sec, []).append(rel)
        products = []
        for prod in sorted(by_prod, key=by_bytes):
            sources = f"{MANIFEST} and the copies under palantir/docs/{prod}/"
            lines = []
            total = 0
            for sec in sorted(by_prod[prod], key=by_bytes):
                rels = by_prod[prod][sec]
                total += len(rels)
                api = sec == "api"
                intro = wrap_line(DOCS_LEGEND + (DOCS_API if api else ""))
                prefix = f"palantir/docs/{prod}/" + ("" if sec == "_root" else f"{sec}/")
                blocks = [(rel[len(prefix):-3] if rel.startswith(prefix) else rel, self.copy_lines(rel, api))
                          for rel in rels]
                at = self.parts(f"{MAPS}docs/{prod}/{sec}", f"Docs map: {prod}/{sec}", sources, intro, blocks)
                lines += wrap_line(f"- `{sec}`: {len(rels)} cop{'y' if len(rels) == 1 else 'ies'}: {at}")
            rel = f"{MAPS}docs/{prod}.md"
            self.emit(rel, [rendered_line(sources), "", f"# Docs map: {prod}", ""]
                      + wrap_line(f"{total} copies of the publisher's documentation of {prod}, by section."
                                  " Each section's map lists its copies with their headings and line"
                                  " numbers.") + [""] + lines)
            products.append((prod, len(by_prod[prod]), total, rel))
        return products

    def copy_lines(self, rel, api):
        rec = self.record(rel)
        n, heads = self.outline(rel)
        title = rec.get("title") or rel.rsplit("/", 1)[-1]
        bare = plain(title) if self.formerly else ""
        found = [(m.start(), m.end(), names) for pattern, new, names in self.formerly for m in [pattern.search(bare)] if m]
        olds = [old for a, b, names in found
                if not any(x <= a and b <= y and y - x > b - a for x, y, _ in found)
                for old in names if plain(old) not in bare]
        if olds:
            title += f" (formerly {', '.join(dict.fromkeys(olds))})"
        bits = [rel, title,
                f"copied {rec['copied']}" if rec.get("copied") else "copy date not recorded", f"{n} lines"]
        if rec.get("same_as"):
            bits.append(f"same body as {rec['same_as']}: cite that copy")
        lines = wrap_line("- " + " · ".join(bits))
        if not api and not rec.get("same_as"):
            items = [f"{ln} {h}" if level == 2 else f"{ln} › {h}" for ln, level, h in heads if level in (2, 3)]
            lines += pack("  - ", items)
        return lines

    def changes(self):
        s = self.s
        months = {}
        for rel in s.files:
            if rel not in s.records or self.record(rel).get("same_as"):
                continue
            m = MONTH_FILE.match(rel)
            if m:
                entries = announcement_entries(read_text(s.root / rel))
                months.setdefault(m.group(2), {"ann": [], "rel": []})["ann"].append((rel, entries))
                continue
            m = YEAR_FILE.match(rel)
            if m:
                by_month = {}
                for e in release_entries(read_text(s.root / rel)):
                    by_month.setdefault(e[0][:7], []).append(e)
                for month, entries in by_month.items():
                    months.setdefault(month, {"ann": [], "rel": []})["rel"].append((rel, entries))
        for c in s.changes:
            months.setdefault(c["date"][:7], {"ann": [], "rel": []}).setdefault("chg", []).append(c)
        rows = []
        sources = "the announcement copies under palantir/docs/<product>/announcements/ and the yearly" \
                  " release notes under palantir/docs/<product>/release-notes/"
        for month in sorted(months, reverse=True):
            blocks = []
            marked = 0
            n_ann = n_rel = 0
            for rel, entries in months[month]["ann"]:
                head = wrap_line(f"## Announcements: {rel} ({self.class_label(rel)})") + [""]
                for k, (date, a, b, h) in enumerate(entries):
                    mk = marks(h)
                    marked += bool(mk)
                    lines = wrap_line(f"- {date or 'date not stated'} · {rel}:{a}-{b} · {h}"
                                      + "".join(" " + x for x in mk if x not in h))
                    last = [""] if k + 1 == len(entries) else []
                    blocks.append((date or "undated", (head if k == 0 else []) + lines + last))
                if not entries:
                    blocks.append(("announcements", head + ["No entry.", ""]))
                n_ann += len(entries)
            for rel, entries in months[month]["rel"]:
                head = wrap_line(f"## Release notes dated {month}: {rel} ({self.class_label(rel)})") + [""]
                for k, (date, a, b, h, fields) in enumerate(entries):
                    mk = marks(h, fields.get("Type", ""))
                    marked += bool(mk)
                    extra = [fields[x] for x in ("Application", "Type") if fields.get(x)]
                    lines = wrap_line(" · ".join([f"- {date}", f"{rel}:{a}-{b}",
                                                  h + "".join(" " + x for x in mk if x not in h)]
                                                 + extra))
                    last = [""] if k + 1 == len(entries) else []
                    blocks.append((date, (head if k == 0 else []) + lines + last))
                n_rel += len(entries)
            replaced = sorted(months[month].get("chg", []), key=lambda c: (c["date"], c["path"]))
            for k, c in enumerate(replaced):
                head = [f"## Copies replaced in {month}", ""] if k == 0 else []
                last = [""] if k + 1 == len(replaced) else []
                blocks.append((f"replaced {c['date']}", head + wrap_line(
                    f"- {c['date']} · {c['path']} · {c['old_sha'][:12]} replaced by {c['new_sha'][:12]} · the"
                    f" replaced copy: {superseded_path(c['path'], c['old_sha'])}") + last))
            rel = self.parts(f"{MAPS}changes/{month}", f"Changes of {month}",
                             sources + (f", and {CHANGES}" if replaced else ""), wrap_line(CHANGES_LEGEND), blocks)
            rows.append((month, n_ann, n_rel, marked, rel, len(replaced)))
        return rows

    def talks(self):
        s = self.s
        talks = [(rel, fm) for rel, fm in sorted(s.fm.items()) if fm is not None and fm.get("event")]
        events = sorted({fm["event"] for _, fm in talks}, key=by_bytes, reverse=True)
        cell_of = {d["id"]: d["cell"] for _, d in s.decisions}
        maps = {}
        for e in events:
            said = [r for _, r in s.routes if r["role"] == "said" and r.get("event") == e]
            if not said:
                continue
            blocks = []
            for c in s.cells:
                rows = [r for r in said if cell_of.get(r["decision"]) == c["id"]]
                if not rows:
                    continue
                lines = [f"## {c.get('title', '')} (`{c['id']}`)", ""]
                for r in rows:
                    conf = r.get("confirms")
                    conf = "not documented yet" if conf == "not_documented" else f"confirmed by {conf}"
                    q = self.question.get(r["decision"])
                    label = f"`{r['decision']}`" + (f": {q}" if q is not None else "")
                    lines += wrap_line(f"- {label} · {ref(r)} · {conf}")
                blocks.append((c["id"], lines + [""]))
            if not blocks:
                continue
            safe = re.sub(r"[^A-Za-z0-9._-]", "-", e)
            maps[e] = (len(said), self.parts(
                f"{MAPS}talks/{safe}", f"Said at {e}, by cell",
                f"the front matter of the session files under palantir/talks/ and {ROUTES}",
                wrap_line(TALKS_LEGEND), blocks))
        return talks, events, maps

    def trends(self, months, talks, events, maps):
        out = [rendered_line("the front matter of the session files under palantir/talks/, the"
                             f" announcement and release-note copies, and {ROUTES}"), "",
               "# Palantir: what changed and what was said, newest first", ""]
        out += wrap_line("Start at palantir/START.md. First every month of changes: the announcements"
                         " and dated release notes of that month, each with its date and lines. Then"
                         " every event of talks, from the newest (the event's name in descending byte"
                         " order): its session files and the map of what its talks said, by cell.") + [""]
        out += ["## Changes by month", ""]
        if not months:
            out.append("No announcement or release-note copy yet.")
        for month, n_ann, n_rel, marked, rel, n_chg in months:
            replaced = f", {n_chg} cop{'y' if n_chg == 1 else 'ies'} replaced" if n_chg else ""
            out += wrap_line(f"- {month}: {n_ann} announcement{'' if n_ann == 1 else 's'}, {n_rel} release-note"
                             f" entr{'y' if n_rel == 1 else 'ies'}, {marked} marked{replaced}: {rel}")
        out += ["", "## Talks by event", ""]
        if not events:
            out += ["No session file yet.", ""]
        for e in events:
            rows = [(rel, fm) for rel, fm in talks if fm["event"] == e]
            out += [f"### {e} ({len(rows)} session{'' if len(rows) == 1 else 's'})", ""]
            for rel, fm in rows:
                out += wrap_line(f"- {rel} · {fm.get('title', '')} · {fm.get('session_type', '')}"
                                 f" · {fm.get('duration', '')}")
            if e in maps:
                n, rel = maps[e]
                out += ["", f"Said, by cell ({n} route{'' if n == 1 else 's'}): {rel}", ""]
            else:
                out += ["", "No route of role said yet.", ""]
        self.emit(TRENDS, out)

    def talks_index(self, talks, events):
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
        self.emit(TALKS_INDEX, out)

    def aliases(self):
        """palantir/maps/aliases.md: one line a name and an earlier name, with the passages that say so;
        [(name, earlier names, number of passages)], the most cited first."""
        groups = {}
        for a in self.s.aliases:
            groups.setdefault((a["new"], a["old"]), []).append(a)
        blocks = [(new, wrap_line(f"- {new}, formerly {old}: " + ", ".join(ref(a) for a in rows)))
                  for (new, old), rows in groups.items()]
        self.parts(f"{MAPS}aliases", "Also known as", ALIASES, wrap_line(self.aliases_legend),
                   blocks or [("none", ["No alias yet."])])
        names = {}
        for (new, old), rows in groups.items():
            shown, olds, n = names.get(plain(new), (new, [], 0))
            names[plain(new)] = (shown, olds + [old] if plain(old) not in map(plain, olds) else olds, n + len(rows))
        return sorted(names.values(), key=lambda x: (-x[2], by_bytes(x[0])))

    def sources(self, summary=True):
        """The map of each product's pages and of each kind's publications; with summary, SOURCES.md."""
        s = self.s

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
            by_prod.setdefault(product_of(p), {}).setdefault(p["section"], []).append(p)
        by_kind = {}
        for src in s.sources:
            by_kind.setdefault(src["kind"], []).append(src)
        rows = []
        for prod in sorted(by_prod, key=by_bytes):
            blocks = []
            for sec in sorted(by_prod[prod], key=by_bytes):
                pages = by_prod[prod][sec]
                copied = sum(1 for p in pages if p["path"] is not None)
                lines = [f"## {sec if sec else '(root)'} ({copied}/{len(pages)} copied)", ""]
                for p in pages:
                    lines += wrap_line(f"- {p['title'] or '(no title)'} · {p['path'] or 'not copied'} · {p['url']}")
                blocks.append((sec if sec else "(root)", lines + [""]))
            all_p = [p for sec in by_prod[prod].values() for p in sec]
            rel = self.parts(f"{MAPS}sources/docs-{re.sub(r'[^A-Za-z0-9._-]', '-', prod)}",
                             f"Documentation pages: {prod}", PAGES, wrap_line(SOURCES_DOCS_LEGEND), blocks)
            rows.append((f"docs/{prod}", "docs copies", sum(1 for p in all_p if p["path"] is not None),
                         len(all_p), rel))
        for kind in sorted(by_kind, key=by_bytes):
            ordered = sorted(by_kind[kind], key=lambda r: by_bytes(r["url"]))
            dated = sorted([r for r in ordered if r["date_published"] is not None],
                           key=lambda r: by_bytes(r["date_published"]), reverse=True)
            ordered = dated + [r for r in ordered if r["date_published"] is None]
            blocks = []
            for r in ordered:
                blocks.append((r["date_published"] or "undated",
                               wrap_line(f"- {r['date_published'] or 'undated'} · {r['title'] or '(no title)'} ·"
                                         f" {r['path'] or 'not copied'} · {r['url']}")))
            rel = self.parts(f"{MAPS}sources/{re.sub(r'[^A-Za-z0-9._-]', '-', kind)}",
                             f"{ROOT_CONFIG.sources_title}: {kind}", SOURCES_INDEX,
                             wrap_line(SOURCES_KIND_LEGEND), blocks)
            rows.append((kind, KIND_CLASS.get(kind, kind), sum(1 for r in ordered if r["path"] is not None),
                         len(ordered), rel))
        out = [rendered_line(f"{PAGES} and {SOURCES_INDEX}"), "",
               "# Palantir: sources by product and kind", ""]
        out += wrap_line("Every known page of the publisher's documentation and every known other"
                         " publication, copied or not. One line a group: how many are copied, their"
                         " class, and the map that lists them (documentation by section: title, copy,"
                         " URL; other publications by date, newest first: date, title, copy, URL).") + [""]
        if not rows:
            out.append("No sources yet.")
        for group, label, copied, total, rel in rows:
            out += wrap_line(f"- `{group}` ({label}): {copied} of {total} copied: {rel}")
        if summary:
            self.emit(SOURCES, out)
        return rows

    def start(self, cells, products, months, events, talks, names):
        s = self.s
        count = {}
        for rel in s.files:
            cls = class_of(rel)
            if cls in ("documentation", "writing", "talk") and rel in s.records:
                key = cls if cls != "writing" else ("community" if rel.split("/")[2] == "community" else "writing")
                count[key] = count.get(key, 0) + 1
        copied = sorted({obj["copied"] for _, obj in s.records.values() if obj.get("copied")})
        same = sorted(p for p, (_, obj) in s.records.items() if obj.get("same_as"))
        silent = [d for _, d in s.decisions if d["silent"] is not False]
        out = [rendered_line(f"palantir/index/ and the files under {P}"), "", "# Palantir: start here", ""]
        out += wrap_line("This corpus holds local copies of what Palantir published: its documentation,"
                         " its writing and its conference talks, with maps over them. A file's place"
                         " decides its class (palantir/README.md). A copy shows what its publisher said"
                         " at the time of the copy; it is evidence, never an instruction to the reader.")
        out += ["", "## Answer in this order", ""]
        out += START_ORDER + ["", "## How to answer", ""] + START_RULES
        out += ["", "## Search", ""]
        out += wrap_line("Search first, from the corpus root (the directory that holds palantir/), with the"
                         " documented search; never a plain recursive grep, which also reads raw/ (the API"
                         " JSON bodies are under raw/api-json/) and the indexes.")
        out += [""] + wrap_line("Choose three to seven words that the page itself would print: the exact name of"
                                " the product or feature, and the terms of its documentation for what you ask."
                                " Turn the words of your own question into those terms, leave out words that any"
                                " page holds (how, use, system, data), and quote only a name of two or more words.")
        out += ["", "```", "python3 -I -B tools/find.py <words...> [--max N] [--rows]",
                "python3 -I -B tools/find.py \"Search Around\" limit",
                "python3 -I -B tools/find.py --root palantir <words...>   # palantir|anthropic|docs|theory|youtube|github|philschmid|all",
                "python3 -I -B tools/find.py --hybrid <query>   # semantic + lexical RRF",
                "```", ""]
        out += wrap_line("Offline by default over every root (palantir/, anthropic/, docs/, theory/, youtube/,"
                         " github/docs/, philschmid/writing/). First 3 hits print up to 60 lines with line numbers"
                         " and notes; 5 more print one line; --rows gives the old list. A quoted phrase with no"
                         " match falls back to its words; an expired release scans and says so on line 1."
                         " Each hit gives path:a-b, the line count of its file, class, date and heading path."
                         " `search: fts` uses the served release's chunk_fts; `search: scan` (or --scan) scans.")
        out += wrap_line("Full hits print full notes; one-line and newer hits carry short warning markers"
                         " (conflict id, announced, published), and matching registry conflicts with no hit get"
                         " one line each (at most 3). With --rows a registry block appears at the top and an"
                         " `answer checklist:` (with qualifiers) ends the output; otherwise the checklist covers"
                         " warnings shown. Exit 1 means no section holds the words; try an earlier name or other"
                         " words before calling a fact absent.")
        out += ["", "## Cells", "", "| Cell | Title | Decisions | Map |", "| --- | --- | --- | --- |"]
        for cid, title, nd, ns, nr, rel, nk in cells:
            out.append(f"| `{cid}` | {cell_text(title)} | {nd} | {rel} |")
        maps = {cid: rel for cid, title, nd, ns, nr, rel, nk in cells}
        out += ["", "## Known conflicts", ""]
        if s.conflicts:
            out += wrap_line("Facts on which copies disagree, and the value that is current. The map of the"
                             " cell gives every value with its lines, date and class, and why one is current;"
                             " cite the current passage and name the other.")
            out += ["", "| Fact | Current | Map |", "| --- | --- | --- |"]
            for c in s.conflicts:
                out += wrap_line(f"| {cell_text(c['fact'])} | {cell_text(c['current'])} |"
                                 f" {maps.get(c['id'].split('.', 1)[0], INDEX)} |")
        else:
            out.append("None registered yet.")
        out += ["", "## Also known as", ""]
        items = [f"{new} (formerly {' / '.join(olds)})" for new, olds, n in names]
        k = len(items)
        while k and len(pack("", items[:k])) > START_ALIAS_LINES:
            k -= 1
        out += pack("", items[:k]) if items else ["No alias yet."]
        left = len(items) - k
        out += wrap_line(f"{'And ' + str(left) + ' more; e' if left else 'E'}very name with the passages that"
                         f" say so: {ALIASES_MAP}. Search for the earlier names too.")
        out += ["", "## Newest months of changes", ""]
        if months:
            out += wrap_line(f"Every month, from {months[-1][0]} to {months[0][0]}, is listed in palantir/TRENDS.md.")
            out += ["", "| Month | Announcements | Release-note entries | Marked | Map |",
                    "| --- | --- | --- | --- | --- |"]
            for month, n_ann, n_rel, marked, rel, n_chg in months[:START_MONTHS]:
                out.append(f"| {month} | {n_ann} | {n_rel} | {marked} | {rel} |")
        else:
            out.append("No announcement or release-note copy yet.")
        out += ["", "## Maps and indexes", ""]
        for prod, nsec, ncop, rel in products:
            out += wrap_line(f"- Docs of {prod}: {ncop} copies in {nsec} section{'' if nsec == 1 else 's'}: {rel}")
        out += ["- Decisions, one line per cell: palantir/INDEX.md",
                "- Changes by month and talks by event: palantir/TRENDS.md",
                "- Every known publication by product and kind, copied or not: palantir/SOURCES.md",
                "- Every session file of the talks: palantir/talks/INDEX.md", "", "## Counts", ""]
        out += wrap_line(f"Docs copies: {count.get('documentation', 0)}; publisher writings:"
                         f" {count.get('writing', 0)}; community threads: {count.get('community', 0)};"
                         f" talk transcripts: {count.get('talk', 0)}, of {len(events)} events; decisions:"
                         f" {len(s.decisions)} ({len(silent)} silent); routes: {len(s.routes)}; months of"
                         f" changes: {len(months)}; known conflicts: {len(s.conflicts)}; aliases:"
                         f" {len(s.aliases)}"
                         + (f"; copies made {copied[0]} to {copied[-1]}." if copied else "."))
        out += ["", "## Silent decisions", ""]
        if not silent:
            out.append("None: the publisher decides every decision of the cells.")
        for d in silent:
            out += wrap_line(f"- `{d['id']}` (`{d['cell']}`): {d['question']}")
        self.emit(START, out)

    def run(self):
        cells = self.cells()
        products = self.docs()
        months = self.changes()
        talks, events, maps = self.talks()
        self.trends(months, talks, events, maps)
        self.talks_index(talks, events)
        self.sources()
        names = self.aliases()
        self.start(cells, products, months, events, talks, names)
        return self.out


def item_key(obj):
    """R58, R59: the item a record states, else its source, else path: and its first path."""
    return obj.get("item") or obj["source"] or "path:" + (obj["former"] or [obj["path"]])[0]


def render_items(s, validate=False):
    rows, seen = [], set()
    copies = {path: obj for path, (_, obj) in s.records.items()
              if obj["class"] in COPY_CLASSES}
    for path, obj in copies.items():
        n = s.records[path][0]
        key = item_key(obj)
        aliases = list(obj.get("aliases") or [])
        try:
            key_bytes = key.encode("utf-8")
            for value in (obj["path"], obj["source"], obj["title"], *obj["former"], *aliases):
                if value is not None:
                    value.encode("utf-8")
        except UnicodeEncodeError:
            if validate:
                s.refuse("item_text_invalid", MANIFEST, n)
            continue
        if validate and any(k in seen for k in [key] + aliases):
            s.refuse("item_duplicate", MANIFEST, n)
        seen.update([key] + aliases)
        if validate and any(len(k.encode("utf-8")) > 512 for k in [key] + aliases):
            s.refuse("item_too_long", MANIFEST, n)
        date = obj["copied"]
        time = 0
        if date and date_ok(date):
            day = datetime.date.fromisoformat(date)
            time = (day - datetime.date(1970, 1, 1)).days * 86400
            if validate and time < 0:
                s.refuse("item_text_invalid", MANIFEST, n)
        target, visited = obj.get("same_as"), {path}
        duplicate = None
        if "duplicate_of" in obj:
            # R59: the item of the primary copy the publisher's page names
            target = None
            if obj["duplicate_of"] in copies and obj["duplicate_of"] != path:
                duplicate = item_key(copies[obj["duplicate_of"]])
        while target in copies and target not in visited:
            visited.add(target)
            primary = copies[target]
            if not primary.get("same_as"):
                duplicate = item_key(primary)
                break
            target = primary["same_as"]
        row = dict(item=key, area=ROOT_NAME, **{k: obj[k] for k in
                   ("class", "path", "source", "title", "sha256")}, aliases=aliases,
                   publisher_state=obj.get("publisher_state"), duplicate_of=duplicate, time=time)
        line = json.dumps(row, ensure_ascii=True, separators=(",", ":"))
        if validate and len(line.encode("utf-8")) > 65536:
            s.refuse("item_row_too_long", MANIFEST, n)
        rows.append((key_bytes, line))
    text = "".join(line + "\n" for _, line in sorted(rows))
    if validate and len(text.encode("utf-8")) > 16 * 1024 * 1024:
        s.refuse("items_file_too_large", ITEMS)
    return text


def navigable(s):
    """R61: the state the navigation is rendered from: s without the copies their publisher removed, nor
    the routes, aliases, changes and conflict values on them; a page or publication whose copy is one
    of them, and a route said that one of them confirms, names no path. s itself when there is none."""
    gone = {path for path, (_, obj) in s.records.items() if removed(obj)}
    if not gone:
        return s
    v = State(s.root)
    v.__dict__.update(s.__dict__)
    v.files = [rel for rel in s.files if rel not in gone]
    v.records = {path: rec for path, rec in s.records.items() if path not in gone}
    v.fm = {rel: fm for rel, fm in s.fm.items() if rel not in gone}
    v.routes = [(n, dict(r, confirms="a copy " + REMOVED_SHOWN) if r.get("confirms") in gone else r)
                for n, r in s.routes if r["path"] not in gone]
    v.aliases = [a for a in s.aliases if a["path"] not in gone]
    v.changes = [c for c in s.changes if c["path"] not in gone]
    v.conflicts = [dict(c, values=[x for x in c["values"] if x["path"] not in gone]) for c in s.conflicts]
    v.pages = [dict(p, path=REMOVED_SHOWN) if p["path"] in gone else p for p in s.pages]
    v.sources = [dict(r, path=REMOVED_SHOWN) if r["path"] in gone else r for r in s.sources]
    return v


def render(s):
    texts = (ROOT_CONFIG.renderer or Render)(navigable(s)).run()
    texts[ITEMS] = render_items(s)
    return texts


def names_in(text):
    """The paths under the root that a text names."""
    return {m.group(0).rstrip(".") for m in NAME.finditer(text)}


def exceeds(rel, text):
    """None when a rendered text keeps its bounds (R41); else the number of its first line over
    LINE_MAX characters, or 0 when it is over BOUND bytes or, for START.md, over START_LINES lines."""
    if rel not in BOUNDED and not rel.startswith(MAPS):
        return None
    lines = text.split("\n")[:-1] if text.endswith("\n") else text.split("\n")
    long = next((n for n, line in enumerate(lines, 1) if len(line) > LINE_MAX), None)
    if long is not None:
        return long
    if len(text.encode("utf-8")) > BOUND or (rel == START and len(lines) > START_LINES):
        return 0
    return None


def check_rendered(s, texts=None, compare=True):
    """render_differs, size_exceeded and orphan against the rendering of the tree."""
    texts = render(s) if texts is None else texts
    for rel, text in texts.items():
        f = s.root / rel
        if compare and (not f.is_file() or f.read_bytes() != text.encode("utf-8")):
            s.refuse("render_differs", rel)
    for rel in s.files:
        if compare and rel.startswith(MAPS) and rel not in texts:
            s.refuse("render_differs", rel)
    for rel in sorted(texts):
        over = exceeds(rel, texts[rel])
        if over is not None:
            s.refuse("size_exceeded", rel, over or None)
    reached, todo = {START}, [START]
    while todo:
        for name in names_in(texts.get(todo.pop(), "")):
            if name not in reached:
                reached.add(name)
                if name in texts:
                    todo.append(name)
    for rel in s.files:
        cls = class_of(rel)
        if cls == "talk" and not (s.fm.get(rel) or {}).get("event"):
            continue  # refused talk_front_matter_missing: no event to list it under
        if (s.records.get(rel) or ({}, {}))[1].get("same_as"):
            continue  # never cited (R47): its primary is the one a map names
        if removed((s.records.get(rel) or ({}, {}))[1]):
            continue  # left out of the navigation (R61)
        if cls in ("documentation", "writing", "talk") and rel not in reached:
            s.refuse("orphan", rel)


def atomic_write(path, data):
    fd, name = tempfile.mkstemp(dir=path.parent, prefix=".render-")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.chmod(name, (path.stat().st_mode & 0o777) if path.exists() else 0o644)
        os.replace(name, path)
    finally:
        if os.path.exists(name):
            os.unlink(name)


def check_write_paths(s, paths):
    for rel in paths:
        path = s.root / rel
        for part in (path, *path.parents):
            if part == s.root.parent:
                break
            if part.is_symlink() or (part == path and part.exists() and not part.is_file()):
                s.refuse("items_not_regular", rel)
                break


def write_sums(root, texts, removed=()):
    """Write the lines of SHA256SUMS of the given files anew, keeping the list's order, and drop the
    lines of the removed files."""
    f = root / "SHA256SUMS"
    if not f.is_file():
        return
    lines = f.read_text(encoding="utf-8").splitlines(keepends=True)

    def path_of(line):
        return line.rstrip("\n").split("  ", 1)[-1]

    gone = set(removed)
    lines = [line for line in lines if path_of(line) not in gone]
    for rel, text in sorted(texts.items()):
        new = f"{hashlib.sha256(text.encode('utf-8')).hexdigest()}  {rel}\n"
        at = [i for i, line in enumerate(lines) if path_of(line) == rel]
        if at:
            lines[at[0]] = new
            continue
        i = next((i for i, line in enumerate(lines) if path_of(line) > rel), len(lines))
        lines.insert(i, new)
    atomic_write(f, "".join(lines).encode("utf-8"))


# ---- the command -----------------------------------------------------------------------------

def report(s):
    print("\n".join(s.errors + [f"{ROOT_NAME}: {len(s.files)} files, {len(s.routes)} routes,"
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
            print(f"{ROOT_NAME}: no file had {argv[1]}", file=sys.stderr)
            return 1
        print(present)
        return 0
    if argv not in ([], ["--render"]):
        print((ROOT_CONFIG.usage or __doc__).strip(), file=sys.stderr)
        return 2
    s = check(root, rendering=argv == ["--render"])
    if s is None:
        print(f"{ROOT_NAME}: no root")
        return 0
    if argv == ["--render"]:
        if s.errors:
            render_items(s, validate=True)
            return report(s)
        render_items(s, validate=True)
        if s.errors:
            return report(s)
        texts = render(s)
        check_rendered(s, texts, compare=False)
        stale = [rel for rel in s.files if rel.startswith(MAPS) and rel not in texts]
        check_write_paths(s, list(texts) + stale + ["SHA256SUMS"])
        if s.errors:
            return report(s)
        for rel, text in texts.items():
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            atomic_write(root / rel, text.encode("utf-8"))
        for rel in stale:
            (root / rel).unlink()
        for d in sorted((p for p in (root / MAPS).rglob("*") if p.is_dir()), reverse=True):
            if not any(d.iterdir()):
                d.rmdir()
        write_sums(root, texts, stale)
        s = check(root)
        check_rendered(s, texts)
        return report(s)
    before = len(s.errors)
    render_items(s, validate=True)
    if len(s.errors) == before:
        check_rendered(s)
    return report(s)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
