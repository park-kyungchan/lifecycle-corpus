# Design: the root anthropic/, under the contract of palantir/

Unit A-1 of the objective `corpus-anthropic`. User decisions of 2026-12-05: `anthropic/` follows the same contract as `palantir/`, generalized rather than forked; its sources are Anthropic's own writing (www.anthropic.com news, engineering and research posts; claude.com resources, guides and customer stories; the claude.dev blog), not the product documentation (agents reach the live docs through `official/claude-code` and `official/claude-api`) and no video; decisions and routes sit in five cells by host use. `palantir/` stays byte-identical in behaviour.

## 1. Why

`docs/anthropic/` held 59 hand-made files: copies cut by hand from 2026-11, a hand index that covered 10 of them, and no checksum, class, date or map an agent could rely on. The `palantir/` contract already answers those defects (`designs/palantir-agentuse.md` section 2): place decides class, the manifest holds checksum, source, copy date and former paths, the navigation is rendered and bounded, judgements carry their basis, and `tools/find.py` is the search. The collection of 2026-12-05 (1,277 pages, every article page of the three sites) replaces the hand copies.

## 2. Layout

```
anthropic/
  README.md                 class by place, order of reading, search, former paths
  START.md                  rendered, <=150 lines: answer order, rules, search, cells, kinds, newest months
  writing/<kind>/<slug>.md  copies (class writing): news, engineering, research, blog, resources/articles,
                            resources/guides, resources/customer-stories, academy, other
  index/                    manifest.jsonl, sources.jsonl, concepts.json (5 cells), decisions.jsonl and
                            routes.jsonl (empty until unit A-2), optional conflicts/aliases/changes/cards
  maps/cells/<cell>.md      rendered: decisions and routes of a cell
  maps/writing/<dir>.md     rendered: months of publication of a kind; <dir>/<YYYY-MM|undated>.md the copies
                            of that month with their headings and line numbers
  maps/sources/<kind>.md    rendered: every known publication of a kind, newest first
  maps/aliases.md           rendered
  raw/                      fetch-logs/ (the collection's index, robots, fetch logs, scripts and URL lists;
                            not the 500 MB HTML cache), catalogs/ (the old hand catalogs), migration.jsonl
```

The slug is the collection's file name (the URL's last segment; a guide chapter `<guide>--<chapter>`). An Academy page moved from `docs/anthropic/` is `academy/<course>.md` or `academy/<course>--<lesson>.md`.

## 3. What is generalized

`ci/check_palantir.py` is one engine for a root. Its root-dependent names (every path under the root, the classes of the places, the cell ids, the source kinds and their labels, the required and allowed index files, the classes on which `decides` decides and whose headings `silent_has_hits` reads, the rendered and bounded files, the outside rule of R38, the renderer and the render command) come from a `Root` config that `use(root)` binds; the module binds `PALANTIR` when it loads, so its CLI, codes, output and tests are unchanged. `Render.cells` and `Render.sources` can leave out `INDEX.md` and `SOURCES.md`, and a root may give a `Render` subclass. Shared unchanged: the manifest and its codes, sorting, checksums, records of decisions, routes, conflicts, aliases, changes and cards with their basis, `same_as` and `duplicate_body`, the parts of a map over the bound, size bounds, `orphan`, `render_differs`, `SHA256SUMS` lines and `--former`.

The engine stays in `ci/check_palantir.py` because its tests and `ci/test_check.py` run that one file alone in a scratch tree; `ci/check_anthropic.py` loads its own instance of it by path, binds `ANTHROPIC` and adds `AnthropicRender` (the writing maps, the class label with kind and dates, `START.md`). `tools/find.py` takes `--root palantir|anthropic` (default `palantir`, output unchanged) and binds its paths the same way. `check-routes.py` reads `anthropic/` paths.

## 4. What differs from palantir/

- One class of copies, `writing`: no `documentation`, no `talk`, so no `pages.jsonl`, docs maps, changes maps, talks index, API pages or announcement notes. A `decides` route decides on `writing`; `said` routes cannot occur.
- The date that matters is the published date (`sources.jsonl`), not only the copy date: the writing maps go by kind and month of publication, `START.md` lists the newest months, and `find.py` prints `published <date>, copied <date>` or `undated`.
- Five cells by host use (`runtime`, `api`, `agents`, `models`, `operations`) in place of the fifteen of the order of use.
- No outside rule: `docs/anthropic/` keeps the product-documentation copies of section 5, and `text/`, `sources/` keep the old raw files of `01`-`10` (provenance, never read).
- No `INDEX.md`, `TRENDS.md` or `SOURCES.md`: `START.md` holds the cells and kinds tables itself.

## 5. The migration of docs/anthropic/ (59 files)

- 42 files were copies of a page the collection holds: each is removed and its path is in the `former` of the new copy of the same URL. The new copy has other bytes, so the routes were re-found: every `path:a-b` of `ROUTES.md`, `llms.txt`, `README.md`, both playbooks and the SDD citation map was mapped line by line (exact, then fuzzy within the neighbouring lines) and checked by its first and last lines.
- 8 Academy pages (course pages `09`, `10` and the six lessons of `extra/skills-*`) moved unchanged to `writing/academy/` (Academy is Anthropic's published writing; the collection did not fetch it).
- 3 catalogs moved unchanged to `raw/catalogs/`: `00-anthropic-index.md` and `_citation_map.md` (replaced as navigation by `START.md` and the maps; kept as provenance like `palantir/raw/catalogs/`) and `extra/additional-anthropic-resources.md` (a note written on this host, not a copy).
- 6 stay in `docs/anthropic/`: the platform documentation pages `11`, `13`-`16` and the Claude Code changelog excerpt `12`. They are product documentation, which the user's decision keeps out of `anthropic/` (the live page is the authority, reached through `official/`); `ROUTES.md` cites them as dated copies, so they are kept, not deleted.

`raw/migration.jsonl` records each of the 59 (`replaced`, `moved`, `kept`) with both checksums.

## 6. Not in this unit

Decisions, routes, conflicts and aliases of `anthropic/` (unit A-2, section 7); copies of Academy courses beyond the 8 moved; a refresh tool for `anthropic/` copies (`tools/refresh.py` is `palantir/`'s).

## 7. Unit A-2: decisions, routes, conflicts and aliases

`anthropic/index/` now holds 122 decisions (`runtime` 25, `api` 23, `agents` 26, `models` 23, `operations` 25; none silent), 522 routes (each decision 2 to 6: 1 to 3 `decides` passages, the newest dated post preferred, and `also` passages that add an older statement, a number or a caveat), 21 known conflicts (an older post's recommendation, default, price or release stage that a later dated post replaced, with the current value and why) and 9 aliases (a renamed product, only where one copy's lines name both names). Five readers each proposed one cell's records from the copies; every quote was checked against its lines (`quote_not_found` of the engine, run before the records were written) and every record was read again before it was kept. A decision's `basis` lists its deciding copies newest first, and a cell map lists the routes of a role newest first (`specs/anthropic.md` R14), so the first route under a decision is the newest statement.

## Measured use

2026-12-05, this worktree, `python3 -I -B tools/find.py --root anthropic <words>` from the corpus root, one run a question: ten host questions of the unit's author (two a cell), the words a host would type, and whether one of the first five hits overlaps a passage that the decision of the question routes to (same path, overlapping lines). ms is the wall time of the process; bytes the size of its output (bound 20,480).

| # | Cell | Host question | find.py words | Decision | hit@5 (rank) | ms | bytes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `runtime` | When should I hand work to a subagent instead of the main session? | subagents "main conversation" | `runtime.subagents-when` | yes (1) | 352 | 4223 |
| 2 | `runtime` | Should a must-hold rule be a hook rather than a CLAUDE.md instruction? | hooks deterministic | `runtime.hooks-enforcement` | yes (1) | 338 | 7422 |
| 3 | `api` | Where do prompt cache breakpoints go, and what goes first? | "prompt caching" static | `api.prompt-caching` | yes (1) | 323 | 994 |
| 4 | `api` | When should requests go through the Message Batches API? | "Batches API" | `api.batch` | yes (3) | 329 | 6158 |
| 5 | `agents` | When is a multi-agent system worth it over a single agent? | multi-agent "single agent" | `agents.multi-agent-when` | yes (1) | 378 | 11851 |
| 6 | `agents` | How should an agent's context be curated? | "context engineering" | `agents.context-engineering` | yes (3) | 589 | 14534 |
| 7 | `models` | Which effort level should Opus 5.5 run at? | effort medium "Opus 5.5" | `models.effort` | yes (2) | 400 | 20061 |
| 8 | `models` | What happens to a model's weights when it is deprecated? | deprecation weights | `models.deprecation` | yes (1) | 335 | 1411 |
| 9 | `operations` | How do I defend an agent against prompt injection? | "prompt injection" defense | `operations.prompt-injection` | yes (1) | 388 | 15300 |
| 10 | `operations` | How do admins see and cap Claude spend? | spend limit admins | `operations.cost-control` | yes (3) | 314 | 9319 |

hit@5: 10 of 10 (rank 1 for 6); 314 to 589 ms; 994 to 20061 bytes. The first run gave 9 of 10: for question 9 the top hit was `anthropic/writing/research/prompt-injection-defenses.md` (2025-11-24), which no route named; it is now an `also` route of `operations.prompt-injection`, and the table is the run after that. The search ranks by words, not by date: for questions 4, 6 and 7 an older or neighbouring section ranks above the passage that decides, so the cell map (newest first) and the conflict notes of the hit lines remain the way to the newest statement. For product behaviour these passages are not the documentation (`START.md`, step 6: `official/claude-code/llms.txt`, `official/claude-api/llms.txt`).
