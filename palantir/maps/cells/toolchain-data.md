Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/concepts.json, palantir/index/decisions.jsonl, palantir/index/routes.jsonl and palantir/index/conflicts.jsonl; do not edit it by hand.

# Toolchain: data (`toolchain-data`)

How a developer reaches the objects from code: the Ontology SDK generated from the schema, and the Ontology kept as code in a repository.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the docs passage that decides it; also: a passage that adds to it; said: what a talk said (a talk, never documentation), the latest first. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict: every value with its lines, date and class,
  which value is current and why; the conflicts of this cell close the map.

## `toolchain-data.application-limit`: How many data resources may one application of the SDK reach?

- decides: palantir/docs/foundry/developer-console/overview.md:117-120 · docs copy, copied 2026-11-20 · § MCP

## `toolchain-data.property-load`: Which properties does an SDK read return by default, and how are wide or derived properties kept out of a load?

- decides: palantir/docs/foundry/functions/types-reference.md:1073-1084 · docs copy, copied 2026-11-28 · § Properties loaded for object parameters
- decides: palantir/docs/foundry/ontology-sdk/java-osdk.md:148-148 · docs copy, copied 2026-11-28 · § Fetch options
- decides: palantir/docs/foundry/ontology-sdk/python-osdk.md:119-121 · docs copy, copied 2026-11-28 · § Access object RID
- decides: palantir/docs/foundry/ontology-sdk/python-osdk.md:268-270 · docs copy, copied 2026-11-28 · § Select properties
- decides: palantir/docs/foundry/ontology-sdk/python-osdk.md:284-284 · docs copy, copied 2026-11-28 · § Select properties
- decides: palantir/docs/foundry/ontology-sdk/python-osdk.md:324-324 · docs copy, copied 2026-11-28 · § Select ontology-defined derived properties
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk-migration.md:226-228 · docs copy, copied 2026-11-28 · § Access object RIDs
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:275-275 · docs copy, copied 2026-11-20 · § Select properties
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:292-294 · docs copy, copied 2026-11-20 · § Select properties
- also: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:363-367 · docs copy, copied 2026-11-20 · § Apply property modifiers
- also: palantir/docs/foundry/ontology/using-custom-models-to-create-a-semantic-search-workflow.md:346-346 · docs copy, copied 2026-12-05 · § functions-typescript/src/semanticSearch.ts

## `toolchain-data.schema-as-code`: Where is a type defined as code changed, and how are existing types brought into the repository?

- decides: palantir/docs/foundry/superrepo/core-concepts.md:33-33 · docs copy · § Ontology-as-code
- decides: palantir/docs/foundry/superrepo/core-concepts.md:45-45 · docs copy · § Importing
- decides: palantir/docs/foundry/superrepo/faq.md:21-23 · docs copy, copied 2026-11-28 · § Can I edit an object type in Ontology Manager if I created it in a SuperRepo?
- decides: palantir/docs/foundry/superrepo/overview.md:28-28 · docs copy, copied 2026-11-28 · § SuperRepo \[Beta]
- also: palantir/docs/foundry/announcements/2026-11.md:470-472 · docs copy, copied 2026-12-05 · § Preview SuperRepo applications with live Ontology data using remote preview
- also: palantir/docs/foundry/developer-console/overview.md:15-19 · docs copy, copied 2026-11-20 · § Developer Console
- also: palantir/docs/foundry/object-link-types/create-object-type.md:17-17 · docs copy, copied 2026-11-28 · § Create an object type
- also: palantir/docs/foundry/ontology-sdk/overview.md:43-43 · docs copy · § Getting started
- also: palantir/docs/foundry/superrepo/core-concepts.md:27-29 · docs copy · § Preview
- also: palantir/docs/foundry/superrepo/core-concepts.md:39-39 · docs copy · § OSDK
- also: palantir/docs/foundry/superrepo/core-concepts.md:55-76 · docs copy · § Foundry CLI
- also: palantir/docs/foundry/superrepo/faq.md:17-19 · docs copy, copied 2026-11-28 · § Can I migrate existing resources to a SuperRepo?
- also: palantir/docs/foundry/superrepo/tutorial-develop-with-a-superrepo.md:43-43 · docs copy, copied 2026-11-28 · § Import an existing object type
- also: palantir/docs/foundry/superrepo/tutorial-develop-with-a-superrepo.md:57-73 · docs copy, copied 2026-11-28 · § Expand the Ontology
- also: palantir/docs/foundry/superrepo/tutorial-develop-with-a-superrepo.md:129-138 · docs copy, copied 2026-11-28 · § Add a function
- said (latest): palantir/talks/devcon6/devcon6-01-sohHJ-RL7xc.md:67-69 · talk transcript, devcon6 · § [02:50-03:14] SuperRepo developer experience · confirmed by palantir/docs/foundry/superrepo/core-concepts.md
- said: palantir/talks/devcon5/devcon5-01-V_K0XM3_X94.md:90-90 · talk transcript, devcon5 · § [01:42-02:13] Developer experience in Foundry · confirmed by palantir/docs/foundry/superrepo/core-concepts.md
- said: palantir/talks/devcon5/devcon5-06-vckWTAbGly4.md:63-65 · talk transcript, devcon5 · § [02:32-05:09] Demo: the new Foundry CLI and super repo · confirmed by palantir/docs/foundry/superrepo/core-concepts.md
- said: palantir/talks/devcon6/devcon6-08-elzenOIEdtI.md:63-69 · talk transcript, devcon6 · § [03:55-05:55] What SuperRepo is · confirmed by palantir/docs/foundry/superrepo/core-concepts.md
- said: palantir/talks/devcon6/devcon6-08-elzenOIEdtI.md:85-89 · talk transcript, devcon6 · § [08:04-11:30] Demo: incident triage tool · confirmed by palantir/docs/foundry/superrepo/core-concepts.md

## `toolchain-data.schema-change-consumers`: How does a breaking schema change reach the code that consumes the Ontology before it is deployed?

- decides: palantir/docs/foundry/superrepo/advanced-workflows.md:107-107 · docs copy, copied 2026-12-05 · § Read Foundry data
- decides: palantir/docs/foundry/superrepo/tutorial-develop-with-a-superrepo.md:80-80 · docs copy, copied 2026-11-28 · § Expand the Ontology
- also: palantir/docs/foundry/superrepo/core-concepts.md:84-84 · docs copy · § Continuous integration
- said (latest): palantir/talks/devcon6/devcon6-08-elzenOIEdtI.md:92-94 · talk transcript, devcon6 · § [11:28-15:31] Demo: making the agent aware of services · confirmed by palantir/docs/foundry/superrepo/core-concepts.md
- said: palantir/talks/devcon5/devcon5-06-vckWTAbGly4.md:79-79 · talk transcript, devcon5 · § [05:03-07:46] Demo: TaskFlow app and change propagation · confirmed by palantir/docs/foundry/superrepo/core-concepts.md
- said: palantir/talks/devcon5/devcon5-06-vckWTAbGly4.md:81-83 · talk transcript, devcon5 · § [05:03-07:46] Demo: TaskFlow app and change propagation · confirmed by palantir/docs/foundry/superrepo/core-concepts.md

## `toolchain-data.schema-export`: Can an Ontology's schema be exported, edited as a file and imported again, and may a tool depend on that file's format?

- decides: palantir/docs/foundry/ontology-manager/export-import.md:11-13 · docs copy, copied 2026-11-28 · § Export, edit, and import an Ontology
- decides: palantir/docs/foundry/ontology-manager/export-import.md:15-18 · docs copy, copied 2026-11-28 · § Export, edit, and import an Ontology
- decides: palantir/docs/foundry/ontology-manager/export-import.md:32-34 · docs copy, copied 2026-11-28 · § Import
- also: palantir/docs/foundry/ontology-manager/export-import.md:24-24 · docs copy, copied 2026-11-28 · § Export

## `toolchain-data.schema-mismatch`: What happens when the schema in the repository differs from the live Ontology?

- decides: palantir/docs/foundry/announcements/2026-11.md:487-493 · docs copy, copied 2026-12-05 · § How remote preview works
- decides: palantir/docs/foundry/superrepo/advanced-workflows.md:107-107 · docs copy, copied 2026-12-05 · § Read Foundry data

## `toolchain-data.sdk`: How does code reach the Ontology's objects, actions and functions through an SDK generated from the schema, and what does it expose?

- decides: palantir/docs/foundry/ontology-sdk/generate-osdk-for-other-languages.md:19-21 · docs copy, copied 2026-11-28 · § Export an OpenAPI spec
- decides: palantir/docs/foundry/ontology-sdk/python-osdk.md:494-496 · docs copy, copied 2026-11-28 · § Links
- decides: palantir/docs/foundry/ontology-sdk/python-osdk.md:511-519 · docs copy, copied 2026-11-28 · § Links
- decides: palantir/docs/foundry/superrepo/tutorial-develop-with-a-superrepo.md:121-121 · docs copy, copied 2026-11-28 · § Add a function
- also: palantir/docs/foundry/developer-console/overview.md:24-34 · docs copy, copied 2026-11-20 · § Developer Console
- also: palantir/docs/foundry/developer-console/overview.md:75-91 · docs copy, copied 2026-11-20 · § SDK documentation
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:432-437 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs
- also: palantir/docs/foundry/ontology-sdk/generate-osdk-for-other-languages.md:11-11 · docs copy, copied 2026-11-28 · § Generate OSDK for other languages
- also: palantir/docs/foundry/ontology-sdk/java-osdk.md:901-903 · docs copy, copied 2026-11-28 · § Actions on the Ontology
- also: palantir/docs/foundry/ontology-sdk/java-osdk.md:1079-1095 · docs copy, copied 2026-11-28 · § Functions
- also: palantir/docs/foundry/ontology-sdk/overview.md:15-17 · docs copy · § Ontology SDK (OSDK)
- also: palantir/docs/foundry/ontology-sdk/overview.md:28-30 · docs copy · § OSDK benefits
- also: palantir/docs/foundry/ontology-sdk/python-osdk-migration.md:262-264 · docs copy, copied 2026-11-28 · § One-to-many or many-to-many links with Python OSDK 2.x
- also: palantir/docs/foundry/ontology-sdk/python-osdk-migration.md:281-291 · docs copy, copied 2026-11-28 · § Queries
- also: palantir/docs/foundry/ontology-sdk/python-osdk.md:527-531 · docs copy, copied 2026-11-28 · § Filtering
- also: palantir/docs/foundry/ontology-sdk/python-osdk.md:1187-1189 · docs copy, copied 2026-11-28 · § Queries
- also: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:258-271 · docs copy, copied 2026-11-20 · § TypeScript OSDK
- also: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:660-660 · docs copy, copied 2026-11-20 · § Snapshots in functions and actions
- also: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:684-685 · docs copy, copied 2026-11-20 · § Snapshots in functions and actions
- also: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:1142-1149 · docs copy, copied 2026-11-20 · § `Or` filter
- also: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:1687-1699 · docs copy, copied 2026-11-20 · § Datetime grouping
- also: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:1954-1972 · docs copy, copied 2026-11-20 · § Apply batch action
- also: palantir/docs/foundry/ontology/derived-properties.md:66-66 · docs copy, copied 2026-11-20
- also: palantir/docs/foundry/platform-overview/overview.md:55-55 · docs copy · § Data
- also: palantir/docs/foundry/superrepo/tutorial-develop-with-a-superrepo.md:80-80 · docs copy, copied 2026-11-28 · § Expand the Ontology
- also: palantir/writing/blog/building-with-palantir-aip-the-ontology-software-development-kit-823fe5ac7aae.md:42-54 · publisher writing: blog, copied 2026-11-20 · § [**What is the OSDK?**](https://youtu.be/vSJ5H00V7Es?si=__svj02_byswO6fB&t=113)
- also: palantir/writing/blog/building-with-palantir-aip-the-ontology-software-development-kit-823fe5ac7aae.md:120-130 · publisher writing: blog, copied 2026-11-20 · § *Review*
- also: palantir/writing/blog/building-with-palantir-aip-the-ontology-software-development-kit-823fe5ac7aae.md:142-148 · publisher writing: blog, copied 2026-11-20 · § [**Building a React App with the OSDK**](https://youtu.be/vSJ5H00V7Es?si=8S1-2EVmoT88zS9B&t=682)
- also: palantir/writing/blog/ontology-oriented-software-development-68d7353fdb12.md:265-267 · publisher writing: blog, copied 2026-11-20 · § Ontology-Oriented Software Development
- also: palantir/writing/blog/ontology-oriented-software-development-68d7353fdb12.md:269-269 · publisher writing: blog, copied 2026-11-20 · § Ontology-Oriented Software Development
- also: palantir/writing/blog/ontology-oriented-software-development-68d7353fdb12.md:271-306 · publisher writing: blog, copied 2026-11-20 · § Ontology-Oriented Software Development
- said (latest): palantir/talks/devcon5/devcon5-06-vckWTAbGly4.md:53-57 · talk transcript, devcon5 · § [00:00-02:32] Today's workflow for building a full-stack app · confirmed by palantir/docs/foundry/developer-console/overview.md

## `toolchain-data.sdk-branch`: Can code that uses the SDK be developed against a branch's Ontology, and which SDKs and builds support it?

- decides: palantir/docs/foundry/global-branching/integrations.md:43-43 · docs copy, copied 2026-11-28 · § Notable limitations

## `toolchain-data.sdk-scenario`: How does code read, edit and merge a scenario through the SDK, and what may it not do inside one?

- decides: palantir/docs/foundry/ontology-sdk/python-osdk.md:1400-1406 · docs copy, copied 2026-11-28 · § Use a scenario-scoped client
- decides: palantir/docs/foundry/ontology/osdk-scenario.md:15-15 · docs copy, copied 2026-11-28 · § Use scenarios with OSDK
- decides: palantir/docs/foundry/ontology/osdk-scenario.md:48-48 · docs copy, copied 2026-11-28 · § Create or attach to a scenario
- decides: palantir/docs/foundry/ontology/osdk-scenario.md:80-80 · docs copy, copied 2026-11-28 · § Apply actions within a scenario
- decides: palantir/docs/foundry/ontology/osdk-scenario.md:92-94 · docs copy, copied 2026-11-28 · § Apply actions within a scenario
- decides: palantir/docs/foundry/ontology/osdk-scenario.md:98-98 · docs copy, copied 2026-11-28 · § Merge a scenario
- decides: palantir/docs/foundry/ontology/osdk-scenario.md:112-112 · docs copy, copied 2026-11-28 · § List edited entities within a scenario
- decides: palantir/docs/foundry/ontology/osdk-scenario.md:149-149 · docs copy, copied 2026-11-28 · § Edited links
- decides: palantir/docs/foundry/ontology/osdk-scenario.md:178-178 · docs copy, copied 2026-11-28 · § Python OSDK
- decides: palantir/docs/foundry/ontology/osdk-scenario.md:201-201 · docs copy, copied 2026-11-28 · § Create or attach to a scenario
- also: palantir/docs/foundry/ontology/osdk-scenario.md:11-13 · docs copy, copied 2026-11-28 · § Use scenarios with OSDK
- also: palantir/docs/foundry/ontology/osdk-scenario.md:50-50 · docs copy, copied 2026-11-28 · § Create or attach to a scenario

## `toolchain-data.sdk-types`: How does the SDK represent the Ontology's property and parameter types in code, and which types can it not generate?

- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk-migration.md:494-498 · docs copy, copied 2026-11-28 · § `DateTime` handling
- decides: palantir/docs/foundry/ontology-sdk/unsupported-types.md:13-39 · docs copy, copied 2026-11-28 · § Object types: Unsupported property types
- decides: palantir/docs/foundry/ontology-sdk/unsupported-types.md:41-56 · docs copy, copied 2026-11-28 · § Action types: Unsupported parameter types
- decides: palantir/docs/foundry/ontology-sdk/unsupported-types.md:58-60 · docs copy, copied 2026-11-28 · § Action types: Unsupported webhook types
- decides: palantir/docs/foundry/ontology-sdk/unsupported-types.md:62-76 · docs copy, copied 2026-11-28 · § Functions: Unsupported input parameter types and output types
- also: palantir/docs/foundry/ontology-sdk/python-osdk.md:1310-1316 · docs copy, copied 2026-11-28 · § Object property types
- also: palantir/docs/foundry/ontology-sdk/typescript-osdk-migration.md:157-162 · docs copy, copied 2026-11-28 · § Issue: `Osdk.Instance<myObject>` is not equivalent to `legacyMyObject`
- also: palantir/docs/foundry/ontology-sdk/unsupported-types.md:11-11 · docs copy, copied 2026-11-28 · § Unsupported types in OSDK
- also: palantir/docs/foundry/ontology-sdk/unsupported-types.md:162-169 · docs copy, copied 2026-11-28 · § OpenAPI Specification

## `toolchain-data.sdk-version`: Which major version of the SDK should code use, what does it change in the generated code, and how long is the older one supported?

- decides: palantir/docs/foundry/ontology-sdk/python-osdk-migration.md:94-96 · docs copy, copied 2026-11-28 · § Beta features
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk-migration.md:26-26 · docs copy, copied 2026-11-28 · § Performance and scalability
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk-migration.md:32-34 · docs copy, copied 2026-11-28 · § Support and features
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk-migration.md:36-38 · docs copy, copied 2026-11-28 · § Support and features
- also: palantir/docs/foundry/ontology-sdk/python-osdk-migration.md:24-26 · docs copy, copied 2026-11-28 · § Shared client used for both Python Platform SDK and OSDK
- also: palantir/docs/foundry/ontology-sdk/python-osdk-migration.md:32-33 · docs copy, copied 2026-11-28 · § Improved return types for queries, links, aggregations, and attachment uploads
- also: palantir/docs/foundry/ontology-sdk/python-osdk-migration.md:196-196 · docs copy, copied 2026-11-28 · § How to upgrade from Python OSDK 1.x to 2.x
- also: palantir/docs/foundry/ontology-sdk/python-osdk-migration.md:202-210 · docs copy, copied 2026-11-28 · § Filtering
- also: palantir/docs/foundry/ontology-sdk/typescript-osdk-migration.md:19-22 · docs copy, copied 2026-11-28 · § Performance and scalability
- also: palantir/docs/foundry/ontology-sdk/typescript-osdk-migration.md:27-27 · docs copy, copied 2026-11-28 · § Performance and scalability
- also: palantir/docs/foundry/ontology-sdk/typescript-osdk-migration.md:42-42 · docs copy, copied 2026-11-28 · § How do I upgrade from TypeScript OSDK 1.x to 2.0?
- also: palantir/docs/foundry/ontology-sdk/typescript-osdk-migration.md:197-202 · docs copy, copied 2026-11-28 · § Solution paths

## `toolchain-data.superrepo`: What does a monorepo that holds the Ontology as code with its functions and applications cover, and what does it not support yet?

- decides: palantir/docs/foundry/superrepo/advanced-workflows.md:15-15 · docs copy, copied 2026-12-05 · § Advanced workflows
- decides: palantir/docs/foundry/superrepo/faq.md:25-27 · docs copy, copied 2026-11-28 · § Can I define PySpark transforms in a SuperRepo?
- decides: palantir/docs/foundry/superrepo/faq.md:37-39 · docs copy, copied 2026-11-28 · § Can I define compute modules in a SuperRepo?
- decides: palantir/docs/foundry/superrepo/faq.md:49-51 · docs copy, copied 2026-11-28 · § Do SuperRepo repositories receive managed upgrades?
- decides: palantir/docs/foundry/superrepo/overview.md:17-17 · docs copy, copied 2026-11-28 · § SuperRepo \[Beta]
- decides: palantir/docs/foundry/superrepo/tutorial-develop-with-a-superrepo.md:86-86 · docs copy, copied 2026-11-28 · § Add a function
- also: palantir/docs/foundry/superrepo/advanced-workflows.md:65-81 · docs copy, copied 2026-12-05 · § Restructure a SuperRepo
- also: palantir/docs/foundry/superrepo/advanced-workflows.md:154-157 · docs copy, copied 2026-12-05 · § Change the orchestration framework
- also: palantir/docs/foundry/superrepo/foundry-cli.md:15-15 · docs copy, copied 2026-11-28 · § Foundry CLI
- also: palantir/docs/foundry/superrepo/in-development.md:15-15 · docs copy, copied 2026-11-28 · § Coming in the future
- also: palantir/docs/foundry/superrepo/in-development.md:29-29 · docs copy, copied 2026-11-28 · § Platform coverage
- also: palantir/docs/foundry/superrepo/overview.md:19-19 · docs copy, copied 2026-11-28 · § SuperRepo \[Beta]
- also: palantir/docs/foundry/superrepo/overview.md:26-26 · docs copy, copied 2026-11-28 · § SuperRepo \[Beta]
- also: palantir/docs/foundry/superrepo/tutorial-develop-with-a-superrepo.md:15-15 · docs copy, copied 2026-11-28 · § Tutorial: Develop with a SuperRepo
- also: palantir/docs/foundry/superrepo/tutorial-develop-with-a-superrepo.md:175-175 · docs copy, copied 2026-11-28 · § Conclusion

## `toolchain-data.type-mapping`: What does mapping an object type into a second platform's ontology commit to: can it be undone, and does its security carry over?

- decides: palantir/docs/foundry/object-link-types/enable-gotham-integration.md:30-34 · docs copy, copied 2026-11-28 · § Use type mapping to create a unified representation of your ontology
- decides: palantir/docs/foundry/object-link-types/enable-gotham-integration.md:66-73 · docs copy, copied 2026-11-28 · § Configure an object type's parent category and Gotham property types
- decides: palantir/docs/foundry/object-link-types/enable-gotham-integration.md:95-97 · docs copy, copied 2026-11-28 · § Configure an object type's parent category and Gotham property types

## Conflict `toolchain-data.hyperauto-sync-creation-release-stage`: The release stage of sync creation for HyperAuto (V2) pipelines.

- beta; contact Palantir Support to request access · palantir/docs/foundry/hyperauto/configuration-options.md:63-66 · undated · docs copy, copied 2026-12-05
- automatic sync creation for HyperAuto V2 pipelines is generally available · palantir/docs/foundry/announcements/2023-12.md:89-93 · 2023-12-12 · docs copy, copied 2026-12-05
- current: unclear. Why: The 2023 GA covers automatic sync creation when configuring a pipeline, while the current page puts a beta callout after sync creation from the Input configuration page; the copies do not say whether the feature was re-scoped or the callout is stale.

## Conflict `toolchain-data.osdk-interface-language-support`: Which Ontology SDK languages support interfaces.

- TypeScript only; Java and Python support in development · palantir/docs/foundry/interfaces/interface-overview.md:54-58 · undated · docs copy
- Python OSDK (v2.0.0) interface code examples available: load, page, order, filter interfaces, convert to object types · palantir/docs/foundry/release-notes/2025.md:23-27 · 2025-12-22 · docs copy, copied 2026-12-05
- Java OSDK reads interface object sets (Interface fetchStream with includeAllBaseObjectProperties) · palantir/docs/foundry/ontology-sdk/java-osdk.md:122-126 · undated · docs copy, copied 2026-11-28
- current: TypeScript, Python and Java OSDKs support interfaces. Why: The dated 2025-12-22 release note documents working Python interface operations and the Java OSDK page documents an interface method, so the interface overview sentence is stale.
