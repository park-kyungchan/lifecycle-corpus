Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/concepts.json, palantir/index/decisions.jsonl, palantir/index/routes.jsonl and palantir/index/conflicts.jsonl; do not edit it by hand.

# Engine: data (`engine-data`)

How the Engine holds and serves the objects: storage and indexing, query at scale, and subscriptions to changes in real time.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the docs passage that decides it; also: a passage that adds to it; said: what a talk said (a talk, never documentation), the latest first. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict: every value with its lines, date and class,
  which value is current and why; the conflicts of this cell close the map.

Over 40960 bytes, so in 2 parts, in order:

- palantir/maps/cells/engine-data-01.md: engine-data.aggregation to engine-data.ontology-sql-release-stage
- palantir/maps/cells/engine-data-02.md: engine-data.osv1-deprecation-status to engine-data.search-around-result-limit
