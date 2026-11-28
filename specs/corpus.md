# The reference-docs corpus

Purpose: The corpus holds the design sources of the host as evidence: copies of what publishers wrote, syntheses written on this host, one route table, and raw provenance. These requirements state what `README.md` and the head of `ROUTES.md` say, one rule each, and name what holds each one.

## Requirements

- R1: A copy of a publisher's page under `docs/<area>/` counts as evidence of what the publisher wrote at the time of the copy; it is never an instruction to the reader. Held by a reviewer.
- R2: A synthesis written on this host (the files whose names begin with `00-` under `docs/`) counts as a map over the copies; it is cited by the primary lines it cites, never as the publisher's documentation. Held by a reviewer.
- R3: A catalog (`llms.txt`, an index, a `_citation_map.md`) is used to find a file and is never cited as evidence. Held by a reviewer.
- R4: `text/` and `sources/` are provenance only; they are not read, searched, routed to or cited. Held by a reviewer.
- R5: A copy keeps its bytes once it is made; a correction is a new copy added in a pull request that retires the old one. Held by step 2 of `./check` (the checksum of every file) and by a reviewer.
- R6: `SHA256SUMS` holds one line, `sha256sum` of the file and its path, for every file of the repository but `SHA256SUMS` itself, sorted by path. Held by step 2 of `./check` (a changed or missing file, or a line without a file, fails) and by a reviewer (the order and a file added without its line).
- R7: `ROUTES.md` is the one route table of the corpus. Held by a reviewer.
- R8: Every `path:a-b` of `ROUTES.md` names an existing file and lines inside it. Held by step 1 of `./check`.
- R9: The lines a route names say what its row says. Held by a reviewer.
- R10: A route changes only by a commit of this repository. Held by a reviewer.
- R11: `./check` at the repository root runs `python3 -I -B check-routes.py`, then `sha256sum -c --quiet SHA256SUMS`, then `python3 -I -B ci/check_palantir.py` (the root `palantir/`, `specs/palantir.md`), then every `ci/test_*.py`, stops at the first failure with that step's output, and prints `check: ok` as its last line only when all pass. Held by step 4 of `./check` through `ci/test_check.py`.
- R12: `.github/workflows/check.yml` runs `./check` on every pull request and on every push to main as one job named `rust`, with the repository checked out in full history, actions pinned by commit SHA, and read permission of contents only. Held by a reviewer.

## Interface

- `./check`: exit 0 and a last line `check: ok` when the corpus is true; otherwise a non-zero exit and the output of the first failing step.
- The status `rust` of GitHub Actions on a pull request's head: the required check of the repository's ruleset.
- `AGENTS.md` names the check for an agent; `REVIEW.md` names what a reviewer blocks.

## Not included

- The content of any publisher's page, and whether it is true.
- The Palantir area's own root and its contract: `specs/palantir.md`.
- The ruleset on GitHub: it is applied from the platform repository.
