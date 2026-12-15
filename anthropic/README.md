# anthropic/: what this corpus holds of Anthropic's writing

A file's place decides what it counts for. Its contract is `specs/anthropic.md` (the same contract as `palantir/`, `specs/palantir.md`, generalized: `designs/anthropic.md`); `./check` holds it.

| Directory | Class | Counts for |
| --- | --- | --- |
| `writing/<kind>/` | writing | A copy of a page Anthropic published as writing, one file a URL: `news/`, `engineering/` and `research/` (www.anthropic.com), `blog/` (claude.dev), `resources/articles/`, `resources/guides/` and `resources/customer-stories/` (claude.com), `academy/` (Claude Academy course pages and lessons) and `other/` (feature and institute pages). Evidence of what Anthropic wrote at the time of the copy, never product documentation. |
| `index/` | index | `manifest.jsonl` (every file: class, checksum, source, copy date, title, former paths, `same_as`), `sources.jsonl` (every known publication: URL, kind, title, published date, copy), `concepts.json` (the five cells by host use: runtime, api, agents, models, operations), `decisions.jsonl` and `routes.jsonl` (the decisions and the lines that decide them; may be empty), and, when they exist, `conflicts.jsonl`, `aliases.jsonl`, `changes.jsonl`, `cards.jsonl`. Find a passage here; never cite an index. |
| `START.md`, `maps/` | index | Rendered from `index/` and the copies by `python3 -I -B ci/check_anthropic.py --render`; never edited by hand, never cited. `maps/cells/` holds each cell's decisions and routes, `maps/writing/` each kind's copies by month of publication with their headings and line numbers, `maps/sources/` the catalog of every known publication by kind, `maps/aliases.md` every earlier name of a name. |
| `raw/` | raw | Provenance: the collection's fetch logs and index (`fetch-logs/`), the old hand catalogs of `docs/anthropic/` (`catalogs/`) and the record of the migration from `docs/anthropic/` (`migration.jsonl`). Never routed to or cited. |

Where Anthropic serves one body at two or more URLs, the manifest record of each copy but one names that one in `same_as`: cite and route only the copy named. The live product documentation of Claude Code and the Claude API is not copied here: `official/claude-code/llms.txt` and `official/claude-api/llms.txt` name the one live page to read.

## Order of reading

Start at `START.md`: it says the order of an answer, the rules of the classes and dates, the search, the map of each cell and of each kind, and the newest months. Then read only the lines a map or a hit names (`sed -n '<a>,<b>p' <path>`), and cite what you use as `path:a-b` with the kind and the published date of the post.

## Search

`python3 -I -B tools/find.py --root anthropic <words...> [--max N]` searches the copies under `writing/` (offline: Python, builds no index, no network; without `--root` it searches every root, `palantir/`, `anthropic/`, `docs/` and `youtube/`, in one ranking) and leaves out `raw/`, `index/`, `maps/` and every copy with `same_as`. When the served release carries context (its recipe holds `context` and its `index.sqlite` the table `chunk_fts`), the default call reads that table instead, offline and read-only, and no corpus file for ranking: each chunk's lines, heading, batch-written context and questions, ranked by FTS5 BM25 (the heading weighs twice), a hit's `path:a-b` the chunk's lines, a row whose file changed since the build or whose path is withdrawn dropped; the line `search: fts` (else `search: scan`) after the release line names the path taken, and `--scan` forces the file scan. The file scan ranks sections by BM25: a section that holds any of the words is a hit (common words such as "the" or "how" are dropped), rarer and repeated words rank higher, words in the title or the heading path higher still; a quoted argument is a phrase. Each hit gives `path:a-b` (its section), the file's line count, `writing: <kind>`, the published and copy dates and the heading path. Exit 1 means no section of the roots searched holds any of the words.

## A former path

A file that came here from `docs/anthropic/` keeps that path in its manifest record's `former`:

```
python3 -I -B ci/check_anthropic.py --former docs/anthropic/18-anthropic-com-components-of-agent-memory.md
```

prints the present path and exits 0, or exits 1 when no file had that path. A file moved as it was (the Academy pages, the old catalogs) keeps its bytes, so a line range cited on its former path holds; a copy that a new copy of the same URL replaced (`raw/migration.jsonl`, `replaced`) has other bytes and other line numbers: find the passage again in the present copy. A copy is never edited once made.
