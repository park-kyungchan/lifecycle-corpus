"""Search the Palantir copies and talk transcripts with Python re: ranked path:a-b with heading context.

  python3 -I -B tools/find.py <words...> [--max N]

Each argument is a word; an argument that holds white space (quoted in the shell) is a phrase, its
words in order with only white space between them. A word or phrase matches case-insensitively where
it begins a word ("limit" finds "limits"). Every word must occur within WINDOW lines of a matching
line, or in the heading path above it. Words are expanded through palantir/index/aliases.jsonl when
that file exists: a word or phrase equal to an alias's old or new name also finds the other name.

Searched: palantir/docs/** (an API endpoint page under docs/<product>/api/ only above its last line
"Content as served (<kind>), as JSON: <raw path>", R57, or above an inline "## Content as served"
JSON body), palantir/writing/** and the "## Transcript" section of each palantir/talks/<event>/*.md. Left out: raw/, index/, maps/, every README.md and INDEX.md of talks/,
and each copy whose manifest record holds same_as (cite the copy it names).

One block a hit, ranked: words found in the title first, then in the heading path, then the density
of the words in the section, then documentation before writing before talks, then path and line.
At most PER_FILE hits a file and --max hits (default 20) are shown, and at most 20,480 bytes:

  <path>:<a>-<b> · <class> · <copy date or talk date> · <heading path>
    <line>: <the matching line>

<a>-<b> is the enclosing section (the nearest heading above to the line before the next heading),
at most 40 lines around the match. Exit 0 with hits; 1 without ("no hits for <words>; searched <n>
files"); 2 on a usage error. Builds no index; Python 3, standard library only.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
P = "palantir/"
MANIFEST = "palantir/index/manifest.jsonl"
SOURCES_INDEX = "palantir/index/sources.jsonl"
ALIASES = "palantir/index/aliases.jsonl"
SEARCHED = ("docs", "writing", "talks")
LIMIT = 20480
DEFAULT_MAX = 20
PER_FILE = 3
WINDOW = 3
SPAN = 40
LINE_SHOWN = 300
API_BODY = re.compile(r"\n(?:## Content as served|Content as served \([^)\n]*\), as JSON: )")
HEADING = re.compile(r"(#{1,6})[ \t]+(.*?)[ \t]*#*[ \t]*\Z")
FENCE = re.compile(r" {0,3}(\x60{3,}|~{3,})")
CLASS_RANK = {"documentation": 0, "writing": 1, "community": 1, "talk transcript": 2}
USAGE = "usage: python3 -I -B tools/find.py <words...> [--max N]\n"


class UsageError(Exception):
    pass


def parse(argv):
    """(terms, max): each term a list of its lower-case words."""
    terms, cap, args = [], DEFAULT_MAX, list(argv)
    while args:
        a = args.pop(0)
        if a == "--max" or a.startswith("--max="):
            v = a[6:] if a.startswith("--max=") else (args.pop(0) if args else "")
            if not v.isdigit() or int(v) < 1:
                raise UsageError(f"--max wants a positive whole number, not {v!r}")
            cap = int(v)
        elif a.startswith("--"):
            raise UsageError(f"unknown option {a}")
        else:
            words = a.replace('"', " ").split()
            if words:
                terms.append([w.lower() for w in words])
    if not terms:
        raise UsageError("no words to search for")
    return terms, cap


def shown(terms):
    return " ".join(f'"{" ".join(t)}"' if len(t) > 1 else t[0] for t in terms)


def read_jsonl(path):
    out = []
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return out
    for line in text.splitlines():
        try:
            obj = json.loads(line)
        except ValueError:
            continue
        if isinstance(obj, dict):
            out.append(obj)
    return out


def aliases(root):
    """Lower-case name -> the set of lower-case names it stands for (itself included)."""
    groups = {}
    for rec in read_jsonl(root / ALIASES):
        names = [rec.get("old"), rec.get("new")]
        if not all(isinstance(n, str) and n.split() for n in names):
            continue
        names = [" ".join(n.lower().split()) for n in names]
        merged = set(names)
        for n in names:
            merged |= groups.get(n, set())
        for n in merged:
            groups[n] = merged
    return groups


def expand(terms, groups):
    """Each term as its sorted alternatives (each a list of words); the whole query as one term
    when the words together name an alias."""
    whole = " ".join(w for t in terms for w in t)
    if len(terms) > 1 and whole in groups:
        terms = [whole.split()]
    out = []
    for t in terms:
        names = groups.get(" ".join(t), {" ".join(t)})
        out.append(sorted(n.split() for n in names))
    return out


def pattern(alts):
    """One regex for a term: any alternative, beginning a word, white space between its words."""
    parts = [r"\s+".join(re.escape(w) for w in words) for words in alts]
    return re.compile(r"(?<![0-9A-Za-z])(?:" + "|".join(parts) + ")", re.IGNORECASE)


def records(root):
    """path -> manifest record; video URL -> date_published of sources.jsonl."""
    rec = {r["path"]: r for r in read_jsonl(root / MANIFEST) if isinstance(r.get("path"), str)}
    dates = {r["url"]: r["date_published"] for r in read_jsonl(root / SOURCES_INDEX)
             if isinstance(r.get("url"), str) and isinstance(r.get("date_published"), str)}
    return rec, dates


def candidates(root, manifest):
    """The searched files, as paths from the corpus root, in byte order."""
    out = []
    for top in SEARCHED:
        base = root / P / top
        if not base.is_dir():
            continue
        for p in base.rglob("*.md"):
            rel = p.relative_to(root).as_posix()
            parts = rel[len(P):].split("/")
            if top == "talks" and (len(parts) == 2 or parts[-1] in ("README.md", "INDEX.md")):
                continue
            if manifest.get(rel, {}).get("same_as"):
                continue
            if p.is_file():
                out.append(rel)
    return sorted(out, key=lambda s: s.encode("utf-8"))


def front_matter(lines):
    """(top-level key -> value, index of the first line after the front matter)."""
    if not lines or lines[0].rstrip() != "---":
        return {}, 0
    fm = {}
    for i in range(1, len(lines)):
        if lines[i].rstrip() == "---":
            return fm, i + 1
        m = re.match(r"([A-Za-z_][A-Za-z0-9_-]*):(.*)\Z", lines[i])
        if m:
            v = m.group(2).strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                v = v[1:-1]
            fm[m.group(1)] = v
    return {}, 0


def outline(lines, start):
    """(paths, sects, heads): for each line index the heading path above it (a tuple of (level,
    text)) and the index of the line that begins its section; the (index, level) of each heading."""
    path, fence, sect = (), None, start
    paths, sects, heads = [], [], []
    for i in range(len(lines)):
        line = lines[i]
        if i >= start:
            f = FENCE.match(line)
            if fence is None and f:
                fence = f.group(1)[0]
            elif fence is not None and f and f.group(1)[0] == fence:
                fence = None
            elif fence is None:
                m = HEADING.match(line)
                if m:
                    level = len(m.group(1))
                    path = tuple(h for h in path if h[0] < level) + ((level, m.group(2)),)
                    sect = i
                    heads.append((i, level))
        paths.append(path)
        sects.append(sect)
    return paths, sects, heads


def region(rel, lines, start, paths, heads):
    """[first, end) of the searched lines of a file: a talk's "## Transcript" section, else the
    lines after the front matter."""
    if not rel.startswith("palantir/talks/"):
        return start, len(lines)
    for k, (i, level) in enumerate(heads):
        if level == 2 and paths[i][-1] == (2, "Transcript"):
            end = next((j for j, lv in heads[k + 1:] if lv <= 2), len(lines))
            return i + 1, end
    return 0, 0


def section(i, lines, sects, heads, first, end):
    """[a, b] (0-based, inclusive) of the section that holds line i, at most SPAN lines."""
    a = max(sects[i], first)
    nxt = next((h for h, _ in heads if h > i), end)
    b = min(nxt, end) - 1
    while b > i and not lines[b].strip():
        b -= 1
    if b - a + 1 > SPAN:
        a = max(a, i - SPAN // 2)
        b = min(b, a + SPAN - 1)
        a = max(a, b - SPAN + 1)
    while a < i and not lines[a].strip():
        a += 1
    return a, b


def class_name(rel):
    if rel.startswith("palantir/docs/"):
        return "documentation"
    if rel.startswith("palantir/writing/community/"):
        return "community"
    if rel.startswith("palantir/writing/"):
        return "writing"
    return "talk transcript"


def date_of(rel, rec, fm, dates):
    if rel.startswith("palantir/talks/"):
        d = fm.get("date") or dates.get(rec.get("source") or fm.get("url") or "")
        event = fm.get("event") or rel.split("/")[2]
        return f"{event}, {d}" if d else f"{event}, date not recorded"
    d = rec.get("copied") or fm.get("date_copied")
    return f"copied {d}" if d else "copy date not recorded"


def clip(line, m):
    line = line.strip()
    if len(line) <= LINE_SHOWN:
        return line
    s = line.find(m) if m else -1
    a = max(0, min(s - LINE_SHOWN // 3, len(line) - LINE_SHOWN)) if s >= 0 else 0
    return ("…" if a else "") + line[a:a + LINE_SHOWN] + ("…" if a + LINE_SHOWN < len(line) else "")


def search_file(root, rel, rec, dates, regs, needles):
    data = (root / rel).read_bytes()
    text = data.decode("utf-8", errors="replace")
    low = text.lower()
    if not all(any(n in low for n in ns) for ns in needles):
        return []
    if "/api/" in rel:
        cut = API_BODY.search(text)
        if cut:
            text = text[:cut.start()]
    lines = text.split("\n")
    fm, start = front_matter(lines)
    paths, sects, heads = outline(lines, start)
    first, end = region(rel, lines, start, paths, heads)
    where = [[i for i in range(first, end) if r.search(lines[i])] for r in regs]
    title = rec.get("title") or fm.get("title") or ""
    in_title = sum(1 for r in regs if r.search(title))
    hits = {}
    for i in sorted(set(j for w in where for j in w)):
        head = " › ".join(h for _, h in paths[i])
        in_head = [bool(r.search(head)) for r in regs]
        near = [any(abs(j - i) <= WINDOW for j in w) for w in where]
        if not all(n or h for n, h in zip(near, in_head)):
            continue
        a, b = section(i, lines, sects, heads, first, end)
        on_line = sum(1 for r in regs if r.search(lines[i]))
        key = (rel, a)
        if key in hits and hits[key]["on_line"] >= on_line:
            continue
        occ = sum(len(r.findall(lines[j])) for r in regs for j in range(a, b + 1))
        hits[key] = {"rel": rel, "a": a, "b": b, "i": i, "on_line": on_line, "title": in_title,
                     "head": sum(in_head), "density": round(occ / max(b - a + 1, 5), 1),
                     "cls": class_name(rel), "date": date_of(rel, rec, fm, dates),
                     "path": head or title or "(no heading)",
                     "line": clip(lines[i], next((m.group(0) for r in regs
                                                  for m in [r.search(lines[i])] if m), ""))}
    return list(hits.values())


def rank(h):
    return (-h["title"], -h["head"], -h["density"], CLASS_RANK[h["cls"]], h["rel"].encode("utf-8"), h["i"])


def block(h):
    return (f"{h['rel']}:{h['a'] + 1}-{h['b'] + 1} · {h['cls']} · {h['date']} · {h['path']}\n"
            f"  {h['i'] + 1}: {h['line']}\n")


def find(root, terms, cap):
    """(exit code, output text)."""
    manifest, dates = records(root)
    alts = expand(terms, aliases(root))
    regs = [pattern(a) for a in alts]
    needles = [sorted({max(words, key=len) for words in a}) for a in alts]
    files = candidates(root, manifest)
    hits = []
    for rel in files:
        hits.extend(search_file(root, rel, manifest.get(rel, {}), dates, regs, needles))
    words = shown(terms)
    if not hits:
        return 1, f"no hits for {words}; searched {len(files)} files\n"
    hits.sort(key=rank)
    per, picked = {}, []
    for h in hits:
        if per.get(h["rel"], 0) < PER_FILE:
            per[h["rel"]] = per.get(h["rel"], 0) + 1
            picked.append(h)
    nfiles = len({h["rel"] for h in hits})
    head = (f"find: {len(hits)} hits for {words} in {nfiles} of {len(files)} files searched;"
            f" ranked, at most {PER_FILE} a file; read only the range a hit names, cite path:a-b\n")
    out, size, n = [head], len(head.encode("utf-8")), 0
    for h in picked[:cap]:
        b = block(h)
        tail = f"... {len(hits) - n - 1} more hits not shown: add a word, or quote a phrase\n"
        if size + len(b.encode("utf-8")) + len(tail.encode("utf-8")) > LIMIT:
            break
        out.append(b)
        size += len(b.encode("utf-8"))
        n += 1
    if n < len(hits):
        out.append(f"... {len(hits) - n} more hits not shown: add a word, or quote a phrase\n")
    return 0, "".join(out)


def main(argv, root=ROOT):
    try:
        terms, cap = parse(argv)
    except UsageError as e:
        sys.stderr.write(f"find: {e}\n{USAGE}")
        return 2
    code, text = find(root, terms, cap)
    sys.stdout.buffer.write(text.encode("utf-8"))
    sys.stdout.flush()
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
