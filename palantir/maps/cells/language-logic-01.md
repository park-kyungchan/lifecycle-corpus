Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/concepts.json, palantir/index/decisions.jsonl, palantir/index/routes.jsonl and palantir/index/conflicts.jsonl; do not edit it by hand.

# Language: logic (`language-logic`) (part 1 of 2)

How the Ontology states the reasoning behind a decision: functions, models bound to the Ontology, and scenarios that test a decision before it is made.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the docs passage that decides it; also: a passage that adds to it; said: what a talk said (a talk, never documentation), the latest first. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict: every value with its lines, date and class,
  which value is current and why; the conflicts of this cell close the map.

Part 1 of 2, listed in palantir/maps/cells/language-logic.md; next palantir/maps/cells/language-logic-02.md.

## `language-logic.edit-capture`: How are a function's edits captured and collapsed, and what may a function that edits return?

- decides: palantir/docs/foundry/functions/api-ontology-edits.md:110-114 · docs copy, copied 2026-11-28 · § How edits are captured
- decides: palantir/docs/foundry/functions/api-ontology-edits.md:114-114 · docs copy, copied 2026-11-28 · § How edits are captured
- decides: palantir/docs/foundry/functions/api-ontology-edits.md:116-116 · docs copy, copied 2026-11-28 · § How edits are captured
- decides: palantir/docs/foundry/functions/python-staged-writes.md:31-33 · docs copy, copied 2026-11-28 · § No requirement to return edits
- decides: palantir/docs/foundry/functions/typescript-v2-migration.md:382-388 · docs copy, copied 2026-11-28 · § Edit the Ontology

## `language-logic.edit-visibility`: Within a function that edits, do its later reads, searches and aggregations see its own edits?

- decides: palantir/docs/foundry/functions/api-ontology-edits.md:197-197 · docs copy, copied 2026-11-28 · § The @Edits decorator
- decides: palantir/docs/foundry/functions/edits-overview.md:93-93 · docs copy, copied 2026-11-28 · § Edits and object search
- decides: palantir/docs/foundry/functions/edits-overview.md:95-95 · docs copy, copied 2026-11-28 · § Edits and object search
- decides: palantir/docs/foundry/functions/python-ontology-edits.md:15-15 · docs copy, copied 2026-11-28 · § Ontology edits
- decides: palantir/docs/foundry/functions/python-ontology-edits.md:21-23 · docs copy, copied 2026-11-28 · § Ontology edits
- decides: palantir/docs/foundry/functions/python-ontology-edits.md:43-65 · docs copy, copied 2026-11-28 · § Update properties
- decides: palantir/docs/foundry/functions/python-staged-writes.md:16-29 · docs copy, copied 2026-11-28 · § Staged writes in Python \[Beta]
- decides: palantir/docs/foundry/functions/python-staged-writes.md:159-161 · docs copy, copied 2026-11-28 · § Read-after-write within a staged-write function
- decides: palantir/docs/foundry/functions/typescript-v2-ontology-edits.md:19-23 · docs copy, copied 2026-11-28 · § Ontology edits
- decides: palantir/docs/foundry/functions/typescript-v2-ontology-edits.md:74-80 · docs copy, copied 2026-11-28 · § Object properties

## `language-logic.edits-applied`: When does a function's edit change the Ontology: when the function runs, or only when an action applies it?

- decides: palantir/docs/foundry/functions/api-ontology-edits.md:17-17 · docs copy, copied 2026-11-28 · § Ontology edits
- decides: palantir/docs/foundry/functions/edits-overview.md:83-85 · docs copy, copied 2026-11-28 · § When edits are applied
- decides: palantir/docs/foundry/functions/edits-overview.md:174-174 · docs copy, copied 2026-11-28 · § Apply Ontology edits in Automate
- decides: palantir/docs/foundry/functions/python-ontology-edits.md:17-19 · docs copy, copied 2026-11-28 · § Ontology edits
- decides: palantir/docs/foundry/functions/typescript-v2-migration.md:382-384 · docs copy, copied 2026-11-28 · § Edit the Ontology
- decides: palantir/docs/foundry/functions/typescript-v2-ontology-edits.md:15-17 · docs copy, copied 2026-11-28 · § Ontology edits
- decides: palantir/docs/foundry/functions/use-functions.md:85-91 · docs copy, copied 2026-12-05 · § Automate
- decides: palantir/docs/foundry/logic/blocks.md:91-93 · docs copy, copied 2026-11-28 · § Apply action
- decides: palantir/docs/foundry/logic/getting-started.md:115-118 · docs copy, copied 2026-11-28 · § Make Ontology edits using Logic functions
- decides: palantir/docs/foundry/superrepo/tutorial-develop-with-a-superrepo.md:127-127 · docs copy, copied 2026-11-28 · § Add a function

## `language-logic.external-call`: How may a function call an external system: which source must it declare, and which client and credentials must it use?

- decides: palantir/docs/foundry/agents/sources.md:15-20 · docs copy, copied 2026-11-28 · § Connect pro-code agents to external systems
- decides: palantir/docs/foundry/agents/sources.md:48-51 · docs copy, copied 2026-11-28 · § Read source credentials
- decides: palantir/docs/foundry/functions/api-calls.md:14-14 · docs copy, copied 2026-11-28 · § Make API calls from functions
- decides: palantir/docs/foundry/functions/api-calls.md:19-21 · docs copy, copied 2026-11-28 · § Configure access to external APIs
- decides: palantir/docs/foundry/functions/api-calls.md:34-34 · docs copy, copied 2026-11-28 · § Use an external source in a function
- decides: palantir/docs/foundry/functions/api-calls.md:88-90 · docs copy, copied 2026-11-28 · § Use an external source in a function
- decides: palantir/docs/foundry/functions/api-calls.md:126-126 · docs copy, copied 2026-11-28 · § Use the pre-configured clients
- decides: palantir/docs/foundry/functions/api-calls.md:159-161 · docs copy, copied 2026-11-28 · § Use the pre-configured clients
- decides: palantir/docs/foundry/functions/api-calls.md:165-165 · docs copy, copied 2026-11-28 · § Use OAuth 2.0 with outbound applications
- decides: palantir/docs/foundry/functions/api-calls.md:169-173 · docs copy, copied 2026-11-28 · § Limitations
- decides: palantir/docs/foundry/functions/api-calls.md:270-270 · docs copy, copied 2026-11-28 · § Use OAuth-backed functions in actions
- decides: palantir/docs/foundry/functions/api-calls.md:338-338 · docs copy, copied 2026-11-28 · § HTTP 407: Proxy authentication required
- decides: palantir/docs/foundry/functions/navigating-vscode.md:29-41 · docs copy, copied 2026-11-28 · § Import a source
- decides: palantir/docs/foundry/functions/source-aliases.md:43-45 · docs copy, copied 2026-11-28 · § Use a source alias in code
- decides: palantir/docs/foundry/functions/webhooks.md:15-19 · docs copy, copied 2026-11-28 · § Webhooks in functions
- decides: palantir/docs/foundry/functions/webhooks.md:28-30 · docs copy, copied 2026-11-28 · § Import sources into a functions repository
- decides: palantir/docs/foundry/functions/webhooks.md:36-42 · docs copy, copied 2026-11-28 · § Import sources into a functions repository
- decides: palantir/docs/foundry/functions/webhooks.md:268-275 · docs copy, copied 2026-11-28 · § Best practices
- also: palantir/docs/foundry/agents/sources.md:11-13 · docs copy, copied 2026-11-28 · § Connect pro-code agents to external systems

## `language-logic.function`: What is a function on the Ontology: its inputs, its output, and the objects and edits it may return?

- decides: palantir/docs/foundry/functions/create-custom-aggregation.md:82-82 · docs copy, copied 2026-11-28 · § Returning the aggregation
- decides: palantir/docs/foundry/functions/getting-started.md:11-13 · docs copy, copied 2026-11-28 · § Getting started with functions
- decides: palantir/docs/foundry/functions/python-functions-create-custom-aggregation.md:9-19 · docs copy, copied 2026-11-28 · § Create a custom aggregation
- decides: palantir/docs/foundry/ontology/core-concepts.md:77-77 · docs copy · § Functions
- also: palantir/docs/foundry/aip/aip-features.md:31-31 · docs copy, copied 2026-12-05 · § AIP application reference
- also: palantir/docs/foundry/functions/functions-on-objects.md:11-17 · docs copy, copied 2026-11-19 · § Functions on objects (FOO)
- also: palantir/docs/foundry/functions/functions-on-objects.md:19-19 · docs copy, copied 2026-11-19 · § Functions on objects (FOO)
- also: palantir/docs/foundry/functions/functions-on-objects.md:23-29 · docs copy, copied 2026-11-19 · § Object APIs by language
- also: palantir/docs/foundry/functions/overview.md:11-13 · docs copy, copied 2026-12-05 · § Functions
- also: palantir/docs/foundry/functions/overview.md:15-25 · docs copy, copied 2026-12-05 · § Functions
- also: palantir/docs/foundry/functions/overview.md:27-29 · docs copy, copied 2026-12-05 · § Functions
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:280-292 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:505-512 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs
- also: palantir/docs/foundry/logic/core-concepts.md:25-25 · docs copy, copied 2026-11-20
- also: palantir/docs/foundry/logic/getting-started.md:55-57 · docs copy, copied 2026-11-28 · § Outputs
- also: palantir/docs/foundry/logic/overview.md:13-13 · docs copy, copied 2026-11-20
- also: palantir/docs/foundry/ontology/why-ontology.md:45-51 · docs copy, copied 2026-11-20 · § Logic
- also: palantir/docs/foundry/platform-overview/overview.md:87-87 · docs copy · § Business logic
- also: palantir/writing/blog/connecting-agents-to-decisions-277dee8ddb40.md:50-52 · publisher writing: blog, copied 2026-11-20 · § Connecting Agents to Decisions
- also: palantir/writing/blog/connecting-ai-to-decisions-with-the-palantir-ontology-c73f7b0a1a72.md:42-44 · publisher writing: blog, copied 2026-11-20 · § **Logic**

## `language-logic.function-backed-column`: What must a function take and return to compute a column for a table of objects at run time?

- decides: palantir/docs/foundry/functions/python-functions-workshop.md:51-59 · docs copy, copied 2026-12-05 · § Create a function-backed column
- also: palantir/docs/foundry/functions/optimize-performance.md:319-319 · docs copy, copied 2026-12-05 · § Prefer using the Objects API where possible
- also: palantir/docs/foundry/functions/optimize-performance.md:743-745 · docs copy, copied 2026-12-05 · § Optimize derived column generation
- also: palantir/docs/foundry/functions/optimize-performance.md:841-843 · docs copy, copied 2026-12-05 · § Parallel execution optimization
- also: palantir/docs/foundry/functions/use-functions.md:37-41 · docs copy, copied 2026-12-05 · § Object Table: Derived properties

## `language-logic.function-consumers`: Which applications can call a published function, and how does each one recompute, cache or apply the function's result?

- decides: palantir/docs/foundry/functions/use-functions.md:17-23 · docs copy, copied 2026-12-05 · § Variables
- decides: palantir/docs/foundry/functions/use-functions.md:27-35 · docs copy, copied 2026-12-05 · § Variables
- decides: palantir/docs/foundry/logic/getting-started.md:95-105 · docs copy, copied 2026-11-28 · § Use a Logic function
- also: palantir/docs/foundry/functions/use-functions.md:51-65 · docs copy, copied 2026-12-05 · § Actions
- also: palantir/docs/foundry/logic/getting-started.md:109-109 · docs copy, copied 2026-11-28 · § Running a Logic function via the command line

## `language-logic.function-declaration`: What must a function's code declare to be discovered and published, and what gives a published function its identity?

- decides: palantir/docs/foundry/functions/decorators.md:15-24 · docs copy, copied 2026-11-28 · § Decorators
- decides: palantir/docs/foundry/functions/decorators.md:24-24 · docs copy, copied 2026-11-28 · § Decorators
- decides: palantir/docs/foundry/functions/decorators.md:51-51 · docs copy, copied 2026-11-28 · § Decorators
- decides: palantir/docs/foundry/functions/decorators.md:53-55 · docs copy, copied 2026-11-28 · § Decorators
- decides: palantir/docs/foundry/functions/getting-started.md:61-61 · docs copy, copied 2026-11-28 · § Publish your functions
- decides: palantir/docs/foundry/functions/language-models.md:57-57 · docs copy, copied 2026-11-28 · § Write a function that uses a language model
- decides: palantir/docs/foundry/functions/marketplace-functions.md:58-58 · docs copy, copied 2026-11-28 · § Deduplication mode
- decides: palantir/docs/foundry/functions/python-getting-started.md:33-38 · docs copy, copied 2026-11-28 · § Explore the repository
- decides: palantir/docs/foundry/functions/python-ontology-edits.md:25-31 · docs copy, copied 2026-11-28 · § Define an edit function
- decides: palantir/docs/foundry/functions/query-functions.md:96-106 · docs copy, copied 2026-11-28 · § API name validations
- decides: palantir/docs/foundry/functions/query-functions.md:175-175 · docs copy, copied 2026-11-28 · § Call a query function
- decides: palantir/docs/foundry/functions/types-reference.md:1204-1208 · docs copy, copied 2026-11-28 · § Ontology edit
- decides: palantir/docs/foundry/functions/typescript-v1-getting-started.md:23-25 · docs copy, copied 2026-11-28 · § Write a function
- decides: palantir/docs/foundry/functions/typescript-v2-getting-started.md:35-42 · docs copy, copied 2026-12-05 · § Write a function
- decides: palantir/docs/foundry/functions/typescript-v2-migration.md:13-31 · docs copy, copied 2026-11-28 · § Declare a function
- decides: palantir/docs/foundry/functions/typescript-v2-migration.md:126-126 · docs copy, copied 2026-11-28 · § Query the Ontology
- decides: palantir/docs/foundry/functions/typescript-v2-migration.md:339-356 · docs copy, copied 2026-11-28 · § Edit the Ontology
- decides: palantir/docs/foundry/functions/typescript-v2-ontology-edits.md:25-42 · docs copy, copied 2026-11-28 · § Define an edit function

## `language-logic.function-edits`: Which edits may a function make to an object: its properties and arrays, its primary key, its links, its creation and deletion?

- decides: palantir/docs/foundry/functions/api-objects-links.md:29-29 · docs copy, copied 2026-11-28 · § Array properties
- decides: palantir/docs/foundry/functions/api-objects-links.md:40-40 · docs copy, copied 2026-11-28 · § Array properties
- decides: palantir/docs/foundry/functions/api-ontology-edits.md:52-52 · docs copy, copied 2026-11-28 · § Updating properties
- decides: palantir/docs/foundry/functions/edits-overview.md:11-11 · docs copy, copied 2026-11-28 · § Ontology edits
- decides: palantir/docs/foundry/functions/python-ontology-edits.md:67-78 · docs copy, copied 2026-11-28 · § Update properties
- decides: palantir/docs/foundry/functions/python-ontology-edits.md:153-155 · docs copy, copied 2026-11-28 · § Create objects
- decides: palantir/docs/foundry/functions/typescript-v2-ontology-edits.md:88-100 · docs copy, copied 2026-11-28 · § Object properties
- decides: palantir/docs/foundry/functions/typescript-v2-ontology-edits.md:138-142 · docs copy, copied 2026-11-28 · § Create objects
- decides: palantir/docs/foundry/functions/typescript-v2-ontology-edits.md:174-176 · docs copy, copied 2026-11-28 · § Interfaces

## `language-logic.function-errors`: How does a function declare the errors its callers can handle, which of them may a user see, and which does the runtime add?

- decides: palantir/docs/foundry/functions/typescript-error-types.md:15-19 · docs copy, copied 2026-11-28 · § Error types
- decides: palantir/docs/foundry/functions/typescript-error-types.md:52-57 · docs copy, copied 2026-11-28 · § Declare an error type on a function
- decides: palantir/docs/foundry/functions/user-facing-error.md:9-11 · docs copy, copied 2026-12-05 · § User-facing errors
- decides: palantir/docs/foundry/functions/user-facing-error.md:57-63 · docs copy, copied 2026-12-05 · § User-facing errors
- decides: palantir/docs/foundry/functions/webhooks.md:145-157 · docs copy, copied 2026-11-28 · § Error handling
- also: palantir/docs/foundry/functions/typescript-error-types.md:93-97 · docs copy, copied 2026-11-28 · § Handle errors from queries

## `language-logic.function-input-type`: Which input type should a function take for objects: an object set, an array of objects or a single object?

- decides: palantir/docs/foundry/functions/optimize-performance.md:42-54 · docs copy, copied 2026-12-05 · § Choose efficient input types
- decides: palantir/docs/foundry/functions/optimize-performance.md:56-60 · docs copy, copied 2026-12-05 · § Best practice: Object sets
- decides: palantir/docs/foundry/functions/types-reference.md:1118-1126 · docs copy, copied 2026-11-28 · § Object set

## `language-logic.function-interface`: What is a function interface, and what must a function that implements one match?

- decides: palantir/docs/foundry/functions/function-interfaces.md:13-13 · docs copy, copied 2026-11-28 · § Function interfaces
- decides: palantir/docs/foundry/functions/function-interfaces.md:15-15 · docs copy, copied 2026-11-28 · § Function interfaces
- decides: palantir/docs/foundry/functions/function-interfaces.md:45-45 · docs copy, copied 2026-11-28 · § Type customization
- decides: palantir/docs/foundry/functions/function-interfaces.md:70-70 · docs copy, copied 2026-11-28 · § Error: `Function input name does not match the required input name of the function interface at the specific input position`
- decides: palantir/docs/foundry/functions/function-interfaces.md:76-76 · docs copy, copied 2026-11-28 · § Error: `Function is missing input parameter of the function interface`

## `language-logic.function-language`: Which language should a function be written in, and which capabilities does each language support?

- decides: palantir/docs/foundry/functions/language-feature-support.md:11-16 · docs copy, copied 2026-11-28 · § Feature support by language
- decides: palantir/docs/foundry/functions/language-feature-support.md:16-16 · docs copy, copied 2026-11-28 · § Feature support by language
- decides: palantir/docs/foundry/functions/language-feature-support.md:18-18 · docs copy, copied 2026-11-28 · § Feature support by language
- decides: palantir/docs/foundry/functions/language-feature-support.md:20-20 · docs copy, copied 2026-11-28 · § Feature support by language
- decides: palantir/docs/foundry/functions/language-feature-support.md:24-24 · docs copy, copied 2026-11-28 · § Feature support by language
- decides: palantir/docs/foundry/functions/language-feature-support.md:28-28 · docs copy, copied 2026-11-28 · § Feature support by language
- decides: palantir/docs/foundry/functions/language-feature-support.md:35-35 · docs copy, copied 2026-11-28 · § Ontology SDK support
- decides: palantir/docs/foundry/functions/language-feature-support.md:39-39 · docs copy, copied 2026-11-28 · § TypeScript v1 vs. TypeScript v2
- decides: palantir/docs/foundry/functions/platform-sdk.md:13-15 · docs copy, copied 2026-12-05 · § Use platform APIs with the Foundry platform SDK
- decides: palantir/docs/foundry/functions/resource-imports-sidebar.md:11-13 · docs copy, copied 2026-11-28 · § Import resources into Code Repositories
- also: palantir/docs/foundry/functions/typescript-v2-getting-started.md:11-11 · docs copy, copied 2026-12-05 · § Getting started with TypeScript v2 functions

## `language-logic.function-media`: How does a function read, upload, transform and attach media, and when is the media it uploads kept?

- decides: palantir/docs/foundry/functions/media.md:9-13 · docs copy, copied 2026-11-28 · § Media
- decides: palantir/docs/foundry/functions/media.md:98-100 · docs copy, copied 2026-11-28 · § Upload media
- decides: palantir/docs/foundry/functions/media.md:885-891 · docs copy, copied 2026-11-28 · § TypeScript v1
- decides: palantir/docs/foundry/functions/media.md:974-989 · docs copy, copied 2026-11-28 · § Text extraction
- also: palantir/docs/foundry/functions/media.md:21-25 · docs copy, copied 2026-11-28 · § Use as a function input or output type
- also: palantir/docs/foundry/functions/media.md:156-158 · docs copy, copied 2026-11-28 · § Passing a media reference parameter on action type
- also: palantir/docs/foundry/functions/media.md:276-280 · docs copy, copied 2026-11-28 · § Transform media

## `language-logic.function-on-scenario`: Does a function read and edit a scenario as it does the main Ontology?

- decides: palantir/docs/foundry/ontology/overview-ontology-scenario.md:51-54 · docs copy, copied 2026-11-20
- said (latest): palantir/talks/devcon6/devcon6-07-mZcpr3vX_XY.md:101-103 · talk transcript, devcon6 · § [10:04-12:06] Recap and what is next · confirmed by palantir/docs/foundry/ontology/overview-ontology-scenario.md
- said: palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:141-141 · talk transcript, devcon5 · § [12:44-14:04] Workflow Lineage of the app · confirmed by palantir/docs/foundry/ontology/overview-ontology-scenario.md

## `language-logic.function-types`: Which types may a function's inputs and output have in each language, and as which registry type is each one registered?

- decides: palantir/docs/foundry/functions/types-reference.md:9-53 · docs copy, copied 2026-11-28 · § Types reference
- decides: palantir/docs/foundry/functions/types-reference.md:55-57 · docs copy, copied 2026-11-28 · § Types reference
- decides: palantir/docs/foundry/functions/types-reference.md:61-63 · docs copy, copied 2026-11-28 · § Scalar types
- decides: palantir/docs/foundry/functions/types-reference.md:175-180 · docs copy, copied 2026-11-28 · § Long
- decides: palantir/docs/foundry/functions/types-reference.md:505-507 · docs copy, copied 2026-11-28 · § Collection types
- decides: palantir/docs/foundry/functions/types-reference.md:735-751 · docs copy, copied 2026-11-28 · § Struct/custom type
- decides: palantir/docs/foundry/functions/types-reference.md:1168-1170 · docs copy, copied 2026-11-28 · § Interface
- decides: palantir/docs/foundry/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow.md:79-81 · docs copy, copied 2026-12-05 · § Create a function to semantically search across objects for use in Workshop and/or AIP Logic
- also: palantir/docs/foundry/functions/types-reference.md:811-826 · docs copy, copied 2026-11-28 · § Aggregation types
- also: palantir/docs/foundry/functions/types-reference.md:1445-1451 · docs copy, copied 2026-11-28 · § Users, groups, and principals
- also: palantir/docs/foundry/functions/types-reference.md:1562-1569 · docs copy, copied 2026-11-28 · § Geometry types
- also: palantir/docs/foundry/logic/getting-started.md:43-45 · docs copy, copied 2026-11-28 · § Inputs

## `language-logic.llm-function-design`: How should an LLM function be composed: what goes in its prompt, which steps are deterministic blocks, and when is a block split?

- decides: palantir/docs/foundry/logic/blocks.md:32-32 · docs copy, copied 2026-11-28 · § Prompts
- decides: palantir/docs/foundry/logic/blocks.md:125-125 · docs copy, copied 2026-11-28 · § Branch return values
- decides: palantir/docs/foundry/logic/blocks.md:137-141 · docs copy, copied 2026-11-28 · § Loops
- decides: palantir/docs/foundry/logic/faq.md:31-37 · docs copy, copied 2026-11-28 · § How do I reduce my token count?
- decides: palantir/docs/foundry/logic/faq.md:39-51 · docs copy, copied 2026-11-28 · § When should I keep my Logic function in one block versus splitting into multiple blocks?
- also: palantir/docs/foundry/logic/blocks.md:11-11 · docs copy, copied 2026-11-28 · § Blocks
- also: palantir/docs/foundry/logic/blocks.md:52-54 · docs copy, copied 2026-11-28 · § Tool calling modes
- also: palantir/docs/foundry/logic/blocks.md:89-89 · docs copy, copied 2026-11-28 · § Apply action
- also: palantir/docs/foundry/logic/faq.md:66-66 · docs copy, copied 2026-11-28 · § Is there a way to modify the temperature of the LLM or other model parameters?

## `language-logic.llm-function-edits`: How may an LLM function edit the Ontology: staged writes applied by an action type, or legacy mode?

- decides: palantir/docs/foundry/logic/core-concepts.md:18-20 · docs copy, copied 2026-11-20
- decides: palantir/docs/foundry/logic/staged-writes.md:43-49 · docs copy, copied 2026-11-20 · § Support for all object set filter boards
- decides: palantir/docs/foundry/logic/staged-writes.md:60-66 · docs copy, copied 2026-11-20 · § Function output is no longer a list of Ontology edits
- also: palantir/docs/foundry/logic/getting-started.md:120-130 · docs copy, copied 2026-11-28 · § Make Ontology edits using Logic functions
- also: palantir/docs/foundry/logic/staged-writes.md:78-94 · docs copy, copied 2026-11-20 · § Versioning when switching modes
- said (latest): palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:99-99 · talk transcript, devcon5 · § [08:59-10:23] Under the hood: AIP Logic function and debugger · confirmed by palantir/docs/foundry/logic/core-concepts.md

## `language-logic.object-identity`: How does a function tell that two loaded objects are the same object, and which of an object's identifiers may be undefined?

- decides: palantir/docs/foundry/functions/object-identifiers.md:17-21 · docs copy, copied 2026-11-28 · § Object RIDs
- decides: palantir/docs/foundry/functions/object-identifiers.md:23-31 · docs copy, copied 2026-11-28 · § Primary keys
- decides: palantir/docs/foundry/functions/object-identifiers.md:35-61 · docs copy, copied 2026-11-28 · § Checking for equality
- decides: palantir/docs/foundry/functions/object-identifiers.md:63-67 · docs copy, copied 2026-11-28 · § Object mappings
- decides: palantir/docs/foundry/functions/typescript-v2-migration.md:308-310 · docs copy, copied 2026-11-28 · § Identify objects
- also: palantir/docs/foundry/functions/typescript-v2-migration.md:327-333 · docs copy, copied 2026-11-28 · § Identifier reference

## `language-logic.ontology-imports`: Which Ontology types and resources must be imported before a function can use them, and what does an import give its code?

- decides: palantir/docs/foundry/functions/foo-getting-started.md:19-19 · docs copy, copied 2026-11-28 · § Import Ontology types
- decides: palantir/docs/foundry/functions/foo-getting-started.md:33-33 · docs copy, copied 2026-11-28 · § Import Ontology types
- decides: palantir/docs/foundry/functions/foo-getting-started.md:37-37 · docs copy, copied 2026-11-28 · § Import Ontology types
- decides: palantir/docs/foundry/functions/language-models-legacy.md:26-26 · docs copy, copied 2026-11-28 · § Import a language model
- decides: palantir/docs/foundry/functions/language-models.md:26-26 · docs copy, copied 2026-11-28 · § Import a language model
- decides: palantir/docs/foundry/functions/local-sdks.md:11-11 · docs copy, copied 2026-11-28 · § Local Ontology SDKs
- decides: palantir/docs/foundry/functions/local-sdks.md:24-24 · docs copy, copied 2026-11-28 · § Set up a new local SDK
- decides: palantir/docs/foundry/functions/navigating-vscode.md:13-27 · docs copy, copied 2026-11-28 · § Import resources into a functions repository
- decides: palantir/docs/foundry/functions/ontology-imports.md:11-25 · docs copy, copied 2026-11-28 · § Import object, interface, and link types
- decides: palantir/docs/foundry/functions/ontology-imports.md:27-39 · docs copy, copied 2026-11-28 · § Import object, interface, and link types
- decides: palantir/docs/foundry/functions/ontology-imports.md:41-41 · docs copy, copied 2026-11-28 · § Import object, interface, and link types
- decides: palantir/docs/foundry/functions/permissions.md:13-22 · docs copy, copied 2026-12-05 · § Function authoring
- decides: palantir/docs/foundry/functions/permissions.md:41-43 · docs copy, copied 2026-12-05 · § Ontology entity permissions
- decides: palantir/docs/foundry/functions/python-functions-on-objects.md:13-28 · docs copy, copied 2026-11-28 · § Generate a Python Ontology SDK
- decides: palantir/docs/foundry/functions/python-functions-on-objects.md:46-47 · docs copy, copied 2026-11-28 · § Generate a Python Ontology SDK
- decides: palantir/docs/foundry/functions/resource-imports-sidebar.md:19-29 · docs copy, copied 2026-11-28 · § Select an Ontology
- decides: palantir/docs/foundry/functions/resource-imports-sidebar.md:71-73 · docs copy, copied 2026-11-28 · § Importing resources without API names
- decides: palantir/docs/foundry/functions/resource-imports-sidebar.md:77-81 · docs copy, copied 2026-11-28 · § Import resources with value type dependencies
- decides: palantir/docs/foundry/functions/resource-imports-sidebar.md:106-126 · docs copy, copied 2026-11-28 · § Enable resource types
- decides: palantir/docs/foundry/functions/types-reference.md:1003-1005 · docs copy, copied 2026-11-28 · § Ontology types
- decides: palantir/docs/foundry/functions/typescript-v2-getting-started.md:23-23 · docs copy, copied 2026-12-05 · § Create a TypeScript v2 functions repository
- decides: palantir/docs/foundry/functions/typescript-v2-migration.md:91-101 · docs copy, copied 2026-11-28 · § Generate the Ontology SDK
- also: palantir/docs/foundry/functions/query-functions.md:135-139 · docs copy, copied 2026-11-28 · § Call a query function
- also: palantir/docs/foundry/functions/resource-imports-sidebar.md:46-46 · docs copy, copied 2026-11-28 · § Import resources
- also: palantir/docs/foundry/functions/resource-imports-sidebar.md:85-104 · docs copy, copied 2026-11-28 · § File-based repository imports

## `language-logic.query-function`: What is a query function, what may it not do, and when must a change through the API be an action instead?

- decides: palantir/docs/foundry/functions/query-functions.md:9-11 · docs copy, copied 2026-11-28 · § Queries
- decides: palantir/docs/foundry/functions/webhooks.md:227-227 · docs copy, copied 2026-11-28 · § Limitations
- also: palantir/docs/foundry/functions/query-functions.md:36-36 · docs copy, copied 2026-11-28 · § Query decorator
- also: palantir/docs/foundry/functions/webhooks.md:61-61 · docs copy, copied 2026-11-28 · § Example: Make multiple calls from a Function

## `language-logic.scenario`: What is a scenario for, and is it a way to version the Ontology's data?

- decides: palantir/docs/foundry/ontology/overview-ontology-scenario.md:17-17 · docs copy, copied 2026-11-20
- decides: palantir/docs/foundry/ontology/overview-ontology-scenario.md:22-29 · docs copy, copied 2026-11-20
- also: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:1992-1996 · docs copy, copied 2026-11-20 · § Apply function
- also: palantir/docs/foundry/ontology/overview-ontology-scenario.md:41-44 · docs copy, copied 2026-11-20
- also: palantir/docs/foundry/ontology/temporary-scenario.md:66-66 · docs copy, copied 2026-12-05 · § Part IV: Configure an action
- also: palantir/docs/foundry/ontology/temporary-scenario.md:87-87 · docs copy, copied 2026-12-05 · § Part VI: Add a Metric Card widget
- also: palantir/docs/foundry/ontology/why-ontology.md:112-114 · docs copy, copied 2026-11-20 · § Building simulations and designing solutions
- also: palantir/docs/foundry/platform-overview/overview.md:107-107 · docs copy · § Actions
- also: palantir/writing/blog/connecting-ai-to-decisions-with-the-palantir-ontology-c73f7b0a1a72.md:104-106 · publisher writing: blog, copied 2026-11-20 · § **Action**
- said (latest): palantir/talks/devcon6/devcon6-07-mZcpr3vX_XY.md:55-55 · talk transcript, devcon6 · § [00:00-00:27] Introduction · confirmed by palantir/docs/foundry/ontology/overview-ontology-scenario.md
- said: palantir/talks/devcon5/devcon5-01-V_K0XM3_X94.md:85-85 · talk transcript, devcon5 · § [01:14-01:42] Ontology features for agentic workflows (Scenarios) · confirmed by palantir/docs/foundry/ontology/overview-ontology-scenario.md
- said: palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:75-75 · talk transcript, devcon5 · § [02:46-04:01] What happened: Scenarios as sandboxes · confirmed by palantir/docs/foundry/ontology/overview-ontology-scenario.md
- said: palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:139-139 · talk transcript, devcon5 · § [12:44-14:04] Workflow Lineage of the app · confirmed by palantir/docs/foundry/ontology/overview-ontology-scenario.md
- said: palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:153-153 · talk transcript, devcon5 · § [16:13-16:54] Summary and availability · confirmed by palantir/docs/foundry/ontology/overview-ontology-scenario.md
- said: palantir/talks/devcon6/devcon6-07-mZcpr3vX_XY.md:62-68 · talk transcript, devcon6 · § [00:27-04:55] HD Hyundai Oilbank's scheduling challenge · confirmed by palantir/docs/foundry/ontology/overview-ontology-scenario.md
- said: palantir/talks/devcon6/devcon6-07-mZcpr3vX_XY.md:74-76 · talk transcript, devcon6 · § [00:27-04:55] HD Hyundai Oilbank's scheduling challenge · confirmed by palantir/docs/foundry/ontology/overview-ontology-scenario.md
- said: palantir/talks/devcon6/devcon6-07-mZcpr3vX_XY.md:79-81 · talk transcript, devcon6 · § [04:55-06:46] Scenarios as an Ontology primitive · confirmed by palantir/docs/foundry/ontology/overview-ontology-scenario.md
- said: palantir/talks/devcon6/devcon6-07-mZcpr3vX_XY.md:83-83 · talk transcript, devcon6 · § [04:55-06:46] Scenarios as an Ontology primitive · confirmed by palantir/docs/foundry/ontology/overview-ontology-scenario.md

## `language-logic.scenario-lifetime`: How long does a scenario live, how is it rebased onto main, and what limits its merge?

- decides: palantir/docs/foundry/action-types/explore-action-types.md:110-117 · docs copy, copied 2026-11-28 · § Merge scenario edits
- decides: palantir/docs/foundry/ontology/merge-scenario.md:11-11 · docs copy, copied 2026-11-28 · § Merge scenarios
- decides: palantir/docs/foundry/ontology/merge-scenario.md:15-15 · docs copy, copied 2026-11-28 · § Apply edits on a scenario
- decides: palantir/docs/foundry/ontology/overview-ontology-scenario.md:31-39 · docs copy, copied 2026-11-20
- decides: palantir/docs/foundry/ontology/overview-ontology-scenario.md:56-63 · docs copy, copied 2026-11-20
- decides: palantir/docs/foundry/ontology/persisted-scenario.md:30-30 · docs copy, copied 2026-11-28 · § Configure scenario object type
- also: palantir/docs/foundry/ontology/merge-scenario.md:24-24 · docs copy, copied 2026-11-28 · § Configure the merge action
- also: palantir/docs/foundry/ontology/persisted-scenario.md:107-107 · docs copy, copied 2026-11-28 · § Control access to and govern persisted scenarios
- said (latest): palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:82-82 · talk transcript, devcon5 · § [04:01-06:14] Administrator role: edit, approve and merge · confirmed by palantir/docs/foundry/ontology/overview-ontology-scenario.md

## `language-logic.scenario-persistence`: Should a scenario live for one session or be persisted as an object, and how is a persisted scenario governed?

- decides: palantir/docs/foundry/ontology/persisted-scenario.md:15-15 · docs copy, copied 2026-11-28 · § Store scenario metadata as objects
- decides: palantir/docs/foundry/ontology/persisted-scenario.md:17-17 · docs copy, copied 2026-11-28 · § Store scenario metadata as objects
- decides: palantir/docs/foundry/ontology/persisted-scenario.md:25-28 · docs copy, copied 2026-11-28 · § Configure scenario object type
- decides: palantir/docs/foundry/ontology/persisted-scenario.md:71-71 · docs copy, copied 2026-11-28 · § Control access to and govern persisted scenarios
- decides: palantir/docs/foundry/ontology/temporary-scenario.md:9-11 · docs copy, copied 2026-12-05 · § Temporary scenarios
- decides: palantir/docs/foundry/ontology/temporary-scenario.md:11-11 · docs copy, copied 2026-12-05 · § Temporary scenarios
- also: palantir/docs/foundry/ontology/persisted-scenario.md:99-107 · docs copy, copied 2026-11-28 · § Control access to and govern persisted scenarios

## `language-logic.sql-function`: Can a function on the Ontology be written as a parameterized SQL query and published?

- decides: palantir/docs/foundry/sql-warehousing/sql-functions.md:11-11 · docs copy, copied 2026-12-05 · § Ontology SQL functions
- decides: palantir/docs/foundry/sql-warehousing/sql-functions.md:13-13 · docs copy, copied 2026-12-05 · § Ontology SQL functions
- also: palantir/docs/foundry/sql-warehousing/sql-functions.md:47-47 · docs copy, copied 2026-12-05 · § Use your function
- said (latest): palantir/talks/devcon6/devcon6-17-hFbogwIcuEk.md:47-47 · talk transcript, devcon6 · § [00:42-01:01] SQL native functions · confirmed by palantir/docs/foundry/announcements/2026-11.md
- said: palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:86-88 · talk transcript, devcon5 · § [06:39-07:54] Integrations matter more than the editor · confirmed by palantir/docs/foundry/announcements/2026-11.md
- said: palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:94-96 · talk transcript, devcon5 · § [07:54-10:07] Demo: from datasets to an ontology function · confirmed by palantir/docs/foundry/announcements/2026-11.md

## `language-logic.staged-write`: How is a function that writes to the Ontology declared, and what must it give to create an object?

- decides: palantir/docs/foundry/action-types/function-actions-getting-started.md:43-45 · docs copy, copied 2026-11-28 · § Prerequisites
- decides: palantir/docs/foundry/functions/api-ontology-edits.md:25-29 · docs copy, copied 2026-11-28 · § Declaring an edit function
- decides: palantir/docs/foundry/functions/api-ontology-edits.md:76-76 · docs copy, copied 2026-11-28 · § Creating objects
- decides: palantir/docs/foundry/functions/api-ontology-edits.md:167-177 · docs copy, copied 2026-11-28 · § The @Edits decorator
- decides: palantir/docs/foundry/functions/decorators.md:22-23 · docs copy, copied 2026-11-28 · § Decorators
- decides: palantir/docs/foundry/functions/edits-generate-id.md:15-15 · docs copy, copied 2026-11-28 · § TypeScript v2
- decides: palantir/docs/foundry/functions/edits-generate-id.md:43-43 · docs copy, copied 2026-11-28 · § TypeScript v1
- decides: palantir/docs/foundry/functions/edits-overview.md:19-19 · docs copy, copied 2026-11-28 · § Link type edits
- decides: palantir/docs/foundry/functions/python-staged-writes.md:43-71 · docs copy, copied 2026-11-28 · § Define a staged-write function
- decides: palantir/docs/foundry/functions/python-staged-writes.md:73-75 · docs copy, copied 2026-11-28 · § Create objects
- decides: palantir/docs/foundry/functions/typescript-v2-staged-writes.md:51-56 · docs copy, copied 2026-11-20 · § `WriteableClient`
- decides: palantir/docs/foundry/functions/typescript-v2-staged-writes.md:94-94 · docs copy, copied 2026-11-20 · § `WriteableClient`
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:351-361 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs

## `language-logic.staged-write-interface`: Can a function that writes edit objects through an interface?

- decides: palantir/docs/foundry/functions/python-staged-writes.md:121-134 · docs copy, copied 2026-11-28 · § Update objects
- decides: palantir/docs/foundry/functions/typescript-v2-staged-writes.md:231-231 · docs copy, copied 2026-11-20 · § Object properties

## `language-logic.streaming-function`: Can a function stream its result in chunks, in which languages, how is its return type declared, and who can consume the stream?

- decides: palantir/docs/foundry/functions/streaming-functions.md:9-15 · docs copy, copied 2026-11-28 · § Streaming functions
- also: palantir/docs/foundry/functions/streaming-functions.md:42-42 · docs copy, copied 2026-11-28 · § Write a function with a streamed response
- also: palantir/docs/foundry/functions/streaming-functions.md:113-119 · docs copy, copied 2026-11-28 · § Call streaming functions through the Ontology SDK
