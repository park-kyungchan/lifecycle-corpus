Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/concepts.json, palantir/index/decisions.jsonl, palantir/index/routes.jsonl and palantir/index/conflicts.jsonl; do not edit it by hand.

# Engine: action (`engine-action`)

How the Engine applies a change: edits and their writeback beside the datasources, the execution of an action with its guarantees, and the action log that records each submission.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the docs passage that decides it; also: a passage that adds to it; said: what a talk said (a talk, never documentation), the latest first. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict: every value with its lines, date and class,
  which value is current and why; the conflicts of this cell close the map.

## `engine-action.action-limits`: Which limits bind one action: the size of a list parameter, the objects and object types edited, and the calls in a batch?

- decides: palantir/docs/foundry/action-types/scale-property-limits.md:11-11 · docs copy, copied 2026-11-28 · § Scale and property limits
- decides: palantir/docs/foundry/action-types/scale-property-limits.md:15-21 · docs copy, copied 2026-11-28 · § Configuration limits
- decides: palantir/docs/foundry/action-types/scale-property-limits.md:25-29 · docs copy, copied 2026-11-28 · § Edit limits
- decides: palantir/docs/foundry/action-types/scale-property-limits.md:33-33 · docs copy, copied 2026-11-28 · § Batch call limits
- decides: palantir/docs/foundry/action-types/scale-property-limits.md:35-37 · docs copy, copied 2026-11-28 · § Batch call limits

## `engine-action.atomicity`: Is one action applied all or nothing, and is a batch of actions atomic?

- decides: palantir/docs/foundry/action-types/consistency-guarantees.md:19-27 · docs copy, copied 2026-12-05 · § ACID guarantees
- decides: palantir/docs/foundry/action-types/function-actions-batched-execution.md:11-11 · docs copy, copied 2026-12-05 · § Batched execution
- decides: palantir/docs/foundry/ontology-sdk/java-osdk.md:998-1000 · docs copy, copied 2026-11-28 · § Apply batch action
- decides: palantir/docs/foundry/ontology-sdk/python-osdk.md:1141-1143 · docs copy, copied 2026-11-28 · § Apply batch action
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:1836-1836 · docs copy, copied 2026-11-20 · § Apply batch action
- said (latest): palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:144-148 · talk transcript, devcon5 · § [14:04-16:13] Transactions · confirmed by palantir/docs/foundry/action-types/consistency-guarantees.md
- said: palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:150-150 · talk transcript, devcon5 · § [14:04-16:13] Transactions · confirmed by palantir/docs/foundry/action-types/consistency-guarantees.md

## `engine-action.batched-function`: How is a function-backed action called when actions are applied in batches, and what must its function take?

- decides: palantir/docs/foundry/action-types/function-actions-batched-execution.md:11-11 · docs copy, copied 2026-12-05 · § Batched execution
- decides: palantir/docs/foundry/action-types/function-actions-batched-execution.md:15-20 · docs copy, copied 2026-12-05 · § Batched execution
- decides: palantir/docs/foundry/action-types/scale-property-limits.md:33-33 · docs copy, copied 2026-11-28 · § Batch call limits
- also: palantir/docs/foundry/action-types/function-actions-batched-execution.md:13-13 · docs copy, copied 2026-12-05 · § Batched execution

## `engine-action.conflict-avoidance`: How should a workflow keep actions that edit the same objects from failing on conflicts?

- decides: palantir/docs/foundry/action-types/debug-conflict-errors.md:72-72 · docs copy, copied 2026-12-05 · § Coordinate updates to the same objects
- decides: palantir/docs/foundry/action-types/debug-conflict-errors.md:94-94 · docs copy, copied 2026-12-05 · § Investigate conflict sources
- decides: palantir/docs/foundry/action-types/debug-conflict-errors.md:100-106 · docs copy, copied 2026-12-05 · § Run actions on the same object one at a time
- decides: palantir/docs/foundry/action-types/debug-conflict-errors.md:104-104 · docs copy, copied 2026-12-05 · § Run actions on the same object one at a time
- decides: palantir/docs/foundry/action-types/debug-conflict-errors.md:110-118 · docs copy, copied 2026-12-05 · § Combine actions that update the same object
- decides: palantir/docs/foundry/action-types/debug-conflict-errors.md:122-125 · docs copy, copied 2026-12-05 · § Avoid patterns that cause conflicts
- decides: palantir/docs/foundry/action-types/debug-conflict-errors.md:125-125 · docs copy, copied 2026-12-05 · § Avoid patterns that cause conflicts

## `engine-action.discard-edits`: Can a user's edit be undone or discarded once it is applied?

- decides: palantir/docs/foundry/object-edits/how-edits-applied.md:30-34 · docs copy · § How to discard/wipe/delete existing user edits

## `engine-action.edit-conflict`: When a datasource and users both change an object, which value wins?

- decides: palantir/docs/foundry/action-types/getting-started.md:94-99 · docs copy, copied 2026-11-28 · § Resolve conflicting user edits (actions) and datasource updates
- decides: palantir/docs/foundry/object-edits/how-edits-applied.md:88-96 · docs copy · § Resolve conflicting user edits and datasource updates
- decides: palantir/docs/foundry/object-edits/how-edits-applied.md:128-134 · docs copy · § Strategy 2: Apply most recent value
- decides: palantir/docs/foundry/object-edits/how-edits-applied.md:178-188 · docs copy · § Edit-only properties
- decides: palantir/docs/foundry/object-edits/how-edits-applied.md:192-209 · docs copy · § Only input datasource values considered
- also: palantir/docs/foundry/object-edits/how-edits-applied.md:100-124 · docs copy · § Strategy 1: Apply user edits (default)
- also: palantir/docs/foundry/object-edits/how-edits-applied.md:140-146 · docs copy · § Behavior
- also: palantir/docs/foundry/object-edits/how-edits-applied.md:152-174 · docs copy · § Behavior

## `engine-action.edit-history`: What does an object type's user edit history record, from when, and who may read it?

- decides: palantir/docs/foundry/action-types/debug-conflict-errors.md:96-96 · docs copy, copied 2026-12-05 · § Investigate conflict sources
- decides: palantir/docs/foundry/object-backend/object-storage-v2-breaking-changes.md:29-31 · docs copy, copied 2026-11-28 · § Edit history
- decides: palantir/docs/foundry/object-backend/object-storage-v2-breaking-changes.md:32-32 · docs copy, copied 2026-11-28 · § Edit history
- decides: palantir/docs/foundry/object-backend/osv1-osv2-migration.md:27-29 · docs copy, copied 2026-11-28 · § Migration behavior
- decides: palantir/docs/foundry/object-edits/user-edit-history.md:11-15 · docs copy, copied 2026-12-05 · § Enable user edit history
- decides: palantir/docs/foundry/object-edits/user-edit-history.md:17-19 · docs copy, copied 2026-12-05 · § Enable user edit history
- decides: palantir/docs/foundry/object-edits/user-edit-history.md:23-23 · docs copy, copied 2026-12-05 · § Edit history timestamps
- decides: palantir/docs/foundry/object-edits/user-edit-history.md:25-25 · docs copy, copied 2026-12-05 · § Edit history timestamps
- decides: palantir/docs/foundry/object-edits/user-edit-history.md:29-29 · docs copy, copied 2026-12-05 · § Common issues and notes
- decides: palantir/docs/foundry/object-edits/user-edit-history.md:30-30 · docs copy, copied 2026-12-05 · § Common issues and notes
- decides: palantir/docs/foundry/object-edits/user-edit-history.md:31-31 · docs copy, copied 2026-12-05 · § Common issues and notes
- decides: palantir/docs/foundry/object-edits/user-edit-history.md:32-32 · docs copy, copied 2026-12-05 · § Common issues and notes
- decides: palantir/docs/foundry/object-edits/user-edit-history.md:33-33 · docs copy, copied 2026-12-05 · § Common issues and notes
- decides: palantir/docs/foundry/object-edits/user-edit-history.md:37-39 · docs copy, copied 2026-12-05 · § Disable edit history

## `engine-action.editable`: What must an object type or link type have before users can edit it, and where are the users' edits stored?

- decides: palantir/docs/foundry/action-types/getting-started.md:33-33 · docs copy, copied 2026-11-28 · § Prerequisites
- decides: palantir/docs/foundry/action-types/permissions.md:41-41 · docs copy, copied 2026-11-28 · § Object edits permissions
- decides: palantir/docs/foundry/object-edits/materializations.md:32-32 · docs copy, copied 2026-11-28 · § Comparison of writeback datasets and materialized datasets
- decides: palantir/docs/foundry/object-edits/overview.md:17-19 · docs copy, copied 2026-11-28 · § Object edits and materializations
- decides: palantir/docs/foundry/object-indexing/funnel-streaming-pipelines.md:24-24 · docs copy, copied 2026-11-28 · § Current product limitations of streaming object types
- decides: palantir/docs/foundry/object-link-types/allow-editing.md:15-15 · docs copy, copied 2026-11-28 · § Editing data from Foundry object applications
- decides: palantir/docs/foundry/object-link-types/allow-editing.md:27-31 · docs copy, copied 2026-11-28 · § Set up the prerequisites
- decides: palantir/docs/foundry/object-link-types/allow-editing.md:37-41 · docs copy, copied 2026-11-28 · § Set up the prerequisites
- decides: palantir/docs/foundry/object-link-types/edit-object-type.md:17-17 · docs copy, copied 2026-11-28 · § Potential breaking changes
- also: palantir/docs/foundry/object-link-types/allow-editing.md:17-17 · docs copy, copied 2026-11-28 · § Editing data from Foundry object applications
- also: palantir/docs/foundry/object-link-types/metadata-typeclasses.md:30-32 · docs copy, copied 2026-11-28 · § Type classes
- also: palantir/docs/foundry/object-link-types/object-type-metadata.md:24-24 · docs copy, copied 2026-11-28 · § Metadata reference

## `engine-action.function-snapshot`: How must the function of a function-backed action take its snapshot under the action's isolation level?

- decides: palantir/docs/foundry/action-types/consistency-guarantees.md:85-89 · docs copy, copied 2026-12-05 · § Isolation levels
- decides: palantir/docs/foundry/functions/manage-functions.md:49-68 · docs copy, copied 2026-11-28 · § Consistent snapshots
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:598-602 · docs copy, copied 2026-11-20 · § Snapshots in functions and actions
- also: palantir/docs/foundry/ontology-sdk/python-osdk.md:484-490 · docs copy, copied 2026-11-28 · § Snapshots in functions and actions

## `engine-action.isolation`: Which isolation level should an action type use: snapshot, read committed or legacy?

- decides: palantir/docs/foundry/action-types/consistency-guarantees.md:71-81 · docs copy, copied 2026-12-05 · § Isolation levels
- decides: palantir/docs/foundry/action-types/consistency-guarantees.md:101-114 · docs copy, copied 2026-12-05 · § Legacy
- decides: palantir/docs/foundry/action-types/consistency-guarantees.md:148-171 · docs copy, copied 2026-12-05 · § Write skew
- decides: palantir/docs/foundry/action-types/consistency-guarantees.md:238-240 · docs copy, copied 2026-12-05 · § Choose an isolation level
- also: palantir/docs/foundry/action-types/consistency-guarantees.md:94-98 · docs copy, copied 2026-12-05 · § Isolation levels
- also: palantir/docs/foundry/action-types/consistency-guarantees.md:226-231 · docs copy, copied 2026-12-05 · § Review properties mapped through logic rules

## `engine-action.log-design`: What limits the design of an action log, and what must a function-backed action have to be logged?

- decides: palantir/docs/foundry/action-types/action-log.md:108-116 · docs copy, copied 2026-12-05 · § Limits and constraints
- decides: palantir/docs/foundry/action-types/action-log.md:118-120 · docs copy, copied 2026-12-05 · § Action log on function-backed action types
- also: palantir/docs/foundry/action-types/action-log.md:45-47 · docs copy, copied 2026-12-05 · § Where to configure the action log

## `engine-action.log-scope`: Which change question does the action log answer, and which edits does it not record?

- decides: palantir/docs/foundry/action-types/action-log.md:26-34 · docs copy, copied 2026-12-05 · § When to use the action log
- decides: palantir/docs/foundry/action-types/action-log.md:36-37 · docs copy, copied 2026-12-05 · § When to use the action log
- decides: palantir/docs/foundry/action-types/action-metrics.md:26-26 · docs copy, copied 2026-12-05 · § Action failure types
- decides: palantir/docs/foundry/object-edits/user-edit-history.md:18-18 · docs copy, copied 2026-12-05 · § Enable user edit history
- also: palantir/docs/foundry/action-types/action-log.md:14-18 · docs copy, copied 2026-12-05 · § Action log
- also: palantir/docs/foundry/action-types/action-log.md:53-55 · docs copy, copied 2026-12-05 · § Action log Ontology
- also: palantir/docs/foundry/action-types/action-log.md:63-72 · docs copy, copied 2026-12-05 · § Action log schema
- also: palantir/docs/foundry/action-types/action-log.md:74-88 · docs copy, copied 2026-12-05 · § Action log schema
- also: palantir/docs/foundry/action-types/action-log.md:96-102 · docs copy, copied 2026-12-05 · § Action log timestamps
- also: palantir/docs/foundry/object-backend/overview.md:66-66 · docs copy · § Actions
- also: palantir/docs/foundry/ontology-mcp/example-mcp-workflows.md:34-36 · docs copy, copied 2026-11-20 · § Example use cases for Ontology MCP (OMCP)

## `engine-action.materialization`: When should an object type's edited state be materialized to a dataset, how fresh is it, and what does it keep?

- decides: palantir/docs/foundry/object-backend/osv1-osv2-migration.md:105-105 · docs copy, copied 2026-11-28 · § Migrating a writeback dataset
- decides: palantir/docs/foundry/object-edits/materializations.md:11-11 · docs copy, copied 2026-11-28 · § Materializations
- decides: palantir/docs/foundry/object-edits/materializations.md:20-22 · docs copy, copied 2026-11-28 · § Use cases for materializations
- decides: palantir/docs/foundry/object-edits/materializations.md:26-26 · docs copy, copied 2026-11-28 · § Create a materialized dataset
- decides: palantir/docs/foundry/object-edits/materializations.md:34-34 · docs copy, copied 2026-11-28 · § Comparison of writeback datasets and materialized datasets
- decides: palantir/docs/foundry/object-edits/materializations.md:44-44 · docs copy, copied 2026-11-28 · § Build schedules in writeback and materialized datasets
- decides: palantir/docs/foundry/object-edits/materializations.md:45-45 · docs copy, copied 2026-11-28 · § Build schedules in writeback and materialized datasets
- decides: palantir/docs/foundry/object-edits/materializations.md:57-57 · docs copy, copied 2026-11-28 · § Retention of writeback and materialized datasets
- decides: palantir/docs/foundry/object-edits/materializations.md:64-64 · docs copy, copied 2026-11-28 · § Dataset schema in writeback and materialized datasets
- decides: palantir/docs/foundry/object-edits/materializations.md:66-68 · docs copy, copied 2026-11-28 · § Dataset schema in writeback and materialized datasets
- decides: palantir/docs/foundry/object-edits/materializations.md:78-78 · docs copy, copied 2026-11-28 · § Restricted view materialization options
- decides: palantir/docs/foundry/object-edits/materializations.md:146-149 · docs copy, copied 2026-11-28 · § Branching
- decides: palantir/docs/foundry/object-edits/materializations.md:151-151 · docs copy, copied 2026-11-28 · § Branching
- decides: palantir/docs/foundry/object-edits/materializations.md:157-159 · docs copy, copied 2026-11-28 · § `Catalog:TransactionDataDeleted` error when reading a materialized dataset
- decides: palantir/docs/foundry/object-indexing/faq.md:71-71 · docs copy, copied 2026-11-28 · § Are [materializations](/docs/foundry/object-edits/materializations/) supported for object types with stream datasources?
- also: palantir/docs/foundry/object-backend/object-storage-v2-breaking-changes.md:25-25 · docs copy, copied 2026-11-28 · § Actions and edits
- also: palantir/docs/foundry/object-edits/materializations.md:15-18 · docs copy, copied 2026-11-28 · § Use cases for materializations
- also: palantir/docs/foundry/ontologies/compute-usage.md:26-26 · docs copy, copied 2026-11-28 · § Investigating usage from Ontology Indexing

## `engine-action.read-after-write`: Will a read made right after an action see the action's edit?

- decides: palantir/docs/foundry/object-edits/how-edits-applied.md:26-26 · docs copy · § User edits on live data
- also: palantir/docs/foundry/action-types/overview.md:32-32 · docs copy, copied 2026-11-20 · § Action types
- also: palantir/docs/foundry/object-edits/how-edits-applied.md:22-22 · docs copy · § Edit objects via Actions
- also: palantir/docs/foundry/object-edits/how-edits-applied.md:79-84 · docs copy · § Persistent storage of user edits

## `engine-action.retry`: Which actions does the platform retry after a transient error, and which retry mode should an action type use?

- decides: palantir/docs/foundry/action-types/consistency-guarantees.md:188-198 · docs copy, copied 2026-12-05 · § Current staged writes behavior
- decides: palantir/docs/foundry/action-types/consistency-guarantees.md:200-210 · docs copy, copied 2026-12-05 · § Retry mode on transient errors
- decides: palantir/docs/foundry/action-types/debug-conflict-errors.md:56-62 · docs copy, copied 2026-12-05 · § Enable retries on the action type
- decides: palantir/docs/foundry/action-types/debug-conflict-errors.md:64-64 · docs copy, copied 2026-12-05 · § Enable retries on the action type
- decides: palantir/docs/foundry/action-types/debug-conflict-errors.md:68-68 · docs copy, copied 2026-12-05 · § Enable retries on the action type

## `engine-action.rule-order`: Which combinations of rules in one action are invalid, and does their order matter?

- decides: palantir/docs/foundry/action-types/explore-action-types.md:63-65 · docs copy, copied 2026-11-28 · § Create and delete objects
- decides: palantir/docs/foundry/action-types/rules.md:54-58 · docs copy, copied 2026-11-20 · § Invalid combinations

## `engine-action.snapshot-scope`: Which conflicts does snapshot isolation detect, and how is an invariant over data an action only reads protected?

- decides: palantir/docs/foundry/action-types/consistency-guarantees.md:118-125 · docs copy, copied 2026-12-05 · § Snapshot isolation
- decides: palantir/docs/foundry/action-types/consistency-guarantees.md:128-146 · docs copy, copied 2026-12-05 · § Snapshot isolation
- decides: palantir/docs/foundry/action-types/debug-conflict-errors.md:17-24 · docs copy, copied 2026-12-05 · § Another action edits the same object
- decides: palantir/docs/foundry/action-types/debug-conflict-errors.md:34-36 · docs copy, copied 2026-12-05 · § The backing datasource updates
- decides: palantir/docs/foundry/action-types/debug-conflict-errors.md:46-50 · docs copy, copied 2026-12-05 · § The object database performs maintenance
- decides: palantir/docs/foundry/object-edits/how-edits-applied.md:64-68 · docs copy · § Object Storage v2
- also: palantir/docs/foundry/action-types/consistency-guarantees.md:55-66 · docs copy, copied 2026-12-05 · § How conflict checks work
- also: palantir/docs/foundry/object-edits/how-edits-applied.md:48-48 · docs copy · § Entity version control between front-end consumers and the Actions server
- also: palantir/docs/foundry/object-edits/how-edits-applied.md:58-60 · docs copy · § Object Storage v1 (Phonograph) \[Planned deprecation]
- also: palantir/writing/blog/connecting-agents-to-decisions-277dee8ddb40.md:61-63 · publisher writing: blog, copied 2026-11-20 · § Connecting Agents to Decisions

## `engine-action.staged-commit`: When are a function's staged edits visible, committed or discarded, nested calls included?

- decides: palantir/docs/foundry/functions/python-staged-writes.md:35-37 · docs copy, copied 2026-11-28 · § Atomic execution
- decides: palantir/docs/foundry/functions/python-staged-writes.md:191-199 · docs copy, copied 2026-11-28 · § Call other functions from a staged-write function
- decides: palantir/docs/foundry/functions/python-staged-writes.md:225-231 · docs copy, copied 2026-11-28 · § Execution lifecycle
- decides: palantir/docs/foundry/functions/typescript-v2-staged-writes.md:37-37 · docs copy, copied 2026-11-20 · § Read-after-write guarantee
- decides: palantir/docs/foundry/functions/typescript-v2-staged-writes.md:47-47 · docs copy, copied 2026-11-20 · § Atomic execution
- decides: palantir/docs/foundry/functions/typescript-v2-staged-writes.md:406-412 · docs copy, copied 2026-11-20 · § Object properties
- decides: palantir/docs/foundry/functions/typescript-v2-staged-writes.md:486-490 · docs copy, copied 2026-11-20 · § Object properties
- decides: palantir/docs/foundry/logic/staged-writes.md:37-39 · docs copy, copied 2026-11-20 · § Ontology edits in nested function and action calls
- also: palantir/docs/foundry/action-types/consistency-guarantees.md:47-52 · docs copy, copied 2026-12-05 · § Write modes
- also: palantir/docs/foundry/action-types/consistency-guarantees.md:177-189 · docs copy, copied 2026-12-05 · § Current staged writes behavior
- also: palantir/docs/foundry/functions/typescript-v2-staged-writes.md:23-26 · docs copy, copied 2026-11-20 · § Staged writes [Beta]
- also: palantir/docs/foundry/functions/typescript-v2-staged-writes.md:41-43 · docs copy, copied 2026-11-20 · § No requirement to return edits at the end of the function
- also: palantir/docs/foundry/logic/staged-writes.md:19-24 · docs copy, copied 2026-11-20 · § Staged writes in AIP Logic

## `engine-action.writeback-webhook`: What does a writeback webhook guarantee when the external call or a later rule fails?

- decides: palantir/docs/foundry/action-types/webhooks.md:35-43 · docs copy, copied 2026-11-20 · § Writeback webhooks
- also: palantir/docs/foundry/functions/webhooks.md:275-275 · docs copy, copied 2026-11-28 · § Best practices

## `engine-action.written`: Which properties does an action count as written, and can a rule overwrite another user's edit?

- decides: palantir/docs/foundry/action-types/consistency-guarantees.md:34-43 · docs copy, copied 2026-12-05 · § What counts as a write to a property
- decides: palantir/docs/foundry/action-types/consistency-guarantees.md:214-222 · docs copy, copied 2026-12-05 · § Retry mode on transient errors
