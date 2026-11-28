Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/concepts.json, palantir/index/decisions.jsonl and palantir/index/routes.jsonl; do not edit it by hand.

# Palantir: decisions by the order of use

One row a decision: the passages that decide it, those that add to it, and what Palantir most recently said of it in a talk. Read only the lines a route names.

## Why the Ontology (`why`)

What the Ontology is and why it exists: it represents the decisions of an enterprise as data, logic, action and security, it is a Language, an Engine and a Toolchain rather than a semantic layer, and it gives humans and agents one representation to work on in a closed loop that keeps the lineage of each decision.

| Decision | Decides | Also | Latest said |
| --- | --- | --- | --- |
| `why.decisions`: What does the Ontology represent, and which components make up a decision in it? | palantir/docs/foundry/architecture-center/ontology-system.md:25-25; palantir/docs/foundry/ontology/why-ontology.md:17-17; palantir/docs/foundry/ontology/why-ontology.md:22-31 |  |  |
| `why.semantic-layer`: Is the Ontology a semantic layer over data, or a system of many components? | palantir/docs/foundry/architecture-center/ontology-system.md:57-59 |  |  |

## Language: data (`language-data`)

How the Ontology names what exists: object types, their properties, the link types between them and the interfaces that several object types share.

| Decision | Decides | Also | Latest said |
| --- | --- | --- | --- |
| `language-data.derived-cost`: When does a derived property cost too much at query time, and how is it loaded? | palantir/docs/foundry/ontology-sdk/typescript-osdk.md:340-357; palantir/docs/foundry/ontology/ontology-structural-guidance.md:64-69 |  |  |
| `language-data.derived-limits`: What can a derived property not be or do: a key, required, edited, nested, or more than three link traversals? | palantir/docs/foundry/ontology/derived-properties.md:17-23; palantir/docs/foundry/ontology/derived-properties.md:54-54; palantir/docs/foundry/ontology/derived-properties.md:104-112; palantir/docs/foundry/ontology/derived-properties.md:114-123 |  |  |
| `language-data.derived-or-stored`: Should a value be stored on the object by a pipeline or derived at query time from properties and links? | palantir/docs/foundry/ontology/derived-properties.md:13-15; palantir/docs/foundry/ontology/ontology-structural-guidance.md:28-33 |  |  |
| `language-data.derived-where`: Should a derived property be defined once in the Ontology or at run time by each consumer? | palantir/docs/foundry/ontology/derived-properties.md:25-47 |  |  |
| `language-data.entity-history`: Should an entity's history live on its object type or in a linked object type of its own? | palantir/docs/foundry/ontology/ontology-anti-patterns.md:438-452; palantir/docs/foundry/ontology/ontology-anti-patterns.md:463-496 |  |  |
| `language-data.interface`: What is an interface, and how does it differ from an object type? | palantir/docs/foundry/interfaces/interface-overview.md:32-34; palantir/docs/foundry/ontology/core-concepts.md:83-83 |  |  |
| `language-data.interface-design`: What should an interface capture, and should a shared shape be an interface rather than a type hierarchy? | palantir/docs/foundry/interfaces/interface-overview.md:24-24; palantir/docs/foundry/ontology/ontology-best-practices.md:229-236; palantir/docs/foundry/ontology/ontology-best-practices.md:265-279; palantir/docs/foundry/ontology/ontology-structural-guidance.md:140-142 |  |  |
| `language-data.interface-unsupported`: Should an interface be defined where a tool does not yet support interfaces? | palantir/docs/foundry/ontology/ontology-structural-guidance.md:184-199 |  |  |
| `language-data.link-backing`: Should a link be direct, or backed by an object that holds the relationship's own properties? | palantir/docs/foundry/ontology/ontology-structural-guidance.md:204-219; palantir/docs/foundry/ontology/ontology-structural-guidance.md:244-255 |  |  |
| `language-data.link-type`: What is a link type, and which cardinalities can a link between two object types have? | palantir/docs/foundry/ontology/core-concepts.md:59-59 |  |  |
| `language-data.object-type`: What does an object type model, and how do an object type, an object and an object set differ? | palantir/docs/foundry/ontology/core-concepts.md:41-41 |  |  |
| `language-data.property`: What is a property of an object type, and when should one property be shared by several object types? | palantir/docs/foundry/ontology/core-concepts.md:47-47; palantir/docs/foundry/ontology/core-concepts.md:53-53 |  |  |
| `language-data.struct`: When should related fields be one struct property rather than several flat properties? | palantir/docs/foundry/ontology/ontology-structural-guidance.md:81-91 |  |  |

## Language: logic (`language-logic`)

How the Ontology states the reasoning behind a decision: functions, models bound to the Ontology, and scenarios that test a decision before it is made.

| Decision | Decides | Also | Latest said |
| --- | --- | --- | --- |
| `language-logic.function`: What is a function on the Ontology: its inputs, its output, and the objects and edits it may return? | palantir/docs/foundry/ontology/core-concepts.md:77-77 |  |  |
| `language-logic.function-on-scenario`: Does a function read and edit a scenario as it does the main Ontology? | palantir/docs/foundry/ontology/overview-ontology-scenario.md:51-54 |  |  |
| `language-logic.llm-function-edits`: How may an LLM function edit the Ontology: staged writes applied by an action type, or legacy mode? | palantir/docs/foundry/logic/core-concepts.md:18-20; palantir/docs/foundry/logic/staged-writes.md:43-49; palantir/docs/foundry/logic/staged-writes.md:60-66 |  |  |
| `language-logic.scenario`: What is a scenario for, and is it a way to version the Ontology's data? | palantir/docs/foundry/ontology/overview-ontology-scenario.md:17-17; palantir/docs/foundry/ontology/overview-ontology-scenario.md:22-29 |  |  |
| `language-logic.scenario-lifetime`: How long does a scenario live, how is it rebased onto main, and what limits its merge? | palantir/docs/foundry/ontology/overview-ontology-scenario.md:31-39; palantir/docs/foundry/ontology/overview-ontology-scenario.md:56-63 |  |  |
| `language-logic.staged-write`: How is a function that writes to the Ontology declared, and what must it give to create an object? | palantir/docs/foundry/functions/typescript-v2-staged-writes.md:51-56; palantir/docs/foundry/functions/typescript-v2-staged-writes.md:94-94 |  |  |
| `language-logic.staged-write-interface`: Can a function that writes edit objects through an interface? | palantir/docs/foundry/functions/typescript-v2-staged-writes.md:231-231 |  |  |

## Language: action (`language-action`)

How the Ontology states what may change: action types with their rules and submission criteria, and automations that start them from conditions on objects or time.

| Decision | Decides | Also | Latest said |
| --- | --- | --- | --- |
| `language-action.action-scope`: How broad should an action type be: one business operation, or one edit of one property? | palantir/docs/foundry/ontology/ontology-anti-patterns.md:363-363; palantir/docs/foundry/ontology/ontology-anti-patterns.md:372-377; palantir/docs/foundry/ontology/ontology-anti-patterns.md:391-431 |  |  |
| `language-action.action-type`: What is an action type, and what does one submission of an action change? | palantir/docs/foundry/action-types/overview.md:15-17; palantir/docs/foundry/ontology/core-concepts.md:65-65; palantir/docs/foundry/ontology/why-ontology.md:57-61 |  |  |
| `language-action.automation-llm-edit`: How does an automation run an LLM function that edits objects? | palantir/docs/foundry/logic/aip-logic-integration-automate.md:17-20; palantir/docs/foundry/logic/staged-writes.md:53-55 |  |  |
| `language-action.function-backed-limits`: Do the limits of an action type bind an action backed by a function? | palantir/docs/foundry/action-types/function-actions-overview.md:25-25 |  |  |
| `language-action.link-edit`: How does an action or a function create or delete a link of each cardinality? | palantir/docs/foundry/action-types/rules.md:22-22; palantir/docs/foundry/functions/typescript-v2-staged-writes.md:261-299 |  |  |
| `language-action.revert`: Can an applied action be reverted, for how long, and when does a revert fail? | palantir/docs/foundry/action-types/action-reverts.md:15-19; palantir/docs/foundry/action-types/action-reverts.md:40-40; palantir/docs/foundry/action-types/action-reverts.md:55-60 |  |  |
| `language-action.rules`: Which rules may one action type combine, and what does each object rule require? | palantir/docs/foundry/action-types/rules.md:24-29; palantir/docs/foundry/action-types/rules.md:30-30 |  |  |
| `language-action.scenario-only`: How can an action be allowed in a scenario but refused on the main Ontology? | palantir/docs/foundry/ontology/overview-ontology-scenario.md:46-49 |  |  |
| `language-action.submission-criteria`: What may an action's submission criteria check, and how do they relate to the permission to edit? | palantir/docs/foundry/action-types/submission-criteria.md:15-17; palantir/docs/foundry/action-types/submission-criteria.md:23-25; palantir/docs/foundry/action-types/submission-criteria.md:77-77 |  |  |
| `language-action.webhook`: Should an action's call to an external system be a writeback webhook or a side effect, and what does it pass? | palantir/docs/foundry/action-types/webhooks.md:19-33; palantir/docs/foundry/action-types/webhooks.md:45-51; palantir/docs/foundry/action-types/webhooks.md:56-64 |  |  |

## Language: security (`language-security`)

How the Ontology states who may see and change what: permissions, markings and the security policies of objects and properties.

| Decision | Decides | Also | Latest said |
| --- | --- | --- | --- |
| `language-security.action-permission`: Who may run an action, and what else must the user be granted to run it? | palantir/docs/foundry/action-types/action-log.md:59-59; palantir/docs/foundry/platform-overview/overview.md:105-105 |  |  |
| `language-security.design`: How should an Ontology's security be designed, and should object types be split to enforce it? | palantir/docs/foundry/ontology/ontology-structural-guidance.md:301-313; palantir/docs/foundry/ontology/ontology-structural-guidance.md:343-358 |  |  |
| `language-security.not-membership`: May a submission criterion or a granular policy test that a user is not in a group, marking or organization? | palantir/docs/foundry/action-types/submission-criteria.md:44-44; palantir/docs/foundry/object-permissioning/object-security-policies.md:51-53 |  |  |
| `language-security.object-policies`: How do object and property security policies decide whether a user sees an object and each property? | palantir/docs/foundry/object-permissioning/object-security-policies.md:11-15; palantir/docs/foundry/object-permissioning/object-security-policies.md:23-35 |  |  |
| `language-security.policies-or-views`: Should row-level access be an object security policy or a restricted view? | palantir/docs/foundry/object-permissioning/object-security-policies.md:151-157 |  |  |
| `language-security.policy-limits`: Who may author a security policy, and what limits a property or granular policy? | palantir/docs/foundry/object-permissioning/object-security-policies.md:67-69; palantir/docs/foundry/object-permissioning/object-security-policies.md:78-84; palantir/docs/foundry/object-permissioning/object-security-policies.md:94-98 |  |  |
| `language-security.roles`: What is the Ontology's permission model, and on which resources are roles granted? | palantir/docs/foundry/ontology/core-concepts.md:71-71 |  |  |

## Engine: data (`engine-data`)

How the Engine holds and serves the objects: storage and indexing, query at scale, and subscriptions to changes in real time.

| Decision | Decides | Also | Latest said |
| --- | --- | --- | --- |
| `engine-data.aggregation`: What can an aggregation compute and group by, and how many results does it return? | palantir/docs/foundry/ontology-sdk/typescript-osdk.md:1201-1201; palantir/docs/foundry/ontology-sdk/typescript-osdk.md:1207-1216; palantir/docs/foundry/ontology-sdk/typescript-osdk.md:1260-1266; palantir/docs/foundry/ontology-sdk/typescript-osdk.md:1569-1571; palantir/docs/foundry/ontology-sdk/typescript-osdk.md:1648-1648 |  |  |
| `engine-data.fast-filter`: Which filters and sorts stay on the indexed path, and how is a model that hits the query limits restructured? | palantir/docs/foundry/ontologies/oss-limitations.md:105-107; palantir/docs/foundry/ontologies/oss-limitations.md:109-115; palantir/docs/foundry/ontology/derived-properties.md:91-95 |  |  |
| `engine-data.paging`: How should a client page through a large object set, and is a read over several pages consistent? | palantir/docs/foundry/ontologies/oss-limitations.md:86-88; palantir/docs/foundry/ontology-sdk/typescript-osdk.md:84-88; palantir/docs/foundry/ontology-sdk/typescript-osdk.md:164-173; palantir/docs/foundry/ontology-sdk/typescript-osdk.md:537-544 |  |  |
| `engine-data.primary-key-duplicates`: How are duplicate primary keys and deleted rows treated when objects are indexed incrementally? | palantir/docs/foundry/object-indexing/funnel-batch-pipelines.md:83-93; palantir/docs/foundry/object-indexing/funnel-batch-pipelines.md:106-115; palantir/docs/foundry/object-indexing/funnel-batch-pipelines.md:119-123 |  |  |
| `engine-data.query-thresholds`: How many objects can one query load or search around before it slows, times out or fails? | palantir/docs/foundry/ontologies/oss-limitations.md:41-46; palantir/docs/foundry/ontologies/oss-limitations.md:65-70; palantir/docs/foundry/ontologies/oss-limitations.md:76-79; palantir/docs/foundry/ontologies/oss-limitations.md:81-82 |  |  |
| `engine-data.sort-order`: How are string values ordered when a query sorts by a property? | palantir/docs/foundry/ontology-sdk/typescript-osdk.md:460-460 |  |  |
| `engine-data.storage-limits`: What limits does the object store set on objects edited per action and properties per object type? | palantir/docs/foundry/object-backend/overview.md:102-113 |  |  |
| `engine-data.subscription`: Which object sets can an application subscribe to, and what must it do when the stream falls out of date? | palantir/docs/foundry/ontology-sdk/typescript-subscriptions.md:39-39; palantir/docs/foundry/ontology-sdk/typescript-subscriptions.md:153-161; palantir/docs/foundry/ontology-sdk/websocket-subscriptions.md:313-315; palantir/docs/foundry/ontology-sdk/websocket-subscriptions.md:385-389 |  |  |
| `engine-data.vector-search`: How many neighbours can a nearest-neighbour query over a vector property return? | palantir/docs/foundry/ontology-sdk/typescript-osdk.md:1173-1179 |  |  |

## Engine: logic (`engine-logic`)

How the Engine runs the Language's logic: the execution of functions and models where the decision is made, embedded and at the edge included.

No decision yet.

## Engine: action (`engine-action`)

How the Engine applies a change: edits and their writeback beside the datasources, the execution of an action with its guarantees, and the action log that records each submission.

| Decision | Decides | Also | Latest said |
| --- | --- | --- | --- |
| `engine-action.atomicity`: Is one action applied all or nothing, and is a batch of actions atomic? | palantir/docs/foundry/action-types/consistency-guarantees.md:20-28; palantir/docs/foundry/ontology-sdk/typescript-osdk.md:1836-1836 |  |  |
| `engine-action.discard-edits`: Can a user's edit be undone or discarded once it is applied? | palantir/docs/foundry/object-edits/how-edits-applied.md:30-34 |  |  |
| `engine-action.edit-conflict`: When a datasource and users both change an object, which value wins? | palantir/docs/foundry/object-edits/how-edits-applied.md:88-96; palantir/docs/foundry/object-edits/how-edits-applied.md:128-134; palantir/docs/foundry/object-edits/how-edits-applied.md:178-188; palantir/docs/foundry/object-edits/how-edits-applied.md:192-209 |  |  |
| `engine-action.function-snapshot`: How must the function of a function-backed action take its snapshot under the action's isolation level? | palantir/docs/foundry/action-types/consistency-guarantees.md:85-89; palantir/docs/foundry/ontology-sdk/typescript-osdk.md:598-602 |  |  |
| `engine-action.isolation`: Which isolation level should an action type use: snapshot, read committed or legacy? | palantir/docs/foundry/action-types/consistency-guarantees.md:71-81; palantir/docs/foundry/action-types/consistency-guarantees.md:99-112; palantir/docs/foundry/action-types/consistency-guarantees.md:147-170; palantir/docs/foundry/action-types/consistency-guarantees.md:235-237 |  |  |
| `engine-action.log-design`: What limits the design of an action log, and what must a function-backed action have to be logged? | palantir/docs/foundry/action-types/action-log.md:108-116; palantir/docs/foundry/action-types/action-log.md:118-120 |  |  |
| `engine-action.log-scope`: Which change question does the action log answer, and which edits does it not record? | palantir/docs/foundry/action-types/action-log.md:26-34; palantir/docs/foundry/action-types/action-log.md:38-39 |  |  |
| `engine-action.read-after-write`: Will a read made right after an action see the action's edit? | palantir/docs/foundry/object-edits/how-edits-applied.md:26-26 |  |  |
| `engine-action.retry`: Which actions does the platform retry after a transient error, and which retry mode should an action type use? | palantir/docs/foundry/action-types/consistency-guarantees.md:188-198; palantir/docs/foundry/action-types/consistency-guarantees.md:200-210 |  |  |
| `engine-action.rule-order`: Which combinations of rules in one action are invalid, and does their order matter? | palantir/docs/foundry/action-types/rules.md:54-58 |  |  |
| `engine-action.snapshot-scope`: Which conflicts does snapshot isolation detect, and how is an invariant over data an action only reads protected? | palantir/docs/foundry/action-types/consistency-guarantees.md:118-125; palantir/docs/foundry/action-types/consistency-guarantees.md:127-145; palantir/docs/foundry/object-edits/how-edits-applied.md:64-68 |  |  |
| `engine-action.staged-commit`: When are a function's staged edits visible, committed or discarded, nested calls included? | palantir/docs/foundry/functions/typescript-v2-staged-writes.md:37-37; palantir/docs/foundry/functions/typescript-v2-staged-writes.md:47-47; palantir/docs/foundry/functions/typescript-v2-staged-writes.md:406-412; palantir/docs/foundry/functions/typescript-v2-staged-writes.md:486-490; palantir/docs/foundry/logic/staged-writes.md:37-39 |  |  |
| `engine-action.writeback-webhook`: What does a writeback webhook guarantee when the external call or a later rule fails? | palantir/docs/foundry/action-types/webhooks.md:35-43 |  |  |
| `engine-action.written`: Which properties does an action count as written, and can a rule overwrite another user's edit? | palantir/docs/foundry/action-types/consistency-guarantees.md:34-43; palantir/docs/foundry/action-types/consistency-guarantees.md:214-222 |  |  |

## Engine: security (`engine-security`)

How the Engine enforces the Language's security on every read and every write, for users, services and agents alike.

| Decision | Decides | Also | Latest said |
| --- | --- | --- | --- |
| `engine-security.downstream`: Does object security still protect data once it is read out: exports, SDK outputs, an LLM's writes? | palantir/docs/foundry/logic/overview.md:27-31; palantir/docs/foundry/object-permissioning/object-security-policies.md:17-19; palantir/docs/foundry/ontology-sdk/overview.md:32-33 |  |  |
| `engine-security.llm-function-identity`: Under whose permissions does an LLM function run: the running user's or its project's? | palantir/docs/foundry/logic/core-concepts.md:50-50 |  |  |
| `engine-security.materialization`: How do security policies hold when an object type's data is materialized to a dataset? | palantir/docs/foundry/object-permissioning/object-security-policies.md:118-134 |  |  |
| `engine-security.runtime`: Is security checked at run time on every read, tool call and agent action, derived values included? | palantir/docs/foundry/ontology/derived-properties.md:71-77; palantir/docs/foundry/ontology/why-ontology.md:67-79 |  |  |

## Toolchain: data (`toolchain-data`)

How a developer reaches the objects from code: the Ontology SDK generated from the schema, and the Ontology kept as code in a repository.

| Decision | Decides | Also | Latest said |
| --- | --- | --- | --- |
| `toolchain-data.application-limit`: How many data resources may one application of the SDK reach? | palantir/docs/foundry/developer-console/overview.md:117-120 |  |  |
| `toolchain-data.property-load`: Which properties does an SDK read return by default, and how are wide or derived properties kept out of a load? | palantir/docs/foundry/ontology-sdk/typescript-osdk.md:275-275; palantir/docs/foundry/ontology-sdk/typescript-osdk.md:292-294 |  |  |
| `toolchain-data.schema-as-code`: Where is a type defined as code changed, and how are existing types brought into the repository? | palantir/docs/foundry/superrepo/core-concepts.md:33-33; palantir/docs/foundry/superrepo/core-concepts.md:45-45 |  |  |
| `toolchain-data.schema-mismatch`: What happens when the schema in the repository differs from the live Ontology? | palantir/docs/foundry/announcements/2026-11-ontology-excerpt.md:71-75 |  |  |

## Toolchain: logic (`toolchain-logic`)

How a developer knows that the logic works: testing and evaluation suites, and the observability of each execution.

| Decision | Decides | Also | Latest said |
| --- | --- | --- | --- |
| `toolchain-logic.eval-edits`: How is a function that edits the Ontology evaluated without changing the real Ontology? | palantir/docs/foundry/aip-evals/ontology-edits.md:15-15; palantir/docs/foundry/aip-evals/ontology-edits.md:20-22 |  |  |
| `toolchain-logic.eval-verdict`: How does an evaluation suite decide pass or fail, and what must a custom evaluator return? | palantir/docs/foundry/aip-evals/create-suite.md:96-101; palantir/docs/foundry/aip-evals/create-suite.md:131-131 |  |  |
| `toolchain-logic.staged-write-preview`: Where can a function that writes to the Ontology be previewed before it is published? | palantir/docs/foundry/functions/typescript-v2-staged-writes.md:19-19 |  |  |

## Toolchain: action (`toolchain-action`)

How a change reaches the Ontology and its consumers: change management with branches and review, delivery of a release, and MCP through which agents call the Ontology's actions and functions.

| Decision | Decides | Also | Latest said |
| --- | --- | --- | --- |
| `toolchain-action.branch-lifetime`: When is a branch's Ontology data de-indexed and deleted? | palantir/docs/foundry/global-branching/core-concepts.md:135-148 |  |  |
| `toolchain-action.branch-scope`: What does a change on a branch affect on main, and are edits made by actions on a branch ever merged? | palantir/docs/foundry/announcements/2026-11-ontology-excerpt.md:87-93; palantir/docs/foundry/global-branching/core-concepts.md:45-45; palantir/docs/foundry/global-branching/core-concepts.md:57-65 |  |  |
| `toolchain-action.manual-change`: What must be done before a managed deployment is changed by hand? | palantir/docs/apollo/core/plans-and-constraints.md:178-179 |  |  |
| `toolchain-action.platform-agent-branch`: What does an agent that edits the Ontology's types need, and should it work on a branch? | palantir/docs/foundry/ai-fde/overview.md:20-20 |  |  |
| `toolchain-action.proposal-merge`: Who may propose a branch's merge, what must pass before it, and what blocks it? | palantir/docs/foundry/global-branching/core-concepts.md:67-81; palantir/docs/foundry/global-branching/core-concepts.md:83-91; palantir/docs/foundry/global-branching/core-concepts.md:93-101; palantir/docs/foundry/global-branching/core-concepts.md:103-113 |  |  |
| `toolchain-action.release-dependencies`: How are version dependencies between released products declared and enforced? | palantir/docs/apollo/core/plans-and-constraints.md:142-162 |  |  |
| `toolchain-action.schema-change-reindex`: What happens to live objects when an object type's schema changes? | palantir/docs/foundry/object-indexing/funnel-batch-pipelines.md:65-69 |  |  |
| `toolchain-action.staged-writes-version`: Does switching a function to staged writes publish a new major version, and how are its automations moved? | palantir/docs/foundry/logic/aip-logic-integration-automate.md:87-97; palantir/docs/foundry/logic/staged-writes.md:68-73; palantir/docs/foundry/logic/staged-writes.md:105-116 |  |  |
| `toolchain-action.storage-migration`: Must an object type still on the old object storage be migrated, and by when? | palantir/docs/foundry/object-backend/overview.md:84-86 |  |  |
| `toolchain-action.which-mcp`: Which MCP should an agent use: one that writes data through actions, or one that changes the types? | palantir/docs/foundry/ontology-mcp/overview.md:21-27; palantir/docs/foundry/palantir-mcp/overview.md:33-33 |  |  |

## Toolchain: security (`toolchain-security`)

Under which identity a tool works: the scoped tokens, service users, approvals and audit of the applications, SDKs and agents that reach the Ontology.

| Decision | Decides | Also | Latest said |
| --- | --- | --- | --- |
| `toolchain-security.agent-scope`: Under which identity and scope does an agent built on the Ontology reach its objects? | palantir/docs/foundry/agents/scoped-permissions.md:13-23; palantir/docs/foundry/architecture-center/ontology-system.md:49-51 |  |  |
| `toolchain-security.mcp-grants`: What must an MCP client be granted, and how is exposure limited before an external model is connected? | palantir/docs/foundry/ontology-mcp/authentication-and-authorization.md:28-30; palantir/docs/foundry/ontology-mcp/mcp-tools-and-agent-configuration.md:52-54; palantir/docs/foundry/ontology-mcp/overview.md:29-39 |  |  |
| `toolchain-security.oauth-or-application`: Should a tool reach the Ontology through an OAuth client or an application? | palantir/docs/foundry/developer-console/overview.md:41-41 |  |  |
| `toolchain-security.platform-agent-identity`: Does an agent that changes the platform get an identity of its own, or act within the user's permissions? | palantir/docs/foundry/ai-fde/overview.md:32-32; palantir/docs/foundry/ai-fde/security-and-governance.md:15-26 |  |  |
| `toolchain-security.session-access`: Who may open an agent's sessions, and how is access to a published agent granted? | palantir/docs/foundry/agent-manager/overview.md:36-38; palantir/docs/foundry/ai-fde/security-and-governance.md:46-48; palantir/docs/foundry/aip/agent-stack.md:78-82 |  |  |

## Method (`method`)

How to design an Ontology well: design principles, structural guidance, anti-patterns, validation on real questions, and field practice.

| Decision | Decides | Also | Latest said |
| --- | --- | --- | --- |
| `method.anti-patterns`: Which recurring anti-patterns should an Ontology design be checked against? | palantir/docs/foundry/ontology/ontology-anti-patterns.md:15-28 |  |  |
| `method.denormalization`: Should a fact be copied onto linked object types for convenience? | palantir/docs/foundry/ontology/ontology-structural-guidance.md:20-24; palantir/docs/foundry/ontology/ontology-structural-guidance.md:35-40; palantir/docs/foundry/ontology/ontology-structural-guidance.md:73-76 |  |  |
| `method.department-silos`: Should each department get its own version of an entity that several departments share? | palantir/docs/foundry/ontology/ontology-anti-patterns.md:139-139; palantir/docs/foundry/ontology/ontology-anti-patterns.md:161-192 |  |  |
| `method.god-object`: When does one object type hold several entities, and how is it split? | palantir/docs/foundry/ontology/ontology-anti-patterns.md:199-213; palantir/docs/foundry/ontology/ontology-anti-patterns.md:227-262 |  |  |
| `method.kitchen-sink`: Which columns of a source become properties, and which stay out of the object type? | palantir/docs/foundry/ontology/ontology-anti-patterns.md:82-82; palantir/docs/foundry/ontology/ontology-anti-patterns.md:108-132 |  |  |
| `method.model-reality`: How is a source dataset turned into object types that model the domain rather than its tables? | palantir/docs/foundry/ontology/ontology-best-practices.md:54-58; palantir/docs/foundry/ontology/ontology-best-practices.md:99-105 |  |  |
| `method.naming`: How should object types, properties and links be named, and how is naming kept consistent? | palantir/docs/foundry/ontology/ontology-anti-patterns.md:503-518; palantir/docs/foundry/ontology/ontology-anti-patterns.md:541-574; palantir/docs/foundry/ontology/ontology-structural-guidance.md:260-272; palantir/docs/foundry/ontology/ontology-structural-guidance.md:290-296 |  |  |
| `method.principles`: Which design principles apply, in which order of priority, and when may one be compromised? | palantir/docs/foundry/ontology/ontology-best-practices.md:20-34; palantir/docs/foundry/ontology/ontology-best-practices.md:36-48; palantir/docs/foundry/ontology/ontology-best-practices.md:284-295 |  |  |
| `method.rule-of-three`: When should duplicated object types or logic be refactored into a shared one? | palantir/docs/foundry/ontology/ontology-best-practices.md:111-120; palantir/docs/foundry/ontology/ontology-best-practices.md:157-162 |  |  |
| `method.stable-core`: May a core object type in production be changed, and how is it extended safely? | palantir/docs/foundry/ontology/ontology-best-practices.md:168-177; palantir/docs/foundry/ontology/ontology-best-practices.md:207-221 |  |  |
| `method.system-silos`: Should each source system get its own object type for the same real-world entity? | palantir/docs/foundry/ontology/ontology-anti-patterns.md:33-33; palantir/docs/foundry/ontology/ontology-anti-patterns.md:53-60; palantir/docs/foundry/ontology/ontology-best-practices.md:60-66 |  |  |
| `method.tool-fit`: Which mechanism fits which logic: an action, a pipeline, a function or an automation? | palantir/docs/foundry/ontology/ontology-anti-patterns.md:269-271; palantir/docs/foundry/ontology/ontology-anti-patterns.md:298-315; palantir/docs/foundry/ontology/ontology-anti-patterns.md:351-356 |  |  |
| `method.validation`: Is a structural review enough to validate an Ontology, and how is a task-based drill run? | palantir/docs/foundry/ontology/ontology-design-validation.md:15-19; palantir/docs/foundry/ontology/ontology-design-validation.md:68-76 |  |  |
| `method.validation-loop`: How do validation observations become Ontology changes, and how often is the Ontology validated? | palantir/docs/foundry/ontology/ontology-design-validation.md:87-100; palantir/docs/foundry/ontology/ontology-design-validation.md:214-220 |  |  |
| `method.validation-questions`: Where do the questions that validate an Ontology come from? | palantir/docs/foundry/ontology/ontology-design-validation.md:45-63 |  |  |

## Agents (`agents`)

How agents work on the Ontology: the agent stack, the tools and context an agent gets, collaboration with humans, and agents that develop on the platform itself.

| Decision | Decides | Also | Latest said |
| --- | --- | --- | --- |
| `agents.approval`: Which operations of an agent need a human's explicit approval? | palantir/docs/foundry/ai-fde/security-and-governance.md:33-41 |  |  |
| `agents.precomputed`: Do actions in an agent's pre-computed variables run when the prompt does not reference them? | palantir/docs/foundry/agent-builder/core-concepts.md:27-31 |  |  |
| `agents.preview`: Does testing an agent in preview change the Ontology's data? | palantir/docs/foundry/agent-builder/getting-started.md:70-70 |  |  |
| `agents.retrieval`: Does an agent's tool need semantic search, and how is a failed retrieval debugged? | palantir/docs/foundry/ontology/ontology-augmented-generation.md:15-17; palantir/docs/foundry/ontology/ontology-augmented-generation.md:42-53 |  |  |
| `agents.stage-for-review`: Should an automated change apply at once or be staged for a human's review, and what is decided first? | palantir/docs/foundry/automate/overview.md:30-30; palantir/docs/foundry/logic/aip-logic-integration-automate.md:32-32; palantir/docs/foundry/logic/aip-logic-integration-automate.md:79-81 |  |  |

## Silent decisions

The publisher decides none of these; each names the search that showed it.

None.
