Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/concepts.json, palantir/index/decisions.jsonl, palantir/index/routes.jsonl and palantir/index/conflicts.jsonl; do not edit it by hand.

# Engine: data (`engine-data`) (part 2 of 2)

How the Engine holds and serves the objects: storage and indexing, query at scale, and subscriptions to changes in real time.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the docs passage that decides it; also: a passage that adds to it; said: what a talk said (a talk, never documentation), the latest first. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict: every value with its lines, date and class,
  which value is current and why; the conflicts of this cell close the map.

Part 2 of 2, listed in palantir/maps/cells/engine-data.md; previous palantir/maps/cells/engine-data-01.md.

## Conflict `engine-data.osv1-deprecation-status`: Whether Object Storage v1 (Phonograph) is deprecated.

- not deprecated or removed; OSv2 recommended for new object types · palantir/docs/foundry/announcements/2023-05.md:115-117 · 2023-05-26 · docs copy, copied 2026-12-05
- planned deprecation; unavailable after June 30, 2026 · palantir/docs/foundry/object-databases/object-storage-v1.md:9-12 · undated · docs copy, copied 2026-11-28
- planned deprecation; unavailable after June 30, 2026 · palantir/docs/foundry/object-backend/overview.md:82-85 · undated · docs copy
- planned deprecation; unavailable after June 30, 2026 · palantir/docs/foundry/ontologies/oss-limitations.md:59-63 · undated · docs copy
- current: planned deprecation, unavailable after 2026-06-30. Why: The 2023 announcement predates the deprecation; four current reference pages carry the planned-deprecation callout with the 2026-06-30 cutoff (a date already past on the copy date, which the pages do not yet reflect).

## Conflict `engine-data.search-around-result-limit`: The maximum size of the result object set of a single Search Around on Object Storage v2.

- 100,000 objects by default; higher scale only after contacting Palantir Support · palantir/docs/foundry/object-backend/overview.md:112-113 · undated · docs copy
- 10 million objects per Search Around (leaf set), 30 million total; above 100,000 OSS switches to Spark automatically · palantir/docs/foundry/ontologies/oss-limitations.md:76-78 · undated · docs copy
- 10 million objects on OSv2 (100,000 on OSv1) · palantir/docs/foundry/functions/api-object-sets.md:129-129 · undated · docs copy, copied 2026-11-28
- fewer than 10 million objects on OSv2 (input under 100,000 on OSv1) · palantir/docs/foundry/quiver/quiver-best-practices.md:57-57 · undated · docs copy, copied 2026-12-05
- current: 10 million objects (OSv2); 100,000 is the in-memory-to-Spark threshold and the OSv1 limit. Why: Three pages, including the dedicated OSS limits page, give 10 million and explain 100,000 as the automatic Spark switch threshold, so the overview bullet reads as the older pre-Spark default.
