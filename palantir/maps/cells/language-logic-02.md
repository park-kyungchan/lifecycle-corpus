Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/concepts.json, palantir/index/decisions.jsonl, palantir/index/routes.jsonl and palantir/index/conflicts.jsonl; do not edit it by hand.

# Language: logic (`language-logic`) (part 2 of 2)

How the Ontology states the reasoning behind a decision: functions, models bound to the Ontology, and scenarios that test a decision before it is made.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the docs passage that decides it; also: a passage that adds to it; said: what a talk said (a talk, never documentation), the latest first. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict: every value with its lines, date and class,
  which value is current and why; the conflicts of this cell close the map.

Part 2 of 2, listed in palantir/maps/cells/language-logic.md; previous palantir/maps/cells/language-logic-01.md.

## `language-logic.undefined-values`: How should a function handle a property or a link of an object it reads that may be undefined?

- decides: palantir/docs/foundry/functions/undefined-values.md:15-29 · docs copy, copied 2026-11-28 · § Handle undefined values
- decides: palantir/docs/foundry/functions/undefined-values.md:31-42 · docs copy, copied 2026-11-28 · § Non-null assertion operator
