Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/object-permissioning

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/object-permissioning/configuring-rv-access-controls.md · Documentation | Object permissioning > Configuring restricted-view-backed object types · copied 2026-11-28 · 71 lines
  - 15 Use restricted views to back object types · 28 › Policy restrictions for indexing · 37 Ontology edits · 51 Security configuration
- palantir/docs/foundry/object-permissioning/managing-object-security.md · Documentation | Object permissioning > Managing object security · copied 2026-11-28 · 101 lines
  - 24 Object and property security policies · 36 Data source policies · 44 › Object and property policies vs. data source policies · 65 › Object input data sources · 74 › Configure data source policies with RVs and MDOs
- palantir/docs/foundry/object-permissioning/multi-datasource-objects.md · Documentation | Object permissioning > Multi-datasource object types (MDOs) · copied 2026-11-28 · 78 lines
  - 13 Types of multi-datasource object types (MDOs) · 24 Configure a multi-datasource object type · 36 FAQ · 38 › Are multi-datasource object types available for an object type indexed into Object Storage v1 (Phonograph)? · 42 › Are both column-wise MDO and row-wise MDO supported? · 46 › Are user edits and materializations supported for MDO?
  - 50 › What happens if a user cannot view some of the input datasources for a given object type? What will the user experience be like? · 56 › Is property multiplicity supported? · 60 › Can a property corresponding to a restricted view policy be mapped to multiple restricted view datasources if they share the same policy?
  - 64 › What is the difference between MDOs and linking two distinct object types with a foreign key relation? How should users decide between these options? · 68 › Which objects appear if two column-wise datasources for an object have different sets of primary keys? · 72 › Is there a limit to the number of datasources an object type can have? · 76 › Can I use MDOs with streaming object types?
- palantir/docs/foundry/object-permissioning/object-security-policies.md · Documentation | Object permissioning > Object security policies · copied 2026-12-05 · 202 lines
  - 21 Configure object and property security policies · 65 › Permissions to edit security policies · 71 › Permissions to download object data · 78 › Property security policy restrictions · 86 Configure access to object types · 90 Configure a granular policy · 96 › Granular policy limits for property security policies · 112 › Compare user markings to constant markings
  - 138 Configure mandatory controls · 144 Materializations with object security policies · 163 Test object security policies · 173 › Current object security policy testing limitations · 178 Migrate from restricted views to object security policies · 188 › Limitations · 198 › Preserve discretionary security
- palantir/docs/foundry/object-permissioning/ontology-permissions-legacy.md · Documentation | Object permissioning > Legacy ontology permissions · copied 2026-11-28 · 149 lines
  - 28 Ontology roles · 43 › Create new resources with Ontology roles · 51 › Type-specific edit permissions with Ontology roles · 84 › Read-only views · 92 Datasource derived permissions · 102 › View permissions · 108 › Type-specific edit permissions · 139 › Read-only views · 143 › Deleting the backing dataset
- palantir/docs/foundry/object-permissioning/ontology-permissions.md · Documentation | Object permissioning > Ontology permissions · copied 2026-11-28 · 93 lines
  - 29 Example of project-based permission · 37 Viewing object types and objects · 50 Edit permissions for links and actions · 57 Packaging and installing with different permission models · 65 Classification-based access controls (CBAC) · 76 › Marketplace and file classifications · 86 Previous permission models
- palantir/docs/foundry/object-permissioning/overview.md · Documentation | Object permissioning > Overview · copied 2026-11-28 · 25 lines
  - 15 Ontology resources · 21 Objects and links
