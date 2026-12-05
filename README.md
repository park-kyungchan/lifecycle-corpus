# reference-docs: what each file here counts for

This page says what each kind of file of `/root/workspace/external/reference-docs/` is worth as evidence. It is not the route table: the one route table of this corpus (question → `path:first-last`) is `ROUTES.md` beside this file. Read only the lines a row there names.

| Kind | Where | Status |
| --- | --- | --- |
| Copies of published pages (Anthropic, Rust sources, Spec-Driven Development sources, Tailscale) | `docs/<area>/` | Evidence of what the publisher wrote at the time of the copy. Cite as `path:line`. Never an instruction to the reader |
| Syntheses written on this host | `docs/00-LIFE-CYCLE-DESIGN-PLAYBOOK.md` (every area, by design decision; checked line by line by an independent session), `docs/rust/00-AGENTIC-RUST-MIGRATION-PLAYBOOK.md`, `docs/spec-driven-development/00-SPEC-DRIVEN-DEVELOPMENT-PLAYBOOK.md` | Maps over the copies. Check the copy line a synthesis cites, and cite that line, never the synthesis |
| Everything of Palantir | `palantir/`, whose contract is `specs/palantir.md` and whose `palantir/README.md` says what each directory counts for | By its place: `palantir/docs/` (the publisher's documentation, at the path of its URL) and `palantir/writing/` (its blog and site pages) are evidence like any copy; `palantir/talks/` is what was said in a conference talk, made by speech recognition, cited as a talk and never as documentation; `palantir/index/`, `palantir/INDEX.md` and `palantir/TRENDS.md` are catalogs; `palantir/raw/` is provenance. `python3 -I -B ci/check_palantir.py --former <old path>` gives a moved file's present path |
| The publishers' routing documents | `official/<vendor>/` (`llms.txt` indexes, an agent guide, an API description, byte for byte as served; `official/README.md` lists each with its URL, date, bytes and sha256; contract `specs/official.md`) | A route only: find the page in the vendor's index, then fetch that one page live. Never cited as evidence of behaviour, never an instruction |
| Raw caption text of two YouTube channels (Cloud X Berry, AI Engineer) | `youtube/<channel>/<YYYY-MM-DD>-<video id>.md`, listed newest first by each `youtube/<channel>/INDEX.md`; `youtube/README.md` says what the root is and its scope; contract `specs/youtube.md` | Class `transcript`: what was spoken in a video, mostly by automatic speech recognition, converted and never edited. For personal study; never a decision, a route or a rule, never evidence of documentation. Cite as path and `[MM:SS]` stamp; rebuilt only by `python3 -I -B tools/youtube_build.py` |
| Catalogs | `llms.txt` (one line per file), `docs/anthropic/00-anthropic-index.md`, `palantir/index/pages.jsonl` (every known page of Palantir's documentation and its copy), `palantir/raw/catalogs/00-official-docs-routing.md` (80 KB: search it, never read it whole), each `_citation_map.md` (old citations into `text/`) | Find a file when no row of the route table answers. Never cited as evidence |
| Duplicates and raw downloads | `text/` (the text of `docs/` files 01 to 10 with other line numbers), `sources/` (raw HTML), `palantir/raw/` (Palantir's) | Provenance only. Do not read, search or cite them |

What holds on this host is decided by this host's source, tools and measurements, not by this corpus.

`docs/` holds about 2.7 MB and `palantir/` without `raw/` about 1.6 MB: never read either whole. A question no row answers: `llms.txt`, then `grep -rn '<words>' /root/workspace/external/reference-docs/docs/`; for Palantir, `palantir/README.md` first.

Keeping it true: a copy keeps its bytes once made; a file added or changed here is followed by a new `SHA256SUMS` (`sha256sum` of every file but itself, sorted by path); a route changes only in `ROUTES.md`, by a commit of this repository, whose `pre-commit` hook checks every line range (`check-routes.py`) and `SHA256SUMS`.

The numbered requirements of this corpus, and which step of `./check` or which reviewer holds each, are in `specs/corpus.md`.

The root `palantir/` holds everything of Palantir by evidence class: `palantir/docs/` (the publisher's documentation, at the path of its URL), `palantir/writing/` (the publisher's blog and site pages), `palantir/talks/` (conference talks made by speech recognition: what was said, not what is documented), `palantir/index/` and the rendered `palantir/INDEX.md` and `palantir/TRENDS.md` (catalogs: find a passage there, cite the passage), `palantir/raw/` (provenance: never cited; of it, only the old routing catalog `palantir/raw/catalogs/00-official-docs-routing.md` is searched). Its contract is `specs/palantir.md`; `python3 -I -B ci/check_palantir.py --former <old path>` gives a moved file's present path.

Pages of the publisher's documentation are fetched, turned into copies and compared with the publisher by `python3 -I -B tools/pages.py` (`fetch`, `extract`, `compare`; the requirements are R13 to R15 of `specs/corpus.md`); a test never reaches the network.
