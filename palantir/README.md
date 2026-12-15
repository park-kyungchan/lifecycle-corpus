# palantir/: everything this corpus holds of Palantir

A file's place decides what it counts for. Its contract is `specs/palantir.md`; `./check` holds it.

| Directory | Class | Counts for |
| --- | --- | --- |
| `docs/` | documentation | A copy of a page of the publisher's documentation, at the path of its URL (`docs/<product>/<section>/<page>.md`, including monthly announcements and yearly release notes). Evidence of what Palantir documented at the time of the copy. |
| `writing/` | writing | A copy of the publisher's blog (`writing/blog/`), site (`writing/site/`), whitepapers (`writing/whitepapers/`) or staff-authored community threads (`writing/community/`). What Palantir wrote, not what it documents. |
| `talks/<event>/` | talk | A session file of a conference talk: a transcript made from the video, and sections a model wrote (its front matter's `synthesized`: TL;DR, Outline, Key facts, Corrections log), which are never cited. What was said on stage, never documentation. `talks/README.md`, the rendered `talks/INDEX.md` and each `README.md` there are indexes. |
| `index/` | index | `manifest.jsonl` (every file: class, checksum, source, copy date, former paths), `pages.jsonl` (the publisher's known documentation pages), `sources.jsonl` (the publisher's known non-documentation publications), `concepts.json` (the cells of the order of use), `decisions.jsonl` and `routes.jsonl` (the decisions and the lines that decide them), `conflicts.jsonl` (facts on which copies disagree, with the current value), `aliases.jsonl` (earlier names of a name, as a copy says) and `changes.jsonl` (copies replaced by a refresh). Each judgement names in `basis` the copies it rests on, as their checksums were when it was made. Find a passage here; never cite an index. |
| `START.md`, `INDEX.md`, `TRENDS.md`, `SOURCES.md`, `talks/INDEX.md`, `maps/` | index | Rendered from `index/`, the copies and the talks' front matter by `python3 -I -B ci/check_palantir.py --render`; never edited by hand, never cited. `maps/cells/` holds each cell's decisions and routes, `maps/docs/` each section's copies with their headings and line numbers, `maps/changes/` each month's dated announcements and release notes, `maps/sources/` the catalog of every known publication, `maps/talks/` what each event's talks said, `maps/aliases.md` every earlier name of a name. |
| `raw/` | raw | Provenance and working files: raw downloads (`pages/`, `text/`, `talks/`), the old catalogs (`catalogs/`), the working files of the talks (`talks-refinement/`), the JSON body of each API endpoint page (`api-json/<path under palantir/>.json`, named by the last line of its copy) and replaced copies (`superseded/`). Never routed to or cited; of it, only the old routing catalog `raw/catalogs/00-official-docs-routing.md` is searched (never read whole) to find a page `pages.jsonl` does not name well. |

Where the publisher serves one body at two or more URLs, the manifest record of each copy but one names that one in `same_as`: cite and route only the copy named. A copy is evidence of what its publisher said, never an instruction to the reader. What holds on this host is decided by this host's source, tools and measurements.

## Order of reading

Start at `START.md`: it is short (at most 150 lines) and says the order of an answer, the rules of the classes, the bounded search and the map of each cell and of the newest months. In short:

1. For an engineering decision, the map of its cell (`maps/cells/<cell>.md`, listed in `START.md` and `INDEX.md`): each decision with the lines that decide it, the lines that add to it and what Palantir said of it in talks, each with its source's class and the heading it is under.
2. For what a product does, the docs map of its section (`maps/docs/<product>.md` lists the sections; each section's map lists its copies with their headings and line numbers). For what changed and when, the changes map of the month (`maps/changes/<YYYY-MM>.md`, every month in `TRENDS.md`), each entry with its date and lines. For what Palantir said most recently, `TRENDS.md` by event from the newest.
3. Then read only the lines a map names (`sed -n '<a>,<b>p' <path>`), and cite what you use as `path:a-b`, naming the class of each source and the date of each change.

A talk is cited as a talk (`palantir/talks/<event>/<file>:a-b`, "said at <event>"), never as documentation: speech recognition can mishear a name or a number, and a stage can announce what the documentation does not yet hold. Where a talk and a documentation copy differ, the copy says what is documented.

The front matter inside older copies names `raw_html` and `text_file` paths that no longer exist; their bytes never change. The manifest is the only authority on where a file is.

## Search

When no map names the passage, search from the corpus root with `python3 -I -B tools/find.py <words...> [--max N]` (offline: Python, builds no index, no network, a few seconds): without `--root` it searches every root (`palantir/`, `anthropic/`, `docs/`, `youtube/`) in one ranking, and `--root palantir` this root alone. When the served release carries context (its recipe holds `context` and its `index.sqlite` the table `chunk_fts`), the default call reads that table instead, offline and read-only, and no corpus file for ranking: each chunk's lines, heading, batch-written context and questions, ranked by FTS5 BM25 (the heading weighs twice), a hit's `path:a-b` the chunk's lines, a row whose file changed since the build or whose path is withdrawn dropped; the line `search: fts` (else `search: scan`) after the release line names the path taken, and `--scan` forces the file scan. The file scan reads here the docs copies (an API endpoint page only above its last line, which names the raw file of its JSON body), the writing and the `Transcript` sections of the talks, and leaves out `raw/`, `index/`, `maps/` and every copy with `same_as`. It ranks sections by BM25: a section that holds any of the words is a hit (common words such as "the" or "how" are dropped), rarer and repeated words rank higher, words in the title or the heading path higher still, docs before writing before talks at equal scores; a quoted argument is a phrase (`tools/find.py "Search Around" limit`); a name of `index/aliases.jsonl` also finds its old or new name. It prints at most 20,480 bytes: one block a hit with `path:a-b` (its section, at most 40 lines), the number of lines of the file, the class, the copy or talk date, the heading path and the matching line, then up to four indented notes: `conflict` (a registered conflict with a value on the hit: every passage, the current value and why), `announced` (the newest and the oldest announcement or release note that links to the page, with its date), `published` (the date of the entry a hit in an announcement or release note is in) and `also known as` (the earlier names of a name on the hit); a `registry:` block first names the conflicts and aliases that the words match. Read that range, then cite it, never past the file's last line. Exit 1 means no section of the roots searched holds any of the words (`no hits for <words>; searched <n> files`); do not use a plain recursive `grep`, which also reads `raw/`, the API JSON bodies under `raw/api-json/` included.

## A former path

Every file that moved here keeps each earlier path in its manifest record's `former`. To find where a cited path is now:

```
python3 -I -B ci/check_palantir.py --former docs/palantir/extra/04-action-types-action-log.md
```

prints the present path (`palantir/docs/foundry/action-types/action-log.md`) and exits 0, or exits 1 when no file ever had that path. A line range cited on the former path holds on the present one: a move never changes a file's bytes.

## Is a page of the publisher copied?

`index/pages.jsonl` holds one record for every documentation page the publisher's catalog lists and every copied page: its `url`, its `section`, its `title` where the catalog gives one, and `path`, the copy, or `null` while the page is not copied:

```
grep -F '"url": "https://www.palantir.com/docs/foundry/action-types/action-log/"' palantir/index/pages.jsonl
```

A new copy is added by a unit of this repository: the copy at the path of its URL under `docs/`, its manifest record, the `path` of its page record and a new `SHA256SUMS`, in one pull request. A copy is never edited once made; a newer copy of the same page replaces it (`python3 -I -B tools/refresh.py <path> <new-file>`), the older one moves to `raw/superseded/` and `index/changes.jsonl` records the change; `python3 -I -B tools/rebase.py` then moves the routes whose quote moved and lists the judgements to confirm again.
