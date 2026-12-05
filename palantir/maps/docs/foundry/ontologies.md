Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/ontologies

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/ontologies/branching-ontology.md · Documentation | Branching the ontology > Overview · copied 2026-11-28 · 196 lines
  - 15 Definitions · 21 Adding and modifying resources · 39 Resource protection · 74 Indexing object types on a branch · 78 › Media sets referenced by object types · 88 Rebasing and conflict resolution · 96 › Rebase a branch · 108 › Resolve merge conflicts · 132 › Finish rebase · 142 Merge requirements · 144 › Prepare your branch for review · 156 › Request a review · 168 › Review the proposal
  - 182 › Merge your branch · 190 Known limitations
- palantir/docs/foundry/ontologies/compute-usage.md · Documentation | Usage > Ontology indexing compute · copied 2026-11-28 · 81 lines
  - 13 Measuring compute usage from Ontology indexing · 19 Investigating usage from Ontology Indexing · 28 Drivers of usage for Ontology indexing · 43 Managing Ontology indexing compute · 53 Example indexing compute calculation
- palantir/docs/foundry/ontologies/indexing-on-branch.md · Documentation | Branching the ontology > Indexing on a branch · copied 2026-12-05 · 102 lines
  - 17 Indexing an object type · 30 Indexing a many-to-many link type · 42 Indexing resources modified by an action type · 50 Indexing modified resources from the save page · 58 Indexing status · 68 FAQ · 72 › Is it possible to modify an object type or link type on a branch without indexing it? · 76 › I accidentally indexed without importing edits. How do I re-index with edits?
  - 80 › If I import edits during initial indexing, do later edits from the main branch synchronize to my branch? · 84 › I have not modified an object type on a branch, but its status indicates it is indexed. Why? · 88 › If I submit user edits through actions on a branch, will those edits transfer to the main branch on merge? · 92 › Can I index a subset of data?
  - 96 › Why is the option to import user edits unavailable?
- palantir/docs/foundry/ontologies/ontologies-overview.md · Documentation | Ontologies > Overview · copied 2026-11-28 · 57 lines
  - 22 Relation with spaces · 26 Private vs. shared ontologies · 37 › When to use a private ontology · 45 › When to use a shared ontology
- palantir/docs/foundry/ontologies/ontology-branches-legacy.md · Documentation | Branching the ontology > Ontology branches [Legacy] (formerly ontology proposals) · copied 2026-11-28 · 101 lines
  - 19 Definitions · 25 Ontology branching workflow · 37 › 1. Create your branch · 53 › 2. Prepare your proposal for review · 61 › 3. Request a review · 73 › 4. Review the proposal · 87 › 5. Release the proposal
- palantir/docs/foundry/ontologies/ontology-migration.md · Documentation | Ontologies > Migrating between ontologies · copied 2026-11-28 · 51 lines
  - 13 Supported resources and limitations · 30 Before you begin · 36 Migrate selected resources
- palantir/docs/foundry/ontologies/oss-limitations.md · Object Set Service limitations · copy date not recorded · 140 lines
  - 18 Query execution strategies · 35 › OSS execution flow for Object Storage v2 · 48 › Execution strategy comparison · 56 Object set size limitations · 60 › Object Storage v1 (Phonograph) \[Planned deprecation] · 72 › Object Storage v2 · 84 Pagination and memory limits · 90 Understanding Search Around result sets · 101 Best practices for working within OSS limitations · 120 Related resources
  - 127 Table of Contents · 137 Page Navigation
- palantir/docs/foundry/ontologies/query-compute-usage.md · Documentation | Usage > Ontology query compute · copied 2026-11-28 · 160 lines
  - 15 Core concepts: Object types and object sets · 21 Core concept: Query types · 38 Investigating Foundry compute usage from Ontology queries · 63 Ontology Query Compute (2026) · 71 › Factor 1: Number of users and agents · 75 › Factor 2: Query type · 107 Measuring Foundry compute with Ontology object queries \[Legacy] · 118 › Measuring compute with Object Storage v1 \[Legacy]
  - 124 › Measuring compute with Object Storage v2 \[Legacy] · 148 Understanding drivers of Foundry compute usage with Ontology queries \[Legacy] · 155 Related resources
- palantir/docs/foundry/ontologies/review-ontology-proposals.md · Documentation | Branching the ontology > Review ontology proposals · copied 2026-11-28 · 76 lines
  - 17 Proposals tab · 29 Proposal view · 33 › Proposal overview page · 48 › Preview status · 54 › Review changes · 65 › Changelog · 71 Proposal permissions
- palantir/docs/foundry/ontologies/shared-ontologies.md · Documentation | Ontologies > Shared ontologies · copied 2026-11-28 · 17 lines
- palantir/docs/foundry/ontologies/volume-usage.md · Documentation | Usage > Ontology volume · copied 2026-11-28 · 42 lines
  - 13 Measuring Ontology volume · 21 Investigating Ontology volume usage · 27 Factors that drive Ontology volume · 38 Managing Ontology volume
