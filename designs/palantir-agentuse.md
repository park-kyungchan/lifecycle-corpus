# Design: an agent-friendly palantir/ that grows without an Opus redoing it

Intent: `corpus-palantir-agentuse` (confirmed 2026-12-05 by the user's word act-rq-1c99424a). Entry mode: design first; the contract changes go to `specs/palantir.md` as `[draft]` lines after this design is merged.

Basis: an independent adversarial evaluation of main 4dd914f (`/root/workspace/work/corpus-palantir-gap/agentfriendly-eval/report.md`, questions.jsonl, probe-results.jsonl). Measured there: on 20 hard questions with only the installed entry text, Sonnet scored 19/20 answers and 16.5/17 citations, Opus 18.5/20 and 16/17 (one run each, within noise). Every miss traced to a corpus defect or to the host `grep` (ugrep), not to the model. So the work removes what makes any model wrong, and keeps it removed as the corpus grows.

## 1. Problems this design answers (from the evaluation, F1-F10)

| # | Defect | Measured evidence |
| --- | --- | --- |
| F1 | 3 of 5 "silent" decisions are contradicted by copies; the skill tells agents to repeat silence | `aip/agent-stack.md:19,28-60`, `agent-sdk/advanced-customization.md:240-242` |
| F2 | conflicting values are not registered | Search Around 100,000 vs 10M; interface limits 90/5,000 vs 75/1,000; OSv1; Ontology SQL GA vs endpoint preview |
| F3 | entry files too big; the documented fallback grep returns 94 MB | INDEX.md 189,723 B (line up to 2,421 chars), SOURCES.md 1.1 MB, 441 API pages 27.3 MB of JSON |
| F4 | routes reach 366 of 5,723 content files; announcements not on the entry path | |
| F5 | a duplicate and a hand excerpt get cited | `release-notes/2026.md` = `announcements/release-notes.md`; `2026-11-ontology-excerpt.md` |
| F6 | talk files mix model-written TL;DR/Key facts with the transcript; foreign paths; hand index stale | 46 of 49; 42 `source: /home/...`; talks/INDEX.md says 42 |
| F7 | whitepapers garbled | `pdftotext` without `-layout` for all 43 |
| F8 | "agent" names four products | |
| F9 | `./check` guards form only | no size, silence, conflict, duplicate, synthesis or staleness checks |
| F10 | entry instructions mislead in details | grep over raw/, ugrep, talk class wording |

## 2. Invariants

1. **Copies are evidence; everything else is a pointer.** A publisher copy under `docs/` or `writing/` is byte-immutable between refreshes and is the only thing a `decides` route may cite. Talk transcripts are evidence of what Palantir said (`said`). Model-written text (talk TL;DR, Outline, Key facts; cards; conflict notes) is never cited.
2. **Navigation is generated.** Every navigation file (START.md, INDEX.md, TRENDS.md, SOURCES.md, `maps/**`, `talks/INDEX.md`) is rendered by `ci/check_palantir.py --render` (Python stdlib) from `index/` and the copies; `render_differs` refuses a hand edit. A generated file has a byte bound.
3. **Model judgments carry their basis.** A decision, a `decides` route, a silence judgment, a conflict adjudication, an alias confirmation and a card each record `basis: [{path, sha256}]`. When a basis file's manifest sha changes, `./check` refuses `basis_stale` until the record is re-confirmed or rebased.
4. **Roles by model tier.** A Sonnet writer ingests (copy, transcribe, front matter, `also`/`said` route proposals, alias confirmation, quote rebase). Decisions, silence, `decides` routes and conflict adjudication are Opus or human acts. Deterministic steps use no model.
5. **Search is a tool, not a habit.** `tools/find.py` (Python `re`) is the documented search: it excludes `raw/`, API JSON bodies and `same_as` secondaries, returns ranked `path:a-b` with heading context, and prints at most 20 KB.
6. **Measured, not asserted.** Success is a held-out eval run through the installed entry text verbatim, 3 runs per model, graded against gold `path:line`; a gold answer changes only with cited evidence.

## 3. Layout

```
palantir/
  START.md            generated, <=150 lines: answer order, find.py usage, class rules, silence and conflict summary
  INDEX.md            generated, <=40 KB: one line per cell -> maps/cells/<cell>.md
  TRENDS.md           generated, <=40 KB: newest talks and newest announcement months, links only
  SOURCES.md          generated, <=40 KB: per-kind/product counts -> maps/sources/<kind>.md
  maps/cells/<cell>.md            generated: today's INDEX rows of one cell (each <=40 KB)
  maps/docs/<product>/<section>.md generated: one line per page: title, path, H2/H3 with line numbers, same_as, copied
  maps/changes/<YYYY-MM>.md       generated: announcement headings with Date published and line ranges; copies replaced that month
  maps/sources/<kind>.md          generated: today's SOURCES rows of one kind
  docs/...            unchanged (publisher URL path); API pages keep description lines, JSON body -> raw/api-json/<path>.json
  writing/...         unchanged; whitepapers re-extracted with -layout
  talks/<event>/<event>-<NN>-<video_id>.md   transcript + marked synthesized sections
  talks/INDEX.md      generated from talk front matter
  index/              manifest, pages, sources, concepts, decisions, routes + aliases.jsonl, conflicts.jsonl, changes.jsonl, cards.jsonl (optional)
  raw/                provenance; + api-json/, superseded/
```

Where new things go: a new talk under `talks/<event>/`; a new docs page at its URL path with a `pages.jsonl` record; a new product directory needs one line in the product list of `specs/palantir.md`; a new source kind needs an R4 line and a class mapping, else `place_unknown` (already enforced).

## 4. Ingestion contract (what a new file carries)

- Talk front matter: `event`, `title`, `session_type`, `duration`, `video_id`, `url`, `transcript_source` (`asr` | `youtube-captions` | `gemini-video`), `writer_model`, `synthesized` (the headings that are model-written, e.g. `[TL;DR, Outline, Key facts]`), `source` (a corpus-relative raw path). No absolute path. Body: `## Transcript` with `[MM:SS]` stamps.
- Docs: manifest record with `same_as` (null or the primary path) in addition to R11's members.
- One command regenerates everything: `python3 -I -B ci/check_palantir.py --render`, then `./check`.

## 5. New refusals of ./check

`size_exceeded` (generated file over its bound, line over 400 chars, START.md over 150 lines), `orphan` (a citable file not reachable from START.md through the maps), `talk_front_matter_missing` extended to the keys of section 4, `foreign_path`, `route_into_synthesis`, `same_as_routed`, `duplicate_body` (same normalized body, no `same_as`), `silent_has_hits` (a silent decision's stored search now hits a documentation title or heading), `basis_stale`, `alias_missing` (a "formerly / previously known as / renamed" sentence in a copy without an `aliases.jsonl` row), `hand_index` (a non-generated file directly under `talks/` other than README.md). Existing `quote_not_found` and `lines_out_of_range` stay: they catch cites broken by a replaced copy.

## 6. Refresh and re-validation

1. A refresh writes the new copy and moves the old one to `raw/superseded/<path>@<sha12>.md`; the manifest gets the new sha and `former_sha`.
2. The renderer appends `{path, old_sha, new_sha, date}` to `index/changes.jsonl` and to `maps/changes/<YYYY-MM>.md`.
3. `./check` fails on moved quotes and stale bases.
4. `tools/rebase.py` (stdlib) rewrites `lines` and basis of each route whose quote occurs exactly once in the new copy.
5. The rest is queued: `also`/`said` to a Sonnet writer, `decides`/silence/conflict to Opus. The first U14 refresh records the three counts.

## 7. Evaluation harness

- Held-out set: 60 questions over the 15 cells written by a separate Opus session that builds no index, plus up to 20 of the user's; kinds: renamed, recent, conflict, stale value, silence, source class, synthesis, not in corpus. A third is rotated at each monthly refresh.
- `tools/eval/` (stdlib): the runner prompt quotes the installed OFFICIAL-DOCS.md section 4 and SKILL.md verbatim; each answer returns answer, cited `path:a-b`, files read; the grader checks citations mechanically (in range, citable class, not synthesis, not `same_as` secondary, not `raw/`) and answers against gold; disagreements are adjudicated with evidence.
- A run is named `palantir-agentuse-<date>`; results are stored under `raw/eval/<run>/` (not citable).
- The baseline run happens before any corpus change, so each later change is attributable.

## 8. Units (order)

1. **E0 eval baseline**: held-out set by a separate Opus; harness; baseline runs (3 x Sonnet, 3 x Opus) on main 4dd914f.
2. **S1 spec draft**: `specs/palantir.md` [draft] lines for sections 3-6 (R10 index files, talk keys, same_as, maps, bounds, new codes).
3. **D1 defects**: re-judge the 5 silent decisions (Opus, with basis); excerpt to `raw/superseded/` and 4 routes re-pointed to `2026-11.md`; `same_as` for the 4 duplicate groups; whitepapers re-extracted; talk front matter migrated (49 files plus U10's), `talks/INDEX.md` generated.
4. **N1 navigation**: renderer for START.md, INDEX split, maps, SOURCES split, changes; size and orphan checks.
5. **T1 find.py**, measured alone against the eval.
6. **C1 conflicts**: deterministic numeric scan; Opus adjudication; `conflicts.jsonl` rendered.
7. **B1 basis and rebase**: basis records, `basis_stale`, `silent_has_hits`, `tools/rebase.py`.
8. **A1 API JSON** bodies to `raw/api-json/`.
9. **P1 entry points** (lifecycle-platform PR, after the corpus is installed): OFFICIAL-DOCS.md section 4, the ontology-engineering skill, AGENTS.md, llms.txt.
10. **E1 re-measure** with the new entry text; fix misses by cause.
11. **G1 growth**: U10 talks (Sonnet and Gemini) and the first U14 refresh under the contract; `./check` green without Opus edits; score held.
12. **Use**: one real Sonnet schema proposal citing palantir/ (judged by the user).

## 9. Not in this design

Cards for every page; rewriting publisher copies; non-Palantir corpora; a vector search service.

Blog full text, a non-goal until then, is in scope by the user's decision of 2026-12-05 (unit U9b): every post of blog.palantir.com that a route gives is copied under `palantir/writing/blog/`.
