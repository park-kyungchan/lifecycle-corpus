Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/concepts.json, palantir/index/decisions.jsonl, palantir/index/routes.jsonl and palantir/index/conflicts.jsonl; do not edit it by hand.

# Language: data (`language-data`)

The data of the ledger, in its language.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the docs passage that decides it; also: a passage that adds to it; said: what a talk said (a talk, never documentation), the latest first. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict: every value with its lines, date and class,
  which value is current and why; the conflicts of this cell close the map.

## `crate-key`: How is the key of a crate chosen, and may it be reused?

- decides: palantir/docs/widgetry/ledger/overview.md:3-4 · docs copy, copied 2026-01-15 · § Ledger overview
  - conflict `language-data.crate-key-name`: What the key of a crate is called.
    - crate key · palantir/docs/widgetry/ledger/overview.md:4-4 · undated · docs copy, copied 2026-01-15
    - yard key, renamed from crate key · palantir/docs/widgetry/announcements/2026-01.md:6-10 · 2026-01-20 · docs copy, copied 2026-02-01
    - current: yard key (since 2026-01-20). Why: The dated announcement renames the crate key; the overview, copied 2026-01-15, predates it.
- also: palantir/writing/blog/crate-keys.md:3-4 · publisher writing: blog, copied 2026-02-01 · § Why our crates keep their keys
- said (latest): palantir/talks/fair2/fair2-01.md:22-22 · talk transcript, fair2 · § Transcript · confirmed by palantir/docs/widgetry/ledger/overview.md
- said: palantir/talks/fair1/fair1-01.md:20-21 · talk transcript, fair1, 2025-03-01 · § Transcript · confirmed by palantir/docs/widgetry/ledger/overview.md

## Conflict `language-data.crate-key-name`: What the key of a crate is called.

- crate key · palantir/docs/widgetry/ledger/overview.md:4-4 · undated · docs copy, copied 2026-01-15
- yard key, renamed from crate key · palantir/docs/widgetry/announcements/2026-01.md:6-10 · 2026-01-20 · docs copy, copied 2026-02-01
- current: yard key (since 2026-01-20). Why: The dated announcement renames the crate key; the overview, copied 2026-01-15, predates it.
