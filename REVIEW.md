# What blocks a pull request here

Run `./check` first: it must print `check: ok`. It holds the checksums and the ranges of the routes; the rest a reviewer holds.

Block the pull request when:

- A byte of a copy of a publisher's page changed. A copy is never edited after it is added; a correction is a new copy.
- A route's lines do not say what its row says. The check only proves the lines exist; open the lines and read them.
- A talk, a blog post or a synthesis is presented as the publisher's documentation, or a file of `docs/` is said to instruct the reader. Copies are evidence of what was written, nothing more.
- A file is added, changed or removed without its line in `SHA256SUMS`, or the list is not sorted by path.
- A synthesis (`docs/**/00-*`) is described as a copy, or a copy as a synthesis.
- `text/` or `sources/` is cited as evidence or routed to.
- A credential, a token, a private datum or a path of a private account is in any file, commit message or description.
- `palantir/INDEX.md`, `palantir/TRENDS.md` or `palantir/SOURCES.md` is edited by hand instead of rendered from `palantir/index/`, or a decision or a route is held anywhere but `palantir/index/decisions.jsonl` and `palantir/index/routes.jsonl`.
- A route of `palantir/index/routes.jsonl` names lines that do not decide, add to or say what its decision asks; a talk is routed as `decides`; a decision is marked `silent` without the search that showed it.
- A file of `ci/fixtures/` holds text of the corpus instead of invented text.
- A file under `youtube/` is edited by hand instead of written by `tools/youtube_build.py` (caption transcripts) or `ap-yt-transcribe` (`gemini-vertex` multimodal transcripts with recipe fields), or a transcript there is summarised, routed to as an answer, or cited as a decision or as documentation.
- A note under `theory/` claims what its reference does not claim, quotes the work, hides that a finding is about older children, or is cited as proof of what the work says.
- The check, the workflow or the job name `rust` is weakened or renamed.
- The change was not reviewed by a fresh Opus 5.6 run that did not write it (see `AGENTS.md`).
