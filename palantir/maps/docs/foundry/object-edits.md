Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/object-edits

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/object-edits/how-edits-applied.md · How user edits are applied · copy date not recorded · 222 lines
  - 18 Edit objects via Actions · 24 › User edits on live data · 28 › How to discard/wipe/delete existing user edits · 40 Ontology entity version control · 46 › Entity version control between front-end consumers and the Actions server · 50 › Entity version control within the Actions server · 77 Persistent storage of user edits · 86 Resolve conflicting user edits and datasource updates
  - 98 › Strategy 1: Apply user edits (default) · 126 › Strategy 2: Apply most recent value · 211 Table of Contents · 219 Page Navigation
- palantir/docs/foundry/object-edits/materializations.md · Documentation | Object edits and materializations > Materializations · copied 2026-11-28 · 159 lines
  - 13 Use cases for materializations · 24 Create a materialized dataset · 30 Comparison of writeback datasets and materialized datasets · 38 › Build schedules in writeback and materialized datasets · 51 › Retention of writeback and materialized datasets · 59 › Dataset schema in writeback and materialized datasets · 70 › Restricted view materialization options
  - 86 › Materializing datasets from restricted views · 136 › Materializing datasets from restricted view restrictions · 144 › Branching · 153 Troubleshooting · 155 › `Catalog:TransactionDataDeleted` error when reading a materialized dataset
- palantir/docs/foundry/object-edits/overview.md · Documentation | Object edits and materializations > Overview · copied 2026-11-28 · 19 lines
- palantir/docs/foundry/object-edits/permission-checks.md · Documentation | Object edits and materializations > Permission checks for Actions · copied 2026-11-28 · 66 lines
  - 13 Edits of single-datasource objects · 22 Edits of multi-datasource objects · 34 › Create object · 42 › Edit or modify object · 50 › Delete object · 56 › Create link · 62 › Delete link
- palantir/docs/foundry/object-edits/schema-migrations.md · Documentation | Object edits and materializations > Manage schema changes · copied 2026-11-28 · 131 lines
  - 11 Changing object type schema · 19 › Example workflow · 33 List of breaking schema changes · 45 List of non-breaking schema changes · 53 List of supported schema migrations in OSv2
- palantir/docs/foundry/object-edits/user-edit-history.md · Documentation | Object edits and materializations > Enable user edit history · copied 2026-12-05 · 41 lines
  - 21 Edit history timestamps · 27 Common issues and notes · 37 Disable edit history
