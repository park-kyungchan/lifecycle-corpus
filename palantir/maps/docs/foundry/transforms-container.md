Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/transforms-container

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/transforms-container/container-overview.md · Documentation | Containers > Overview · copied 2026-12-05 · 47 lines
  - 20 Image requirements
- palantir/docs/foundry/transforms-container/transforms-sidecar.md · Documentation | Containers > Spark sidecar transforms · copied 2026-12-05 · 489 lines
  - 26 Prerequisites · 33 Architecture · 60 Build an image · 66 Push an image · 80 Write a Spark sidecar transform · 87 Example 1: Sidecar running as a server · 89 › Dockerfile · 124 › Server logic · 141 › Server logic · 166 Example 2: Sidecar wrapping a CLI · 168 › Dockerfile · 203 › Entrypoint · 261 › Example 1: Single execution · 315 › Example 2: Parallel execution · 381 › Example utilities
  - 472 Resource profiles · 476 › Available resource profiles
