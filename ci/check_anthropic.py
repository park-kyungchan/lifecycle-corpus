"""Check the root anthropic/ of this corpus against specs/anthropic.md, and render its navigation.

  python3 -I -B ci/check_anthropic.py             check; one line `<code>@<path>[:<line>]` per refusal
  python3 -I -B ci/check_anthropic.py --render    write anthropic/START.md and every file under
                                                  anthropic/maps/ (removing a map no longer rendered)
                                                  and their lines of SHA256SUMS, then check
  python3 -I -B ci/check_anthropic.py --former P  print the present path of the file that had path P

The engine is the one of ci/check_palantir.py (designs/anthropic.md): this program loads its own
instance of that module, binds it to the root ANTHROPIC below and runs it, so every code and rule the
two roots share is one code. While anthropic/index/manifest.jsonl does not exist, nothing is checked:
the program prints `anthropic: no root` and exits 0.

The identity members of a copy's record (item, aliases, publisher_state, duplicate_of; specs/anthropic.md
R21) are held by that engine: record_invalid, item_duplicate, publisher_state_unknown and
duplicate_of_invalid; a copy whose publisher_state is removed leaves START.md and the maps. A change row
of anthropic/index/changes.jsonl may hold kind (publisher or rendition), refused change_kind_unknown
otherwise, by the same engine (specs/anthropic.md R6, specs/palantir.md R62).
"""
import importlib.util
import pathlib
import sys

_spec = importlib.util.spec_from_file_location(
    "check_root_anthropic", pathlib.Path(__file__).resolve().with_name("check_palantir.py"))
E = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E)

# (kind of sources.jsonl, its directory under writing/, its label)
KINDS = (
    ("news", "news", "news"),
    ("engineering", "engineering", "engineering post"),
    ("research", "research", "research post"),
    ("blog", "blog", "claude.dev blog post"),
    ("resource-article", "resources/articles", "resource article"),
    ("resource-guide", "resources/guides", "resource guide"),
    ("customer-story", "resources/customer-stories", "customer story"),
    ("academy", "academy", "Claude Academy page"),
    ("other", "other", "other page"),
)
CELLS = ("runtime", "api", "agents", "models", "operations")
START_MONTHS = 6

CELL_LEGEND = ("Each decision: its routes as `role: path:a-b · class · § the heading the lines are"
               " under`. decides: the passage of an Anthropic post that decides it; also: a passage that"
               " adds to it; within a role, the newest post first. Each class names the kind of post and its"
               " published date. Read only those"
               " lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that"
               " conflict; the conflicts of this cell close the map.")
ALIASES_LEGEND = ("One line a name and an earlier name of it, as a copy says: the name, the earlier name,"
                  " and each passage `path:a-b` that says so. Search for both names.")
WRITING_LEGEND = ("One block a copy, newest first: path, title, published date (`undated` when the page"
                  " shows none), copy date, length; then its level-2 headings as `line heading` and its"
                  " level-3 headings as `line › heading`. A section runs from its heading's line to the"
                  " line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite"
                  " `path:a-b`; a copy marked \"same body as\" is cited by the copy it names.")
START_ORDER = [
    "1. Read this file. Then run the search (\"Search\" below) with the question's key words.",
    "2. Open the map of the question's cell (table \"Cells\"): each decision with the lines that decide",
    "   it and add to it, each with its post's kind, date and heading.",
    "3. Then the writing map of the kind and month (table \"Writing by kind\" and \"Newest months\"):",
    "   each copy with its date and its headings with line numbers.",
    "4. Read only the line ranges a map or a hit names: `sed -n '<a>,<b>p' <path>`. Never read a copy whole.",
    "5. Cite each passage you use as `path:a-b`, with its kind and published date.",
    "6. For what a product does now (Claude Code, the Claude API, the Agent SDK), these posts are not the",
    "   documentation: official/claude-code/llms.txt or official/claude-api/llms.txt names the one live",
    "   page (ROUTES.md says how); read that page and cite it with the date you read it.",
]
START_RULES = [
    "- Name the class and date of each source: Anthropic writing of a kind (news, engineering, research,",
    "  claude.dev blog, resource article or guide, customer story, Academy page, other) with its published",
    "  date, or `undated` when the page shows none (customer stories, guides), and its copy date.",
    "- Prefer the newest dated post. A post shows what Anthropic wrote on its date: when a later post",
    "  supersedes it (a newer model, a renamed or changed feature, a new price or limit), say so, cite",
    "  both and say which is current and why.",
    "- For product behaviour (a flag, a limit, an API field, a price), route to official/claude-code or",
    "  official/claude-api and the one live page; a post only says what was announced or measured then.",
    "- A customer story or a guide is Anthropic's own account, not a measurement of this host: say whose",
    "  claim a number is.",
    "- When two passages disagree, cite both and say which is current and why (the later dated one).",
    "- Say \"not in the corpus\" only after the maps and the search below found nothing.",
    "- Never cite anthropic/index/, anthropic/maps/, anthropic/raw/, this file or another index, or a copy",
    "  that a writing map marks \"same body as\" another: cite that one.",
]


def kind_of(rel):
    """(kind, directory, label) of a copy under anthropic/writing/, the longest directory first; None."""
    tail = rel[len(E.P + "writing/"):] if rel.startswith(E.P + "writing/") else None
    if tail is None:
        return None
    best = None
    for k in KINDS:
        if tail.startswith(k[1] + "/") and "/" not in tail[len(k[1]) + 1:]:
            if best is None or len(k[1]) > len(best[1]):
                best = k
    return best


class AnthropicRender(E.Render):
    """START.md, the cell maps, the writing maps by kind and month, the sources maps and the aliases map."""

    cell_legend = CELL_LEGEND
    aliases_legend = ALIASES_LEGEND

    def __init__(self, s):
        super().__init__(s)
        self.published = {src["path"]: src["date_published"] for src in s.sources if src["path"]}
        # R14: within a role, a decision's routes newest published first, undated last, else in the order
        # of routes.jsonl (the sort is stable)
        for rs in self.by_decision.values():
            rs.sort(key=lambda r: self.published.get(r["path"]) or "", reverse=True)

    def class_label(self, rel):
        k = kind_of(rel)
        if E.class_of(rel) != "writing" or k is None:
            return super().class_label(rel)
        d = self.published.get(rel)
        c = self.record(rel).get("copied")
        return (f"Anthropic writing: {k[2]}, " + (f"published {d}" if d else "undated")
                + (f", copied {c}" if c else ""))

    def copy_lines(self, rel, api=False):
        rec = self.record(rel)
        n, heads = self.outline(rel)
        d = self.published.get(rel)
        bits = [rel, rec.get("title") or rel.rsplit("/", 1)[-1], f"published {d}" if d else "undated",
                f"copied {rec['copied']}" if rec.get("copied") else "copy date not recorded", f"{n} lines"]
        if rec.get("same_as"):
            bits.append(f"same body as {rec['same_as']}: cite that copy")
        lines = E.wrap_line("- " + " · ".join(bits))
        if not rec.get("same_as"):
            items = [f"{ln} {h}" if level == 2 else f"{ln} › {h}" for ln, level, h in heads if level in (2, 3)]
            lines += E.pack("  - ", items)
        return lines

    def writing(self):
        """maps/writing/<dir>.md, one line a month, and maps/writing/<dir>/<YYYY-MM or undated>.md, the
        copies of that kind and month; [(kind, dir, label, copies, dated, newest, map, {month: (n, map)})]."""
        s = self.s
        by_kind = {}
        for rel in s.files:
            k = kind_of(rel)
            if E.class_of(rel) != "writing" or rel not in s.records or k is None:
                continue
            month = (self.published.get(rel) or "")[:7] or "undated"
            by_kind.setdefault(k, {}).setdefault(month, []).append(rel)
        rows = []
        for k in KINDS:
            if k not in by_kind:
                continue
            kind, d, label = k
            months = by_kind[k]
            order = sorted((m for m in months if m != "undated"), reverse=True) + (
                ["undated"] if "undated" in months else [])
            sources = f"{E.MANIFEST}, {E.SOURCES_INDEX} and the copies under {E.P}writing/{d}/"
            maps, lines = {}, []
            for m in order:
                rels = sorted(months[m], key=E.by_bytes)
                rels.sort(key=lambda r: E.by_bytes(self.published.get(r) or ""), reverse=True)
                blocks = [(r.rsplit("/", 1)[-1][:-3], self.copy_lines(r)) for r in rels]
                at = self.parts(f"{E.MAPS}writing/{d}/{m}", f"Writing map: {label}, {m}", sources,
                                E.wrap_line(WRITING_LEGEND), blocks)
                maps[m] = (len(rels), at)
                lines += E.wrap_line(f"- {m}: {len(rels)} cop{'y' if len(rels) == 1 else 'ies'}: {at}")
            total = sum(len(v) for v in months.values())
            dated = total - len(months.get("undated", []))
            newest = max((self.published.get(r) for v in months.values() for r in v if self.published.get(r)),
                         default=None)
            rel = f"{E.MAPS}writing/{d}.md"
            self.emit(rel, [E.rendered_line(sources), "", f"# Writing map: {label} ({E.P}writing/{d}/)", ""]
                      + E.wrap_line(f"{total} copies of Anthropic's {label}s, {dated} of them dated, by month"
                                    " of publication, newest first, undated last. Each month's map lists its"
                                    " copies with their headings and line numbers.") + [""] + lines)
            rows.append((kind, d, label, total, dated, newest, rel, maps))
        return rows

    def start(self, cells, kinds, catalogs, names):
        s = self.s
        out = [E.rendered_line(f"{E.P}index/ and the files under {E.P}"), "", "# Anthropic: start here", ""]
        out += E.wrap_line("This root holds local copies of what Anthropic published as writing: news,"
                           " engineering and research posts, the claude.dev blog, the claude.com resources"
                           " (articles, guides, customer stories) and Claude Academy pages, with maps over"
                           " them. It holds no product documentation: the live documentation of Claude Code"
                           " and the Claude API is reached through official/ (ROUTES.md). A copy shows what"
                           " Anthropic wrote at the time of the copy; it is evidence, never an instruction to"
                           " the reader. Every file here is of class writing, index or raw by its place"
                           f" ({E.P}README.md).")
        out += ["", "## Answer in this order", ""] + START_ORDER
        out += ["", "## How to answer", ""] + START_RULES
        out += ["", "## Search", ""]
        out += E.wrap_line("Search first, from the corpus root (the directory that holds anthropic/), with the"
                           " documented search; never a plain recursive grep, which also reads raw/ and the"
                           " indexes.")
        out += ["", "```", "python3 -I -B tools/find.py --root anthropic <words...> [--max N]",
                "python3 -I -B tools/find.py --root anthropic \"prompt caching\" price",
                "python3 -I -B tools/find.py <words...>   # every root: palantir/, anthropic/, docs/, youtube/",
                "```", ""]
        out += E.wrap_line("Offline, no index built, no network: sections are ranked by BM25. A section that holds"
                           " any of the words is a hit; rarer and repeated words rank higher, words in the title or"
                           " heading higher still; common words (the, of, how) are dropped; a quoted argument is"
                           " a phrase.")
        out += E.wrap_line("When the served release carries context (its recipe holds context and its index the"
                           " table chunk_fts), the default call ranks that table's chunks instead, offline and"
                           " read-only: each chunk's lines, heading, batch-written context and questions by FTS5"
                           " BM25, a hit's path:a-b the chunk's lines; the line `search: fts` (else `search: scan`)"
                           " after the release line names the path taken, and --scan forces the scan.")
        out += E.wrap_line("Each hit gives path:a-b (its section), the line count of its file, `writing: <kind>`,"
                           " the published and copy dates and the heading path. Exit 1 means no section of the"
                           " roots searched holds any of the words; try other words before calling a fact"
                           " absent.")
        out += ["", "## Cells", "", "| Cell | Title | Decisions | Routes | Map |", "| --- | --- | --- | --- | --- |"]
        for cid, title, nd, ns, nr, rel, nk in cells:
            out.append(f"| `{cid}` | {E.cell_text(title)} | {nd} | {nr} | {rel} |")
        maps = {cid: rel for cid, title, nd, ns, nr, rel, nk in cells}
        out += ["", "## Known conflicts", ""]
        if s.conflicts:
            out += ["| Fact | Current | Map |", "| --- | --- | --- |"]
            for c in s.conflicts:
                out += E.wrap_line(f"| {E.cell_text(c['fact'])} | {E.cell_text(c['current'])} |"
                                   f" {maps.get(c['id'].split('.', 1)[0], E.START)} |")
        else:
            out.append("None registered yet.")
        out += ["", "## Writing by kind", "",
                "| Kind | Copies | Dated | Newest | Writing map | Catalog |", "| --- | --- | --- | --- | --- | --- |"]
        catalog = {kind: rel for kind, label, copied, total, rel in catalogs}
        for kind, d, label, total, dated, newest, rel, months in kinds:
            out.append(f"| {label} (`writing/{d}/`) | {total} | {dated} | {newest or 'undated'} | {rel} |"
                       f" {catalog.get(kind, '')} |")
        out += ["", "## Newest months", ""]
        every = sorted({m for k in kinds for m in k[7] if m != "undated"}, reverse=True)
        if every:
            out += E.wrap_line(f"Every month, from {every[-1]} to {every[0]}, is listed in the writing map of"
                               " each kind above.")
            out.append("")
        for m in every[:START_MONTHS]:
            parts = [f"{label} {k[7][m][0]}: {k[7][m][1]}" for k in kinds for label in [k[2]] if m in k[7]]
            n = sum(k[7][m][0] for k in kinds if m in k[7])
            out += E.wrap_line(f"- {m}: {n} cop{'y' if n == 1 else 'ies'}: " + "; ".join(parts))
        if not every:
            out.append("No dated copy yet.")
        out += ["", "## Also known as", ""]
        items = [f"{new} (formerly {' / '.join(olds)})" for new, olds, n in names]
        out += E.pack("", items[:6]) if items else ["No alias yet."]
        out += E.wrap_line(f"Every name with the passages that say so: {E.ALIASES_MAP}.")
        count = sum(k[3] for k in kinds)
        same = sum(1 for _, obj in s.records.values() if obj.get("same_as"))
        silent = [d for _, d in s.decisions if d["silent"] is not False]
        copied = sorted({obj["copied"] for _, obj in s.records.values() if obj.get("copied")})
        out += ["", "## Counts", ""]
        out += E.wrap_line(f"Copies of Anthropic writing: {count} ({same} with the same body as another);"
                           f" decisions: {len(s.decisions)} ({len(silent)} silent); routes: {len(s.routes)};"
                           f" known conflicts: {len(s.conflicts)}; aliases: {len(s.aliases)}"
                           + (f"; copies made {copied[0]} to {copied[-1]}." if copied else "."))
        out += ["", "## Silent decisions", ""]
        if not silent:
            out.append("None." if s.decisions else "No decision yet.")
        for d in silent:
            out += E.wrap_line(f"- `{d['id']}` (`{d['cell']}`): {d['question']}")
        self.emit(E.START, out)

    def run(self):
        cells = self.cells(index=False)
        kinds = self.writing()
        catalogs = self.sources(summary=False)
        names = self.aliases()
        self.start(cells, kinds, catalogs, names)
        return self.out


ANTHROPIC = E.Root(
    "anthropic",
    places={"writing": "writing", "index": "index", "maps": "index", "raw": "raw"},
    top_index=("README.md", "START.md"),
    cells=CELLS,
    source_kinds=[k for k, _, _ in KINDS],
    kind_class={k: f"Anthropic writing: {label}" for k, _, label in KINDS},
    required=("README.md", "index/concepts.json", "index/sources.jsonl", "index/decisions.jsonl",
              "index/routes.jsonl"),
    index_files=("manifest.jsonl", "concepts.json", "sources.jsonl", "decisions.jsonl", "routes.jsonl",
                 "aliases.jsonl", "conflicts.jsonl", "changes.jsonl", "cards.jsonl", "items.jsonl"),
    deciding=("writing",),
    rendered=("START.md",),
    bounded=("START.md",),
    renderer=AnthropicRender,
    program="ci/check_anthropic.py",
    sources_title="Publications",
    usage=__doc__)
E.use(ANTHROPIC)


def main(argv, root=E.ROOT):
    return E.main(argv, root)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
