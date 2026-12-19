Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/interfaces

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/interfaces/create-interface.md · Documentation | Interfaces > Create an interface · copied 2026-11-28 · 62 lines
  - 37 Create interface link types (optional) · 50 Create interface action type constraints (optional)
- palantir/docs/foundry/interfaces/edit-interface-definition.md · Documentation | Interfaces > Edit an interface definition · copied 2026-11-28 · 70 lines
  - 16 Add new properties · 40 Add shared properties · 44 Add a link type constraint · 48 Add an action type constraint · 52 Remove properties · 58 Remove or edit link type constraints · 66 Remove or edit action type constraints
- palantir/docs/foundry/interfaces/edit-interface-implementation.md · Documentation | Interfaces > Edit an interface implementation · copied 2026-11-28 · 29 lines
  - 15 1. Delete an interface implementation · 23 Update implementation mappings
- palantir/docs/foundry/interfaces/extend-interface.md · Documentation | Interfaces > Extend an interface · copied 2026-11-28 · 33 lines
- palantir/docs/foundry/interfaces/implement-interface.md · Documentation | Interfaces > Implement an interface · copied 2026-11-28 · 98 lines
  - 20 How to implement an interface in Ontology Manager · 24 › 1. Select your interface and object type · 42 › 2. Map local properties · 48 › 3. Map link type constraints · 54 › 4. Map action type constraints · 60 › 5. Save changes · 64 How to implement an interface in Pipeline Builder · 68 › 1. Open output type configuration · 74 › 2. Select the interface to implement
  - 84 › 3. Map local properties · 90 › 4. Review implemented interfaces
- palantir/docs/foundry/interfaces/interface-action-type-constraints.md · Documentation | Interfaces > Interface action type constraints · copied 2026-11-28 · 111 lines
  - 27 Action type constraints · 41 Parameter constraints · 59 Implementing action type constraints · 79 Interface extensions · 85 Choosing required vs. optional constraints · 93 Limitations · 97 › Current levels of support · 109 › Constraint semantics
- palantir/docs/foundry/interfaces/interface-link-types-overview.md · Documentation | Interfaces > Interface link types · copied 2026-11-28 · 42 lines
  - 17 Link type constraints · 26 Link target: Interface · 32 Link target: Object type · 38 Cardinality
- palantir/docs/foundry/interfaces/interface-metadata.md · Documentation | Interfaces > Metadata reference · copied 2026-11-28 · 19 lines
- palantir/docs/foundry/interfaces/interface-overview.md · Interfaces · copy date not recorded · 81 lines
  - 22 Interface features · 28 Differences between interfaces and object types · 40 Interface permissions · 44 Current levels of support · 65 Get started with interfaces · 69 Table of Contents · 78 Page Navigation
- palantir/docs/foundry/interfaces/upgrade-interface-implementation.md · Documentation | Interfaces > Upgrade an interface implementation · copied 2026-12-19 · 85 lines
  - 21 Changes that require an upgrade · 32 Identify object types that require an upgrade · 38 Upgrade an object type · 42 › 1. Open the migration assistant · 46 › 2. View the migration · 52 › 3. Map the constraints · 62 › 4. Review and apply the migration · 70 Migration deadlines · 79 Migrations in Marketplace installations · 83 Permissions
