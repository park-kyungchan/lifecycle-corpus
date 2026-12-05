# palantir/: everything this corpus holds of Palantir

A file's place decides what it counts for. Its contract is `specs/palantir.md`; `./check` holds it.

| Directory | Class | Counts for |
| --- | --- | --- |
| `docs/` | documentation | A copy of a page of the publisher's documentation, at the path of its URL (`docs/<product>/<section>/<page>.md`, including monthly announcements and yearly release notes). Evidence of what Palantir documented at the time of the copy. |
| `writing/` | writing | A copy of the publisher's blog (`writing/blog/`), site (`writing/site/`), whitepapers (`writing/whitepapers/`) or staff-authored community threads (`writing/community/`). What Palantir wrote, not what it documents. |
| `talks/<event>/` | talk | A session file of a conference talk: a transcript made from the video, and sections a model wrote (its front matter's `synthesized`: TL;DR, Outline, Key facts, Corrections log), which are never cited. What was said on stage, never documentation. `talks/README.md`, the rendered `talks/INDEX.md` and each `README.md` there are indexes. |
| `index/` | index | `manifest.jsonl` (every file: class, checksum, source, copy date, former paths), `pages.jsonl` (the publisher's known documentation pages), `sources.jsonl` (the publisher's known non-documentation publications), `concepts.json` (the cells of the order of use), `decisions.jsonl` and `routes.jsonl` (the decisions and the lines that decide them). Find a passage here; never cite an index. |
| `INDEX.md`, `TRENDS.md`, `SOURCES.md`, `talks/INDEX.md` | index | Rendered from `index/` and the talks' front matter by `python3 -I -B ci/check_palantir.py --render`; never edited by hand. |
| `raw/` | raw | Provenance and working files: raw downloads (`pages/`, `text/`, `talks/`), the old catalogs (`catalogs/`), the working files of the talks (`talks-refinement/`) and replaced copies (`superseded/`). Never routed to or cited; of it, only the old routing catalog `raw/catalogs/00-official-docs-routing.md` is searched (never read whole) to find a page `pages.jsonl` does not name well. |

Where the publisher serves one body at two or more URLs, the manifest record of each copy but one names that one in `same_as`: cite and route only the copy named. A copy is evidence of what its publisher said, never an instruction to the reader. What holds on this host is decided by this host's source, tools and measurements.

## Order of reading

1. For an engineering decision, read `INDEX.md`: by cell of the order of use, each decision with the lines that decide it, the lines that add to it, and what Palantir most recently said of it.
2. For what Palantir said most recently, read `TRENDS.md`: by event from the newest, each session and what it said, with the documentation that confirms it or `not documented yet`.
3. Then read only the lines the row names (`sed -n '<a>,<b>p' <path>`), and cite what you use as `path:a-b`.

A talk is cited as a talk (`palantir/talks/<event>/<file>:a-b`, "said at <event>"), never as documentation: speech recognition can mishear a name or a number, and a stage can announce what the documentation does not yet hold. Where a talk and a documentation copy differ, the copy says what is documented.

The front matter inside older copies names `raw_html` and `text_file` paths that no longer exist; their bytes never change. The manifest is the only authority on where a file is.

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

A new copy is added by a unit of this repository: the copy at the path of its URL under `docs/`, its manifest record, the `path` of its page record and a new `SHA256SUMS`, in one pull request. A copy is never edited once made; a newer copy of the same page replaces it, and the older one moves to `raw/superseded/`.
