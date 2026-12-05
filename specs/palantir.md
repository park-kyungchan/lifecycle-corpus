# The root palantir/

Purpose: Everything the corpus holds of Palantir lives under one root, `palantir/`, in a tree an agent reads by listing it: the publisher's documentation at the publisher's own sections, the publisher's writing (blog, site pages, whitepapers and staff-authored community threads), the conference talks, the indexes over them, and the raw provenance. Every file has one evidence class, decided by its place. Two files hold every engineering decision and every route to the passage that decides it; `palantir/INDEX.md`, `palantir/TRENDS.md`, `palantir/SOURCES.md` and `palantir/talks/INDEX.md` are rendered from the indexes and the talks' front matter. These requirements state what holds for the root; `ci/check_palantir.py` holds each one that names a code, and `ci/test_check_palantir.py` proves each such code on invented fixture trees under `ci/fixtures/palantir/`.

A refusal is printed as one line `<code>@<path>[:<line>]`, the path from the corpus root and the line that of the record in its file. Paths in every record are from the corpus root.

## Requirements

### The program

- R1: While `palantir/index/manifest.jsonl` does not exist, `python3 -I -B ci/check_palantir.py` checks nothing, prints `palantir: no root` and exits 0; `--render` writes nothing and prints the same; `--former` exits 1. Held by `ci/check_palantir.py` through `ci/test_check_palantir.py` (`test_no_root`).
- R2: The program checks the tree of the directory that holds its own `ci/`, and takes no root argument. Without an option it prints one line per refusal, then `palantir: <n> files, <m> routes, <k> errors` (n the files under `palantir/`, m the records of `routes.jsonl` of a valid form, k the refusals), and exits 1 on any refusal, else 0. Held by `ci/check_palantir.py` through `ci/test_check_palantir.py`.
- R3: `./check` runs the program as its step 3, after the checksums and before the tests. Held by `ci/test_check.py` (`test_order_checksums_palantir_tests`), and by `specs/corpus.md` R11.

### The tree (point 1)

- R4: Under `palantir/`, a file's place decides its class, and nothing else does: `palantir/README.md`, `palantir/INDEX.md`, `palantir/TRENDS.md` and `palantir/SOURCES.md` are class `index`; a file under `docs/` is class `documentation` (the publisher's documentation, including monthly announcements under `docs/foundry/announcements/` and rendered yearly release notes under `docs/foundry/release-notes/`); under `writing/`, class `writing` (the publisher's blog under `writing/blog/`, site pages under `writing/site/`, whitepapers under `writing/whitepapers/` and staff-authored community threads under `writing/community/`); under `talks/<event>/`, class `talk` (a session file of a conference talk: a transcript made by speech recognition or by a model from the video, beside sections a model wrote, which its front matter names, R45), except that a file directly under `talks/`, or one named `README.md` anywhere under `talks/`, is class `index`; under `index/`, class `index`; under `raw/`, class `raw` (provenance and working files, never routed). A `README.md` outside `talks/` takes the class of its place. A file in no place named here is refused `place_unknown`. Held by `ci/check_palantir.py` through `test_place_unknown`.
- R5: A file of class `talk` begins with front matter, a first line `---` and a closing line `---`, that holds non-empty top-level keys `event`, `title`, `session_type` and `duration`; else it is refused `talk_front_matter_missing`. A working file of the talks belongs under `raw/`. Held by `ci/check_palantir.py` through `test_talk_front_matter_missing`.
- R6: A file of class `documentation` is at the path of its source URL, `palantir/docs/<product>/<section>/<page>.md`. Held by a reviewer.

### The records

- R7: Each of `palantir/index/manifest.jsonl`, `pages.jsonl`, `sources.jsonl`, `decisions.jsonl` and `routes.jsonl` holds one JSON object a line, with exactly the fields its requirement names, each of the type named (a string, a non-empty string where a text is required, null only where it says so); a line that is not such an object, an empty line included, is refused `record_invalid` and is not read further. Held by `ci/check_palantir.py` through `test_record_invalid`.
- R8: The manifest is sorted by `path`, `pages.jsonl` by `url`, `sources.jsonl` by `url`, `decisions.jsonl` by `id`, and `routes.jsonl` by `decision`, then `path`, then `lines`, each key greater than the one before it in byte order; a record whose key is not is refused `unsorted` (two decisions with one `id` are refused by R23 instead). Held by `ci/check_palantir.py` through `test_unsorted_manifest`, `test_unsorted_pages`, `test_unsorted_sources`, `test_unsorted_decisions` and `test_unsorted_routes`.
- R9: `palantir/README.md`, `palantir/index/concepts.json`, `pages.jsonl`, `sources.jsonl`, `decisions.jsonl` and `routes.jsonl` exist; a missing one is refused `index_file_missing`. Held by `ci/check_palantir.py` through `test_index_file_missing`.
- R10: `palantir/index/` holds no directory; one is refused `index_directory`. No file but `decisions.jsonl` holds decisions, and none but `routes.jsonl` holds routes: `palantir/index/` holds no file but `manifest.jsonl`, `pages.jsonl`, `sources.jsonl`, `concepts.json`, `decisions.jsonl` and `routes.jsonl`, and any other is refused `index_file_unknown`. Held by `ci/check_palantir.py` through `test_index_directory` and `test_index_file_unknown`.

### The manifest (point 2)

- R11: `palantir/index/manifest.jsonl` holds one record for every file under `palantir/` but itself: `path`, `sha256`, `class` (one of `documentation`, `writing`, `talk`, `index`, `raw`), `source` (the source URL, or null), `copied` (YYYY-MM-DD, or null), `title` (or null), `former` (the list of every earlier path of the file in this repository, oldest first), optionally for class `documentation` or `writing`, `same_as` (R47), and, optionally for class `documentation`, `markdown_sha256` (a string holding the SHA-256 of the publisher's fetched Markdown for a copy whose body is not the raw Markdown form of `specs/corpus.md` R14). A file without a record is refused `manifest_record_missing`. Held by `ci/check_palantir.py` through `test_manifest_record_missing`.
- R12: A record whose `path` is no file under `palantir/` other than the manifest is refused `manifest_file_missing`. Held by `ci/check_palantir.py` through `test_manifest_file_missing`.
- R13: `sha256` is null in the records of `palantir/INDEX.md`, `palantir/TRENDS.md`, `palantir/SOURCES.md` and `palantir/talks/INDEX.md`, which their rendering holds (R34), and 64 lower-case hexadecimal digits in every other record; where present, `markdown_sha256` is 64 lower-case hexadecimal digits; else it is refused `sha256_invalid`. Held by `ci/check_palantir.py` through `test_sha256_invalid`.
- R14: A file whose bytes' SHA-256 differs from its record's `sha256` is refused `checksum_differs`. Held by `ci/check_palantir.py` through `test_checksum_differs`.
- R15: A record whose `class` is not the class of its path by R4 is refused `class_differs`. Held by `ci/check_palantir.py` through `test_class_differs`.
- R16: Two records of class `documentation` or `writing` with one `source` are refused, the later one `source_duplicate`. Held by `ci/check_palantir.py` through `test_source_duplicate`.
- R17: A `former` path that two records hold, or one record twice, is refused `former_duplicate`. Held by `ci/check_palantir.py` through `test_former_duplicate`.
- R18: A `former` path that names an existing file is refused `former_exists`. Held by `ci/check_palantir.py` through `test_former_exists`.
- R19: A `copied` of the manifest or a `date` of a route that is not null and not a calendar date of the form YYYY-MM-DD is refused `date_invalid`. Held by `ci/check_palantir.py` through `test_date_invalid`.

### The pages (point 3)

- R20: `palantir/index/pages.jsonl` holds one record for every known page of the publisher's documentation: `url`, `section`, `title` and `path` (the copy's path, or null while the page is not copied). A `path` that is not a manifest record of class `documentation` whose `source` is that `url` is refused `page_path_invalid`. Held by `ci/check_palantir.py` through `test_page_path_invalid`.
- R20b: `palantir/index/sources.jsonl` holds one record for every known non-documentation publication of the publisher: `url` (non-empty string), `kind` (one of `blog`, `site`, `whitepaper`, `community`, `talk-video`), `title` (string), `date_published` (string or null) and `path` (the copy's path, or null while the source is not copied), sorted by `url` (R8). A `kind` outside that set is refused `source_kind_unknown`. A `path` that is not a manifest record of class `writing` or `talk` whose `source` is that `url` is refused `source_path_invalid`. Held by `ci/check_palantir.py` through `test_source_kind_unknown` and `test_source_path_invalid`.

### The concepts (point 4)

- R21: `palantir/index/concepts.json` is one JSON array of the cells of the order of use, each an object of exactly `id`, `title` and `definition`, non-empty strings: the bands `why`, `method` and `agents`, and the grid of `language`, `engine` and `toolchain` by `data`, `logic`, `action` and `security`, whose ids are `<layer>-<facet>` (`language-data` to `toolchain-security`); each of the fifteen ids once and no other. The array's order is the order of `palantir/INDEX.md`. A file that is not so is refused `concepts_invalid`. Held by `ci/check_palantir.py` through `test_concepts_invalid`.

### The decisions and the routes (point 5)

- R22: A decision of `palantir/index/decisions.jsonl` is `id`, `cell`, `question` and `silent` (false, or the text of the search that showed the publisher does not decide it), and, only for a silent decision, optionally `search` (a non-empty list of the terms searched, for R50). A `cell` that is no id of `concepts.json` is refused `cell_unknown`. Held by `ci/check_palantir.py` through `test_cell_unknown`.
- R23: Two decisions with one `id` are refused, the later one `decision_duplicate`. Held by `ci/check_palantir.py` through `test_decision_duplicate`.
- R24: A `question` over 160 bytes in UTF-8 is refused `question_too_long`. Held by `ci/check_palantir.py` through `test_question_too_long`.
- R25: A decision that is not `silent` and has no route of role `decides` on a path of class `documentation` is refused `decision_undecided`; a `silent` decision that has one is refused `silent_decided`. Held by `ci/check_palantir.py` through `test_decision_undecided` and `test_silent_decided`.
- R26: A route of `palantir/index/routes.jsonl` is `decision`, `role`, `path`, `lines` [a, b] and `quote`, and, only for role `said`, `event`, `date` (or null) and `confirms`. A route whose `decision` is no `id` of `decisions.jsonl` is refused `route_decision_unknown`. Held by `ci/check_palantir.py` through `test_route_decision_unknown`.
- R27: A `role` that is not `decides`, `also` or `said` is refused `role_unknown`. Held by `ci/check_palantir.py` through `test_role_unknown`.
- R28: A route whose `path` has no manifest record is refused `route_path_unknown`; one whose path is of class `raw` or `index` is refused `route_class_refused`. Held by `ci/check_palantir.py` through `test_route_path_unknown` and `test_route_class_refused`.
- R29: A route of role `decides` or `also` on a path not of class `documentation` or `writing` is refused `role_requires_copy`; a route of role `said` on a path not of class `talk` is refused `role_requires_talk`. Held by `ci/check_palantir.py` through `test_role_requires_copy` and `test_role_requires_talk`.
- R30: The `event` of a route of role `said` is the `event` of its session file's front matter; else it is refused `said_event_differs`. Held by `ci/check_palantir.py` through `test_said_event_differs`.
- R31: A `confirms` that is neither a path of a manifest record of class `documentation` nor the string `not_documented` is refused `confirms_invalid`. Held by `ci/check_palantir.py` through `test_confirms_invalid`.
- R32: Of `lines` [a, b], b - a over 80 is refused `lines_too_long`; a range not within 1 ≤ a ≤ b ≤ the file's number of lines is refused `lines_out_of_range`. A `quote` of fewer than 6 or more than 30 words is refused `quote_length`; a quote that is not inside lines a to b, white space runs compared as one space, is refused `quote_not_found`. Held by `ci/check_palantir.py` through `test_lines_too_long`, `test_lines_out_of_range`, `test_quote_length` and `test_quote_not_found`.
- R33: The lines a route names decide, add to or say what its decision asks, as its role says. Held by a reviewer.

### The rendering (point 6)

- R34: `python3 -I -B ci/check_palantir.py --render` writes `palantir/INDEX.md`, `palantir/TRENDS.md`, `palantir/SOURCES.md` and `palantir/talks/INDEX.md` (R53) from the records and the talks' front matter, writes their four lines of `SHA256SUMS` anew (in place, or inserted at the place of their path, keeping the list's order), then checks; it writes nothing while any other refusal stands. Without `--render`, a rendered file that differs from its rendering, or is missing, is refused `render_differs`. Held by `ci/check_palantir.py` through `test_render_differs`, `test_render_writes_the_indexes_and_their_sums` and `test_render_refuses_to_write_on_an_error`.
- R35: `palantir/INDEX.md` begins with a line that says it is rendered and from what; then, by cell in the order of `concepts.json`, one table row a decision that is not silent, with the columns Decision, Decides, Also and Latest said, each route as `path:a-b`; then the silent decisions with their search. A decision's Latest said is its route of role `said` of the greatest `event`, then the greatest `date`, null dates last, then the first in `routes.jsonl`. Held by `ci/check_palantir.py` through `test_rendered_files_say_so_on_their_first_line` and `test_latest_said_is_the_greatest_event_then_date`.
- R36: `palantir/TRENDS.md` begins with a line that says it is rendered and from what; then, by event from the newest (the front matter's `event` in descending byte order, so `devcon7` before `devcon6`), first a table of every session file of that event read from its front matter (file, title, session type, duration), then its routes of role `said` by cell: the decision, `path:a-b`, and the confirming path or `not documented yet`. Held by `ci/check_palantir.py` through `test_trends_by_event_in_descending_byte_order`.
- R36b: `palantir/SOURCES.md` begins with a line that says it is rendered and from what (`palantir/index/pages.jsonl` and `palantir/index/sources.jsonl`); then a summary table of copied and total counts by product and kind; then documentation grouped by product and section (ascending byte order), one row a page (Title, Copy or `not copied`, URL); then other publications grouped by kind (ascending byte order) and ordered by `date_published` descending (null dates last), then `url` ascending (Date, Title, Copy or `not copied`, URL). Held by `ci/check_palantir.py` through `test_rendered_files_say_so_on_their_first_line` and `test_sources_rendering_order`.

### A former path (point 7)

- R37: `python3 -I -B ci/check_palantir.py --former <path>` prints the present path of the file whose record holds that path in `former`, or that has it now, and exits 0; else it exits 1. Held by `ci/check_palantir.py` through `test_former_resolves_to_the_present_path`.

### Outside the root (point 8)

- R38: Once the manifest exists, a file whose path under `docs/`, `sources/` or `text/` holds `palantir` in any case, or whose name begins with one of `11-` to `19-` under `sources/` or `text/`, is refused `outside_root`. Held by `ci/check_palantir.py` through `test_outside_root`.
- R39: `check-routes.py` reads a route of `ROUTES.md` whose path begins with `docs/` or `palantir/` (a `palantir/` not inside a longer path), with every range it read before. Held by step 1 of `./check` through `ci/test_check.py` (`test_route_into_palantir`).

### Agent use (design `designs/palantir-agentuse.md`) [draft]

These lines are the contract of the objective `corpus-palantir-agentuse`; each becomes held, with its test, in the unit that implements it.

- R40 [draft]: `palantir/START.md` is class `index` and rendered by `--render`, at most 150 lines: the answer order, the use of `tools/find.py`, the rules of the classes (a talk's synthesized sections and every file under `index/`, `maps/` and `raw/` are never cited; an answer names the date of a change, the passage it supersedes and the class of each source), and the summaries of silent decisions and registered conflicts. A difference from its rendering is refused `render_differs`.
- R41 [draft]: `palantir/INDEX.md`, `TRENDS.md`, `SOURCES.md`, `START.md` and every file under `palantir/maps/` are rendered; each is at most 40,960 bytes with no line over 400 characters, else refused `size_exceeded`. `INDEX.md` holds one line per cell pointing to `maps/cells/<cell>.md`, and `SOURCES.md` one line per kind pointing to `maps/sources/<kind>.md`.
- R42 [draft]: `palantir/maps/docs/<product>/<section>.md` holds one line per copy of that section: title, path, `copied`, `same_as` when set, and the copy's level-2 and level-3 headings with their line numbers.
- R43 [draft]: `palantir/maps/changes/<YYYY-MM>.md` holds the headings of that month's announcement copy with their `Date published` and line ranges, and the copies replaced in that month from `index/changes.jsonl`.
- R44 [draft]: A file of class `documentation`, `writing` or `talk` that no rendered file reachable from `START.md` names is refused `orphan`.
- R45: A file of class `talk` also holds non-empty `video_id`, `url`, `transcript_source` (`asr`, `youtube-captions` or `gemini-video`), `writer_model` (`unknown` where no record names the model) and `synthesized` (a flow list `[a, b]`, not empty, of its section headings written by a model), else refused `talk_front_matter_missing`; a top-level front-matter value of a Markdown file under `palantir/` that is an absolute path (beginning with `/`, `~/`, a drive letter and a slash, or two backslashes) is refused `foreign_path`. Held by `ci/check_palantir.py` through `test_talk_front_matter_missing` and `test_foreign_path`.
- R46: A route whose lines [a, b] overlap a section of a talk whose heading is named in its `synthesized` (the section runs from its heading, of any level, to the line before the next heading of the same or a higher level) is refused `route_into_synthesis`. Held by `ci/check_palantir.py` through `test_route_into_synthesis`.
- R47: A manifest record of class `documentation` or `writing` may hold `same_as` (the path of the primary copy of the same body). A route to a record with `same_as` is refused `same_as_routed`; files of class `documentation` or `writing` whose bodies are equal after the front matter (white space runs compared as one space) and do not all lead, through `same_as`, to one file are refused `duplicate_body`, each but the first in byte order of path. Held by `ci/check_palantir.py` through `test_same_as_routed` and `test_duplicate_body`.
- R48 [draft]: `palantir/index/` may also hold `aliases.jsonl`, `conflicts.jsonl`, `changes.jsonl` and `cards.jsonl` (an amendment of R10).
- R49 [draft]: A decision, a route of role `decides`, a silence, a conflict, an alias and a card carry `basis`, a list of `{path, sha256}`; a basis whose `sha256` differs from its path's manifest record is refused `basis_stale`.
- R50 [draft]: A silent decision holds `search`, its terms; a term found in the title or a level-1 to level-3 heading of a file of class `documentation` is refused `silent_has_hits`.
- R51 [draft]: A record of `conflicts.jsonl` holds `fact`, `values` (each `{value, path, lines, date}`), `current` and `basis`; each is rendered in `START.md` and in the rows of the cells its paths belong to.
- R52 [draft]: A record of `aliases.jsonl` holds `old`, `new`, `path`, `lines` and `basis`; a line of a `documentation` copy saying a name was formerly, previously or is now known as another, with no alias record of that path, is refused `alias_missing`.
- R53: Directly under `palantir/talks/` there is no file but `README.md` and the rendered `INDEX.md`; any other is refused `hand_index`. `INDEX.md` begins with a line that says it is rendered and from what; then, by event in descending byte order, one table row a session file read from its front matter (File, Title, Session type, Duration, Video, Transcript source, Writer model, Synthesized). Held by `ci/check_palantir.py` through `test_hand_index` and `test_talks_index_is_rendered_from_front_matter`.
- R54 [draft]: `python3 -I -B tools/find.py <words>` searches with Python `re` the copies and talk transcripts, leaving out `raw/`, `index/`, `maps/` and `same_as` records, maps the words through `aliases.jsonl`, and prints at most 20,480 bytes: ranked `path:a-b` with the heading each range is under.
- R55 [draft]: `python3 -I -B tools/rebase.py` rewrites `lines` and `basis` of each route whose quote is no longer at its lines but occurs exactly once in its copy, and lists every other route refused `quote_not_found` or `basis_stale`.
- R56 [draft]: A copy replaced by a refresh is kept as `palantir/raw/superseded/<path>@<sha12>.md`; its manifest record gets `former_sha`, and `index/changes.jsonl` gets `{path, old_sha, new_sha, date}`.
- R57 [draft]: A copy of an API endpoint page keeps its description lines; the endpoint's JSON body is kept at `palantir/raw/api-json/<path>.json`.

## Interface

- `python3 -I -B ci/check_palantir.py`: the check; exit 0 or 1 and the last line `palantir: no root` or `palantir: <n> files, <m> routes, <k> errors`.
- `python3 -I -B ci/check_palantir.py --render`: writes the four indexes (`INDEX.md`, `TRENDS.md`, `SOURCES.md`, `talks/INDEX.md`) and their lines of `SHA256SUMS`, then checks.
- `python3 -I -B ci/check_palantir.py --former <path>`: the present path on standard output, exit 0; or exit 1.
- The files `palantir/index/manifest.jsonl`, `pages.jsonl`, `sources.jsonl`, `concepts.json`, `decisions.jsonl` and `routes.jsonl`, in the forms above; `palantir/INDEX.md`, `palantir/TRENDS.md`, `palantir/SOURCES.md` and `palantir/talks/INDEX.md`, rendered.

## Not included

- The root itself, any move of a file into it, and any route of the real corpus.
- A table from a Palantir primitive to this host's engine: a skill of the platform repository holds it.
- A fetch of the publisher's pages or a comparison with them.
- Whether a copy says what its publisher said: `specs/corpus.md` R1 to R5.
