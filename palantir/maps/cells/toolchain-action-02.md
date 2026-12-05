Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/concepts.json, palantir/index/decisions.jsonl and palantir/index/routes.jsonl; do not edit it by hand.

# Toolchain: action (`toolchain-action`) (part 2 of 2)

How a change reaches the Ontology and its consumers: change management with branches and review, delivery of a release, and MCP through which agents call the Ontology's actions and functions.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the docs passage that decides it; also: a passage that adds to it; said: what a talk said (a talk, never documentation), the latest first. Read only those lines; cite `path:a-b`.

Part 2 of 2, listed in palantir/maps/cells/toolchain-action.md; previous palantir/maps/cells/toolchain-action-01.md.

## `toolchain-action.storage-migration`: Must an object type still on the old object storage be migrated, and by when?

- decides: palantir/docs/foundry/object-backend/object-storage-v2-breaking-changes.md:20-20 · docs copy, copied 2026-11-28 · § Permanent breaking changes
- decides: palantir/docs/foundry/object-backend/object-storage-v2-breaking-changes.md:24-24 · docs copy, copied 2026-11-28 · § Actions and edits
- decides: palantir/docs/foundry/object-backend/object-storage-v2-breaking-changes.md:56-60 · docs copy, copied 2026-11-28 · § Temporary breaking changes
- decides: palantir/docs/foundry/object-backend/osv1-osv2-migration.md:13-15 · docs copy, copied 2026-11-28 · § Migrate from Object Storage v1 (Phonograph) to Object Storage v2
- decides: palantir/docs/foundry/object-backend/overview.md:84-86 · docs copy · § Object Storage v1 (Phonograph) architecture \[Planned deprecation]
- decides: palantir/docs/foundry/object-databases/object-storage-v1.md:11-13 · docs copy, copied 2026-11-28 · § Object Storage v1 (Phonograph) \[Planned deprecation]
- also: palantir/docs/foundry/object-backend/object-storage-v2-breaking-changes.md:16-16 · docs copy, copied 2026-11-28 · § Breaking changes between Object Storage v1 and Object Storage v2
- also: palantir/docs/foundry/object-backend/object-storage-v2-breaking-changes.md:51-52 · docs copy, copied 2026-11-28 · § Object Set Service (OSS) changes
- also: palantir/docs/foundry/object-backend/osv1-osv2-migration.md:17-17 · docs copy, copied 2026-11-28 · § Migrate from Object Storage v1 (Phonograph) to Object Storage v2

## `toolchain-action.storage-migration-plan`: What must be settled before an object type moves to the new object storage, and what can still be rolled back once it runs?

- decides: palantir/docs/foundry/object-backend/osv1-osv2-migration.md:23-23 · docs copy, copied 2026-11-28 · § Migration behavior
- decides: palantir/docs/foundry/object-backend/osv1-osv2-migration.md:25-25 · docs copy, copied 2026-11-28 · § Migration behavior
- decides: palantir/docs/foundry/object-backend/osv1-osv2-migration.md:26-26 · docs copy, copied 2026-11-28 · § Migration behavior
- decides: palantir/docs/foundry/object-backend/osv1-osv2-migration.md:47-47 · docs copy, copied 2026-11-28 · § Non-blocking incompatible usage
- decides: palantir/docs/foundry/object-backend/osv1-osv2-migration.md:51-51 · docs copy, copied 2026-11-28 · § Non-blocking incompatible usage
- decides: palantir/docs/foundry/object-backend/osv1-osv2-migration.md:55-59 · docs copy, copied 2026-11-28 · § Blocking incompatible usage
- decides: palantir/docs/foundry/object-backend/osv1-osv2-migration.md:91-91 · docs copy, copied 2026-11-28 · § Soak period
- decides: palantir/docs/foundry/object-backend/osv1-osv2-migration.md:93-95 · docs copy, copied 2026-11-28 · § Soak period
- decides: palantir/docs/foundry/object-backend/osv1-osv2-migration.md:107-111 · docs copy, copied 2026-11-28 · § Migrating a writeback dataset
- decides: palantir/docs/foundry/object-backend/osv1-osv2-migration.md:129-129 · docs copy, copied 2026-11-28 · § Bulk migrations
- also: palantir/docs/foundry/object-backend/osv1-osv2-migration.md:30-37 · docs copy, copied 2026-11-28 · § Migration behavior
- also: palantir/docs/foundry/object-backend/osv1-osv2-migration.md:79-81 · docs copy, copied 2026-11-28 · § Transition windows
- also: palantir/docs/foundry/object-backend/osv1-osv2-migration.md:97-99 · docs copy, copied 2026-11-28 · § Soak period

## `toolchain-action.type-cleanup`: How should an object type that is no longer used be retired: deprecated with a deadline, or deleted with its data?

- decides: palantir/docs/foundry/ontology-manager/cleanup.md:17-17 · docs copy, copied 2026-11-28 · § Ontology cleanup
- decides: palantir/docs/foundry/ontology-manager/cleanup.md:46-47 · docs copy, copied 2026-11-28 · § Cleaning up your Ontology
- decides: palantir/docs/foundry/ontology-manager/cleanup.md:47-47 · docs copy, copied 2026-11-28 · § Cleaning up your Ontology
- decides: palantir/docs/foundry/ontology-manager/cleanup.md:51-51 · docs copy, copied 2026-11-28 · § Cleaning up your Ontology
- also: palantir/docs/foundry/ontology-manager/cleanup.md:11-15 · docs copy, copied 2026-11-28 · § Ontology cleanup
- also: palantir/docs/foundry/ontology-manager/cleanup.md:49-51 · docs copy, copied 2026-11-28 · § Cleaning up your Ontology

## `toolchain-action.which-mcp`: Which MCP should an agent use: one that writes data through actions, or one that changes the types?

- decides: palantir/docs/foundry/ontology-mcp/overview.md:21-27 · docs copy, copied 2026-12-05 · § Ontology MCP vs. Palantir MCP
- decides: palantir/docs/foundry/palantir-mcp/overview.md:33-33 · docs copy, copied 2026-11-20 · § Ontology MCP for consumption
- also: palantir/docs/foundry/aip/aip-features.md:35-35 · docs copy, copied 2026-12-05 · § AIP application reference
- also: palantir/docs/foundry/developer-console/overview.md:111-113 · docs copy, copied 2026-11-20 · § MCP
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:603-605 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs
- also: palantir/docs/foundry/ontology-mcp/debugging-with-mcp-inspector.md:60-62 · docs copy, copied 2026-12-05 · § Limitations
- also: palantir/docs/foundry/ontology-mcp/example-mcp-workflows.md:20-22 · docs copy, copied 2026-11-20 · § Example use cases for Ontology MCP (OMCP)
- also: palantir/docs/foundry/ontology-mcp/overview.md:15-19 · docs copy, copied 2026-12-05 · § What is Ontology MCP?
- also: palantir/docs/foundry/ontology-mcp/sample-architecture.md:15-26 · docs copy, copied 2026-11-19 · § Agents consuming the ontology
- also: palantir/docs/foundry/palantir-mcp/available-tools.md:85-100 · docs copy, copied 2026-11-28 · § Ontology tools
- also: palantir/docs/foundry/palantir-mcp/overview.md:15-15 · docs copy, copied 2026-11-20 · § Palantir MCP
