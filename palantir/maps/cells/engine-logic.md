Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/concepts.json, palantir/index/decisions.jsonl, palantir/index/routes.jsonl and palantir/index/conflicts.jsonl; do not edit it by hand.

# Engine: logic (`engine-logic`)

How the Engine runs the Language's logic: the execution of functions and models where the decision is made, embedded and at the edge included.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the docs passage that decides it; also: a passage that adds to it; said: what a talk said (a talk, never documentation), the latest first. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict: every value with its lines, date and class,
  which value is current and why; the conflicts of this cell close the map.

## `engine-logic.embedded`: Can the Ontology, its functions and models run embedded on a laptop or a device, for tests or at the edge?

- decides: palantir/docs/foundry/superrepo/advanced-workflows.md:111-113 · docs copy, copied 2026-12-05 · § Define seed data
- said (latest): palantir/talks/devcon7/devcon7-06-7iBVrkvlYR4.md:82-84 · talk transcript, devcon7 · § [08:55-10:25] Mimesis and closing · not documented yet
- said: palantir/talks/devcon5/devcon5-06-vckWTAbGly4.md:71-71 · talk transcript, devcon5 · § [02:32-05:09] Demo: the new Foundry CLI and super repo · confirmed by palantir/docs/foundry/superrepo/advanced-workflows.md
- said: palantir/talks/devcon6/devcon6-08-elzenOIEdtI.md:74-74 · talk transcript, devcon6 · § [05:55-08:04] The developer loop: local embedded Ontology, hosting and deployment · confirmed by palantir/docs/foundry/superrepo/advanced-workflows.md
- said: palantir/talks/devcon6/devcon6-08-elzenOIEdtI.md:99-101 · talk transcript, devcon6 · § [15:26-17:24] Status, roadmap and closing · confirmed by palantir/docs/foundry/superrepo/advanced-workflows.md

## `engine-logic.execution-mode`: Should a function run serverless or in a long-lived deployment, and what does each mode allow and cost?

- decides: palantir/docs/foundry/functions/functions-deployed.md:17-17 · docs copy, copied 2026-11-28 · § Choose between deployed and serverless execution modes
- decides: palantir/docs/foundry/functions/functions-deployed.md:19-24 · docs copy, copied 2026-11-28 · § Choose between deployed and serverless execution modes
- decides: palantir/docs/foundry/functions/functions-deployed.md:26-30 · docs copy, copied 2026-11-28 · § Choose between deployed and serverless execution modes
- decides: palantir/docs/foundry/functions/functions-deployed.md:38-40 · docs copy, copied 2026-11-28 · § Architecture
- decides: palantir/docs/foundry/functions/functions-deployed.md:42-42 · docs copy, copied 2026-11-28 · § Architecture
- decides: palantir/docs/foundry/functions/functions-deployed.md:44-44 · docs copy, copied 2026-11-28 · § Architecture
- decides: palantir/docs/foundry/functions/functions-deployed.md:79-79 · docs copy, copied 2026-11-28 · § Deploy a function
- decides: palantir/docs/foundry/functions/language-feature-support.md:48-48 · docs copy, copied 2026-11-28 · § Serverless functions
- decides: palantir/docs/foundry/functions/language-feature-support.md:50-54 · docs copy, copied 2026-11-28 · § Serverless functions
- decides: palantir/docs/foundry/functions/marketplace-functions.md:113-115 · docs copy, copied 2026-11-28 · § How Marketplace applies configuration during installation
- decides: palantir/docs/foundry/functions/python-functions-workshop.md:15-21 · docs copy, copied 2026-12-05 · § Use the Python function in Workshop
- also: palantir/docs/foundry/functions/marketplace-functions.md:121-134 · docs copy, copied 2026-11-28 · § Only one version of a function can be deployed at a time

## `engine-logic.function-configuration`: Does a function's configured timeout or memory carry over to the function's new versions?

- decides: palantir/docs/foundry/functions/manage-functions.md:26-34 · docs copy, copied 2026-11-28 · § Function configuration page
- decides: palantir/docs/foundry/functions/manage-functions.md:40-47 · docs copy, copied 2026-11-28 · § Configuration inheritance

## `engine-logic.function-cost`: What does one execution of a function cost, and how are its compute time and its calls to the Ontology kept low?

- decides: palantir/docs/foundry/functions/optimize-performance.md:13-21 · docs copy, copied 2026-12-05 · § Understand function compute costs
- decides: palantir/docs/foundry/functions/optimize-performance.md:34-40 · docs copy, copied 2026-12-05 · § Use the Performance tab
- decides: palantir/docs/foundry/functions/optimize-performance.md:434-450 · docs copy, copied 2026-12-05 · § Optimizing link traversals
- decides: palantir/docs/foundry/functions/optimize-performance.md:612-615 · docs copy, copied 2026-12-05 · § Understand async operations and resource usage
- decides: palantir/docs/foundry/logic/compute-usage.md:11-11 · docs copy, copied 2026-11-28 · § Compute usage with AIP Logic
- decides: palantir/docs/foundry/logic/compute-usage.md:25-34 · docs copy, copied 2026-11-28 · § LLM block execution
- decides: palantir/docs/foundry/logic/compute-usage.md:50-53 · docs copy, copied 2026-11-28 · § Token usage
- decides: palantir/docs/foundry/logic/compute-usage.md:55-58 · docs copy, copied 2026-11-28 · § Total number of logic block executions
- also: palantir/docs/foundry/logic/compute-usage.md:60-67 · docs copy, copied 2026-11-28 · § Foundry compute
- also: palantir/docs/foundry/ontologies/query-compute-usage.md:137-137 · docs copy, copied 2026-11-28 · § Measuring compute with Object Storage v2 \[Legacy]

## `engine-logic.function-limits`: Which time, memory, threading and object-loading limits bind one execution of a function, and which of them can be configured?

- decides: palantir/docs/foundry/functions/manage-functions.md:70-84 · docs copy, copied 2026-11-28 · § Enforced limits
- decides: palantir/docs/foundry/functions/manage-functions.md:86-100 · docs copy, copied 2026-11-28 · § Memory limit
- decides: palantir/docs/foundry/logic/faq.md:117-117 · docs copy, copied 2026-11-28 · § Why does my function execute successfully in AIP Logic Debugger but fail in Workshop or when called via an API?
- also: palantir/docs/foundry/functions/media.md:460-460 · docs copy, copied 2026-11-28 · § Example: Run page-by-page OCR on a PDF with bounding box output
- also: palantir/docs/foundry/functions/use-functions.md:89-89 · docs copy, copied 2026-12-05 · § Automate
- also: palantir/docs/foundry/functions/webhooks.md:208-210 · docs copy, copied 2026-11-28 · § Limitations
- also: palantir/docs/foundry/logic/faq.md:29-29 · docs copy, copied 2026-11-28 · § How do I reduce my token count?

## `engine-logic.models`: Which models can the Ontology's functions and agents call, external, registered or post-trained, and where do they run?

- decides: palantir/docs/foundry/functions/function-interfaces.md:17-17 · docs copy, copied 2026-11-28 · § Function interfaces
- decides: palantir/docs/foundry/functions/functions-on-models.md:11-11 · docs copy, copied 2026-11-28 · § Functions on models
- decides: palantir/docs/foundry/functions/functions-on-models.md:15-22 · docs copy, copied 2026-11-28 · § Overview
- decides: palantir/docs/foundry/functions/functions-on-models.md:26-26 · docs copy, copied 2026-11-28 · § Import a live deployment in a repository
- decides: palantir/docs/foundry/functions/functions-on-models.md:35-35 · docs copy, copied 2026-11-28 · § Ontology or space-bound functions
- decides: palantir/docs/foundry/functions/functions-on-models.md:39-41 · docs copy, copied 2026-11-28 · § Ontology or space-bound functions
- decides: palantir/docs/foundry/functions/functions-on-models.md:205-205 · docs copy, copied 2026-11-28 · § Migrating model functions to ontology-bound functions
- decides: palantir/docs/foundry/functions/functions-on-models.md:213-215 · docs copy, copied 2026-11-28 · § Migrating model functions to ontology-bound functions
- decides: palantir/docs/foundry/functions/functions-on-models.md:219-220 · docs copy, copied 2026-11-28 · § Performance considerations
- decides: palantir/docs/foundry/functions/functions-on-models.md:222-222 · docs copy, copied 2026-11-28 · § Performance considerations
- decides: palantir/docs/foundry/functions/language-models-legacy.md:19-22 · docs copy, copied 2026-11-28 · § Prerequisites
- decides: palantir/docs/foundry/functions/language-models-legacy.md:92-92 · docs copy, copied 2026-11-28 · § Performance considerations
- decides: palantir/docs/foundry/functions/language-models-python-tsv2.md:44-44 · docs copy, copied 2026-11-28 · § Write a function that uses a language model
- decides: palantir/docs/foundry/functions/language-models.md:167-167 · docs copy, copied 2026-11-28 · § Performance considerations
- also: palantir/docs/foundry/agent-sdk/advanced-customization.md:66-66 · docs copy, copied 2026-11-28 · § Write a custom `LanguageModel`
- also: palantir/docs/foundry/agent-sdk/advanced-customization.md:72-72 · docs copy, copied 2026-11-28 · § Select a model from agent state
- also: palantir/docs/foundry/agent-sdk/customize-agent.md:50-54 · docs copy, copied 2026-11-28 · § Model
- also: palantir/docs/foundry/agents/agent-templates.md:15-21 · docs copy, copied 2026-11-28 · § Supported templates
- also: palantir/docs/foundry/logic/blocks.md:24-28 · docs copy, copied 2026-11-28 · § Use LLM
- also: palantir/docs/foundry/ontology/models.md:22-29 · docs copy, copied 2026-11-20 · § Models in the Ontology
- also: palantir/docs/foundry/ontology/models.md:34-38 · docs copy, copied 2026-11-20 · § Models in the Ontology
- also: palantir/docs/foundry/platform-overview/overview.md:79-79 · docs copy · § Models
- said (latest): palantir/talks/devcon7/devcon7-01-rlfYLQzzrcQ.md:69-69 · talk transcript, devcon7 · § [02:14-02:32] Launch: Regional GPU Hubs and multi-adapter deployments · not documented yet
- said: palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:128-132 · talk transcript, devcon5 · § [10:50-12:44] Security layers around voice agents · not documented yet
- said: palantir/talks/devcon6/devcon6-12-Kr8D6xm14NU.md:44-48 · talk transcript, devcon6 · § [00:01-00:33] Introduction to Registered Models · confirmed by palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md
- said: palantir/talks/devcon6/devcon6-19-U_KHJ5x5-8M.md:43-43 · talk transcript, devcon6 · § [00:25-00:44] Bulk model upgrading · confirmed by palantir/docs/foundry/logic/blocks.md
- said: palantir/talks/devcon7/devcon7-04-qxeQQFSyY6k.md:72-74 · talk transcript, devcon7 · § [04:28-06:18] Post-training in Model Studio and LoRA · not documented yet
- said: palantir/talks/devcon7/devcon7-04-qxeQQFSyY6k.md:110-112 · talk transcript, devcon7 · § [20:10-23:32] Compute: Regional GPU Hubs and Multi-Adapter Deployments · not documented yet

## `engine-logic.pipeline-udf`: How does a function run as a user-defined function in a pipeline, and what may it take, return and reach there?

- decides: palantir/docs/foundry/functions/python-functions-builder.md:17-19 · docs copy, copied 2026-11-28 · § Architecture
- decides: palantir/docs/foundry/functions/python-functions-builder.md:21-39 · docs copy, copied 2026-11-28 · § How Python functions process data
- decides: palantir/docs/foundry/functions/python-functions-builder.md:62-64 · docs copy, copied 2026-11-28 · § Use your function in a Pipeline Builder pipeline
- decides: palantir/docs/foundry/functions/python-functions-builder.md:96-104 · docs copy, copied 2026-11-28 · § External API calls in Pipeline Builder
- decides: palantir/docs/foundry/functions/python-functions-builder.md:106-115 · docs copy, copied 2026-11-28 · § Ontology access in Pipeline Builder
- also: palantir/docs/foundry/functions/python-functions-builder.md:41-43 · docs copy, copied 2026-11-28 · § Return a struct

## `engine-logic.runtime`: What does a function's runtime allow and refuse: which libraries, languages and modes of execution?

- decides: palantir/docs/foundry/functions/add-dependencies.md:17-17 · docs copy, copied 2026-11-28 · § Add npm dependencies
- decides: palantir/docs/foundry/functions/add-dependencies.md:21-21 · docs copy, copied 2026-11-28 · § Enable fetching dependencies from the public npm registry
- decides: palantir/docs/foundry/functions/attachments.md:132-132 · docs copy, copied 2026-11-28 · § File parsing in TypeScript v1
- decides: palantir/docs/foundry/functions/language-feature-support.md:41-41 · docs copy, copied 2026-11-28 · § TypeScript v1 vs. TypeScript v2
- decides: palantir/docs/foundry/functions/language-feature-support.md:43-43 · docs copy, copied 2026-11-28 · § TypeScript v1 vs. TypeScript v2
- decides: palantir/docs/foundry/functions/language-models-python-tsv2.md:46-46 · docs copy, copied 2026-11-28 · § Write a function that uses a language model
- decides: palantir/docs/foundry/functions/manage-functions.md:102-106 · docs copy, copied 2026-11-28 · § Multithreading
- decides: palantir/docs/foundry/functions/typescript-v2-migration.md:433-435 · docs copy, copied 2026-11-28 · § Generate unique IDs for objects
- also: palantir/docs/foundry/functions/platform-sdk.md:25-27 · docs copy, copied 2026-12-05 · § Python version compatibility

## Conflict `engine-logic.compute-modules-release-stage`: The release stage of compute modules.

- Compute modules [Beta] · palantir/docs/foundry/getting-started/application-reference.md:62-62 · undated · docs copy, copied 2026-12-05
- generally available in Foundry · palantir/docs/foundry/announcements/2026-02.md:604-608 · 2026-02-05 · docs copy, copied 2026-12-05
- generally available in Foundry · palantir/docs/foundry/release-notes/2026.md:12866-12872 · 2026-02-05 · docs copy, copied 2026-12-05
- current: generally available (since 2026-02-05). Why: The dated announcement states GA and the compute modules overview page itself carries no beta callout; only the application reference table keeps the [Beta] tag.

## Conflict `engine-logic.python-3-8-failure-date`: The date from which all workflows relying on Python 3.8 or older are no longer supported and fail (the second Python 3.8 deprecation milestone).

- April 1, 2025 · palantir/docs/foundry/release-notes/2024.md:3423-3426 · 2024-09-12 · docs copy, copied 2026-12-05
- April 30, 2025 · palantir/docs/foundry/announcements/2024-09.md:219-222 · 2024-09-12 · docs copy, copied 2026-12-05
- current: unclear. Why: Both are copies of the same 2024-09-12 announcement and neither is marked as a correction; the Python versions page gives only the 2025-01-31 support end.

## Conflict `engine-logic.python-3-9-end-of-support-date`: When Python 3.9 was deprecated (support discontinued) in Foundry.

- planned deprecation of Python 3.9 on October 31, 2025 (with foundry_ml) · palantir/docs/foundry/announcements/2024-02.md:85-89 · 2024-02-22 · docs copy, copied 2026-12-05
- end of life start 2025-10-01; support discontinued 2026-01-31 · palantir/docs/foundry/transforms-python/python-versions.md:30-30 · undated · docs copy, copied 2026-12-05
- no longer supported as of 2026-01-31 · palantir/docs/foundry/transforms-python/python-versions.md:49-49 · undated · docs copy, copied 2026-12-05
- current: support discontinued 2026-01-31. Why: The Python versions page is the maintained schedule and was copied after both dates; the 2024 announcement tied Python 3.9 to the foundry_ml date, which the later table moved.

## Conflict `engine-logic.single-node-vs-spark-threshold`: The data scale above which a Python transform should use Spark instead of a single-node (lightweight) engine.

- single-node below 10 million rows; Spark above 10 million rows · palantir/docs/foundry/code-repositories/create-transforms.md:19-20 · undated · docs copy, copied 2026-12-05
- single-node (Polars, DuckDB) up to 50 GB and 1-200 million rows; Spark above 50 GB / 200 million rows · palantir/docs/foundry/transforms-python/compute-engines.md:109-114 · undated · docs copy, copied 2026-12-05
- lightweight works well up to 200 million rows or 50 GB uncompressed · palantir/docs/foundry/announcements/2025-09.md:170-170 · 2025-09-09 · docs copy, copied 2026-12-05
- current: about 200 million rows or 50 GB uncompressed. Why: The engine-choice reference page and the dated 2025-09 announcement agree on 200 million rows / 50 GB; the template list in Code Repositories keeps an older 10 million rows guide.

## Conflict `engine-logic.subgraphs-release-stage`: The release stage of subgraphs in Pipeline Builder.

- beta; may not be available on your enrollment · palantir/docs/foundry/pipeline-builder/transforms-overview.md:75-78 · undated · docs copy, copied 2026-12-05
- generally available on all enrollments from 2026-10-27 · palantir/docs/foundry/announcements/2026-10.md:152-156 · 2026-10-26 · docs copy, copied 2026-12-05
- generally available on all enrollments from 2026-10-27 · palantir/docs/foundry/release-notes/2026.md:2472-2478 · 2026-10-26 · docs copy, copied 2026-12-05
- current: generally available (from 2026-10-27). Why: The dated announcement and release note state the change to GA; the undated beta callout on the transforms overview was not updated.
