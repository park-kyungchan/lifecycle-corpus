Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/concepts.json, palantir/index/decisions.jsonl, palantir/index/routes.jsonl and palantir/index/conflicts.jsonl; do not edit it by hand.

# Toolchain: logic (`toolchain-logic`)

How a developer knows that the logic works: testing and evaluation suites, and the observability of each execution.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the docs passage that decides it; also: a passage that adds to it; said: what a talk said (a talk, never documentation), the latest first. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict: every value with its lines, date and class,
  which value is current and why; the conflicts of this cell close the map.

## `toolchain-logic.action-metrics`: Which failures and durations of an action type are monitored, and does that monitoring need an action log?

- decides: palantir/docs/foundry/action-types/action-metrics.md:11-14 · docs copy, copied 2026-12-05 · § Action metrics
- decides: palantir/docs/foundry/action-types/action-metrics.md:26-26 · docs copy, copied 2026-12-05 · § Action failure types
- decides: palantir/docs/foundry/action-types/action-metrics.md:28-37 · docs copy, copied 2026-12-05 · § Action failure types
- decides: palantir/docs/foundry/action-types/action-metrics.md:41-41 · docs copy, copied 2026-12-05 · § Permissions
- decides: palantir/docs/foundry/action-types/monitoring.md:15-18 · docs copy, copied 2026-11-28 · § Available monitoring rules
- decides: palantir/docs/foundry/action-types/monitoring.md:35-35 · docs copy, copied 2026-11-28 · § Dynamic scopes

## `toolchain-logic.action-test-run`: How is an action type validated before it is applied: does a test run evaluate its criteria and rules without editing?

- decides: palantir/docs/foundry/action-types/test-run.md:11-11 · docs copy, copied 2026-12-05 · § Test run
- decides: palantir/docs/foundry/action-types/test-run.md:13-15 · docs copy, copied 2026-12-05 · § Test run
- decides: palantir/docs/foundry/action-types/test-run.md:31-31 · docs copy, copied 2026-12-05 · § Run a test
- decides: palantir/docs/foundry/action-types/test-run.md:33-35 · docs copy, copied 2026-12-05 · § Run a test
- decides: palantir/docs/foundry/action-types/test-run.md:43-43 · docs copy, copied 2026-12-05 · § Proposed changes
- decides: palantir/docs/foundry/action-types/test-run.md:64-68 · docs copy, copied 2026-12-05 · § What is skipped during a test run
- decides: palantir/docs/foundry/action-types/test-run.md:72-72 · docs copy, copied 2026-12-05 · § External calls
- decides: palantir/docs/foundry/action-types/test-run.md:74-76 · docs copy, copied 2026-12-05 · § External calls
- decides: palantir/docs/foundry/action-types/test-run.md:80-84 · docs copy, copied 2026-12-05 · § Limitations
- decides: palantir/docs/foundry/ontology-sdk/python-osdk.md:1094-1094 · docs copy, copied 2026-11-28 · § Actions on the Ontology
- also: palantir/docs/foundry/action-types/getting-started.md:82-82 · docs copy, copied 2026-11-28 · § Apply the action
- also: palantir/docs/foundry/action-types/test-run.md:49-53 · docs copy, copied 2026-12-05 · § Details
- also: palantir/docs/foundry/ontology-sdk/typescript-osdk-migration.md:450-453 · docs copy, copied 2026-11-28 · § Action validations and edits

## `toolchain-logic.eval-edits`: How is a function that edits the Ontology evaluated without changing the real Ontology?

- decides: palantir/docs/foundry/aip-evals/ontology-edits.md:15-15 · docs copy, copied 2026-11-20 · § Evaluation functions and Ontology edits
- decides: palantir/docs/foundry/aip-evals/ontology-edits.md:20-22 · docs copy, copied 2026-11-20 · § Evaluation functions and Ontology edits
- decides: palantir/docs/foundry/functions/unit-test-ontology-edits.md:9-11 · docs copy, copied 2026-11-28 · § Verify Ontology edits
- decides: palantir/docs/foundry/functions/unit-test-ontology-edits.md:170-199 · docs copy, copied 2026-11-28 · § Verify no other edits to an object
- also: palantir/docs/foundry/aip-evals/ontology-edits.md:26-26 · docs copy, copied 2026-11-20 · § Created objects
- also: palantir/docs/foundry/aip-evals/ontology-edits.md:69-69 · docs copy, copied 2026-11-20 · § Edited objects
- also: palantir/docs/foundry/aip-evals/ontology-edits.md:92-92 · docs copy, copied 2026-11-20 · § Deleted objects
- also: palantir/docs/foundry/aip-evals/results-dataset.md:15-15 · docs copy, copied 2026-12-05 · § Write run results to a dataset
- said (latest): palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:77-81 · talk transcript, devcon7 · § [03:31-05:54] Sovereignty and platform building blocks · not documented yet
- said: palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:121-127 · talk transcript, devcon7 · § [05:54-12:18] Demo: from production session to a stable eval · confirmed by palantir/docs/foundry/aip-evals/ontology-edits.md
- said: palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:143-153 · talk transcript, devcon7 · § [05:54-12:18] Demo: from production session to a stable eval · not documented yet

## `toolchain-logic.eval-experiment`: How are models and prompts compared for one function: which parameters vary, and how many evaluation runs may one comparison take?

- decides: palantir/docs/foundry/aip-evals/experiments.md:13-13 · docs copy, copied 2026-11-28 · § Run experiments
- decides: palantir/docs/foundry/aip-evals/experiments.md:23-23 · docs copy, copied 2026-11-28 · § Prepare your function
- decides: palantir/docs/foundry/aip-evals/experiments.md:27-27 · docs copy, copied 2026-11-28 · § Prepare your function
- decides: palantir/docs/foundry/aip-evals/experiments.md:39-39 · docs copy, copied 2026-11-28 · § Define your experiment
- decides: palantir/docs/foundry/aip-evals/experiments.md:43-43 · docs copy, copied 2026-11-28 · § Define your experiment
- decides: palantir/docs/foundry/aip-evals/run-suite.md:41-43 · docs copy, copied 2026-12-05 · § Target to test
- also: palantir/docs/foundry/aip-evals/experiments.md:57-59 · docs copy, copied 2026-11-28 · § View and analyze experiment results
- also: palantir/docs/foundry/aip-evals/experiments.md:77-81 · docs copy, copied 2026-11-28 · § Compare test cases

## `toolchain-logic.eval-run`: How should an evaluation suite of an LLM-backed function be run: how many iterations, under whose permissions, and where are its results kept?

- decides: palantir/docs/foundry/aip-evals/getting-started.md:11-11 · docs copy, copied 2026-11-28 · § Evaluation suites for Logic functions
- decides: palantir/docs/foundry/aip-evals/results-dataset.md:15-15 · docs copy, copied 2026-12-05 · § Write run results to a dataset
- decides: palantir/docs/foundry/aip-evals/results-dataset.md:19-21 · docs copy, copied 2026-12-05 · § Write run results to a dataset
- decides: palantir/docs/foundry/aip-evals/run-suite.md:52-54 · docs copy, copied 2026-12-05 · § Execution mode
- decides: palantir/docs/foundry/aip-evals/run-suite.md:54-60 · docs copy, copied 2026-12-05 · § Execution mode
- decides: palantir/docs/foundry/aip-evals/run-suite.md:62-67 · docs copy, copied 2026-12-05 · § Execution mode
- decides: palantir/docs/foundry/aip-evals/run-suite.md:71-73 · docs copy, copied 2026-12-05 · § Number of iterations
- decides: palantir/docs/foundry/aip-evals/run-suite.md:79-81 · docs copy, copied 2026-12-05 · § Test parallelization
- also: palantir/docs/foundry/aip-evals/getting-started.md:54-54 · docs copy, copied 2026-11-28 · § Create an evaluation suite from Logic
- also: palantir/docs/foundry/aip-evals/overview.md:11-11 · docs copy, copied 2026-12-05 · § AIP Evals
- also: palantir/docs/foundry/aip-evals/results-dataset.md:37-37 · docs copy, copied 2026-12-05 · § Configure a run results dataset
- also: palantir/docs/foundry/aip-evals/run-suite.md:27-34 · docs copy, copied 2026-12-05 · § Target to test
- also: palantir/docs/foundry/aip-evals/run-suite.md:87-90 · docs copy, copied 2026-12-05 · § Run metadata
- also: palantir/docs/foundry/logic/faq.md:55-62 · docs copy, copied 2026-11-28 · § How do I improve the performance of an AIP Logic block?

## `toolchain-logic.eval-verdict`: Where do an evaluation suite's cases come from, how does it decide pass or fail, and what must a custom evaluator return?

- decides: palantir/docs/foundry/aip-evals/analyze-run-results.md:58-58 · docs copy, copied 2026-12-05 · § Debug view capabilities
- decides: palantir/docs/foundry/aip-evals/create-suite.md:104-109 · docs copy, copied 2026-12-05 · § Add an evaluator
- decides: palantir/docs/foundry/aip-evals/create-suite.md:136-136 · docs copy, copied 2026-12-05 · § Custom evaluation functions
- decides: palantir/docs/foundry/aip-evals/getting-started.md:42-42 · docs copy, copied 2026-11-28 · § Create an evaluation suite from Logic
- decides: palantir/docs/foundry/aip-evals/getting-started.md:46-46 · docs copy, copied 2026-11-28 · § Create an evaluation suite from Logic
- decides: palantir/docs/foundry/aip-evals/intermediate-parameters.md:30-30 · docs copy, copied 2026-12-05 · § Supported blocks
- decides: palantir/docs/foundry/aip-evals/overview.md:24-32 · docs copy, copied 2026-12-05 · § Core concepts
- also: palantir/docs/foundry/aip-evals/analyze-run-results.md:13-13 · docs copy, copied 2026-12-05 · § Analyze run results
- also: palantir/docs/foundry/aip-evals/analyze-run-results.md:56-56 · docs copy, copied 2026-12-05 · § Debug view capabilities
- also: palantir/docs/foundry/aip-evals/create-suite.md:11-13 · docs copy, copied 2026-12-05 · § Create an evaluation suite
- also: palantir/docs/foundry/aip-evals/create-suite.md:32-34 · docs copy, copied 2026-12-05 · § Additional target functions
- also: palantir/docs/foundry/aip-evals/create-suite.md:45-45 · docs copy, copied 2026-12-05 · § Add test cases
- also: palantir/docs/foundry/aip-evals/create-suite.md:61-61 · docs copy, copied 2026-12-05 · § Manual test cases
- also: palantir/docs/foundry/aip-evals/create-suite.md:62-66 · docs copy, copied 2026-12-05 · § Manual test cases
- also: palantir/docs/foundry/aip-evals/create-suite.md:74-80 · docs copy, copied 2026-12-05 · § Object set test cases
- also: palantir/docs/foundry/aip-evals/create-suite.md:83-85 · docs copy, copied 2026-12-05 · § Evaluators
- also: palantir/docs/foundry/aip-evals/create-suite.md:109-129 · docs copy, copied 2026-12-05 · § Built-in evaluators
- also: palantir/docs/foundry/aip-evals/getting-started.md:19-22 · docs copy, copied 2026-11-28 · § Create an evaluation suite from Logic
- also: palantir/docs/foundry/aip-evals/intermediate-parameters.md:11-13 · docs copy, copied 2026-12-05 · § Use intermediate parameters to evaluate block output
- also: palantir/docs/foundry/aip-evals/metrics-dashboard.md:15-15 · docs copy, copied 2026-12-05 · § Evaluations metrics dashboard
- also: palantir/docs/foundry/aip-evals/overview.md:34-34 · docs copy, copied 2026-12-05 · § Core concepts
- also: palantir/docs/foundry/aip-evals/run-suite.md:75-75 · docs copy, copied 2026-12-05 · § Number of iterations
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:525-531 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs
- also: palantir/docs/foundry/logic/core-concepts.md:30-40 · docs copy, copied 2026-11-20
- also: palantir/docs/foundry/logic/getting-started.md:87-87 · docs copy, copied 2026-11-28 · § Run panel
- said (latest): palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:109-119 · talk transcript, devcon7 · § [05:54-12:18] Demo: from production session to a stable eval · not documented yet

## `toolchain-logic.function-metrics`: Which failures and durations of a function are monitored, for how long, and who may view them?

- decides: palantir/docs/foundry/functions/function-metrics.md:11-14 · docs copy, copied 2026-12-05 · § Function metrics
- decides: palantir/docs/foundry/functions/function-metrics.md:16-16 · docs copy, copied 2026-12-05 · § Function metrics
- decides: palantir/docs/foundry/functions/function-metrics.md:26-37 · docs copy, copied 2026-12-05 · § Function failure types
- decides: palantir/docs/foundry/functions/function-metrics.md:41-41 · docs copy, copied 2026-12-05 · § Set up monitoring alerts
- decides: palantir/docs/foundry/functions/function-metrics.md:45-45 · docs copy, copied 2026-12-05 · § Permissions
- decides: palantir/docs/foundry/functions/instrumentation-telemetry.md:17-17 · docs copy, copied 2026-11-28 · § Supported telemetry types
- decides: palantir/docs/foundry/functions/instrumentation-telemetry.md:29-29 · docs copy, copied 2026-11-28 · § Supported telemetry types
- decides: palantir/docs/foundry/functions/instrumentation-telemetry.md:35-35 · docs copy, copied 2026-11-28 · § Logs
- decides: palantir/docs/foundry/functions/instrumentation-telemetry.md:86-86 · docs copy, copied 2026-11-28 · § Logging best practices
- decides: palantir/docs/foundry/functions/monitoring.md:15-24 · docs copy, copied 2026-11-28 · § Available monitoring rules
- decides: palantir/docs/foundry/logic/logic-metrics.md:11-11 · docs copy, copied 2026-11-28 · § AIP Logic metrics
- decides: palantir/docs/foundry/logic/logic-metrics.md:25-29 · docs copy, copied 2026-11-28 · § AIP Logic metrics
- also: palantir/docs/foundry/functions/monitoring.md:37-41 · docs copy, copied 2026-11-28 · § Dynamic scopes

## `toolchain-logic.function-preview`: Does a function run in live preview behave as its published use does: with whose permissions, on which data?

- decides: palantir/docs/foundry/functions/foo-getting-started.md:106-106 · docs copy, copied 2026-11-28 · § Test in live preview
- decides: palantir/docs/foundry/functions/foo-getting-started.md:118-121 · docs copy, copied 2026-11-28 · § Test in live preview
- decides: palantir/docs/foundry/functions/getting-started.md:52-55 · docs copy, copied 2026-11-28 · § Test in live preview
- decides: palantir/docs/foundry/functions/permissions.md:45-55 · docs copy, copied 2026-12-05 · § Object loading permissions
- decides: palantir/docs/foundry/functions/platform-sdk.md:106-108 · docs copy, copied 2026-12-05 · § Client permissions
- decides: palantir/docs/foundry/logic/faq.md:115-117 · docs copy, copied 2026-11-28 · § Why does my function execute successfully in AIP Logic Debugger but fail in Workshop or when called via an API?
- also: palantir/docs/foundry/functions/navigating-vscode.md:61-67 · docs copy, copied 2026-11-28 · § Preview a function

## `toolchain-logic.function-unit-test`: How is a function unit-tested without the live Ontology: what runs the tests, and how are its objects, searches, edits and users stubbed?

- decides: palantir/docs/foundry/functions/unit-test-dates-timestamps.md:9-17 · docs copy, copied 2026-11-28 · § Mock dates, timestamps, and UUIDs
- decides: palantir/docs/foundry/functions/unit-test-getting-started.md:11-13 · docs copy, copied 2026-11-28 · § Getting started
- decides: palantir/docs/foundry/functions/unit-test-getting-started.md:46-52 · docs copy, copied 2026-11-28 · § Running tests
- decides: palantir/docs/foundry/functions/unit-test-object-searches.md:9-11 · docs copy, copied 2026-11-28 · § Stub object searches and aggregations
- decides: palantir/docs/foundry/functions/unit-test-object-searches.md:49-51 · docs copy, copied 2026-11-28 · § Testing different object sets using stubs
- decides: palantir/docs/foundry/functions/unit-test-stub-objects.md:9-11 · docs copy, copied 2026-11-28 · § Create stub objects
- decides: palantir/docs/foundry/functions/unit-test-users-groups.md:11-13 · docs copy, copied 2026-11-28 · § User mocks
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk-testing.md:15-15 · docs copy, copied 2026-11-28 · § Unit testing TypeScript OSDK code
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk-testing.md:165-169 · docs copy, copied 2026-11-28 · § Basic usage
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk-testing.md:475-477 · docs copy, copied 2026-11-28 · § Reset stubs between tests
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk-testing.md:479-481 · docs copy, copied 2026-11-28 · § Test Foundry Platform APIs with MSW
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk-testing.md:515-515 · docs copy, copied 2026-11-28 · § Set up MSW
- also: palantir/docs/foundry/functions/unit-test-dates-timestamps.md:62-64 · docs copy, copied 2026-11-28 · § Advanced UUID functions
- also: palantir/docs/foundry/functions/unit-test-object-searches.md:66-68 · docs copy, copied 2026-11-28 · § Testing link traversals using stubs
- also: palantir/docs/foundry/functions/unit-test-ontology-edits.md:13-27 · docs copy, copied 2026-11-28 · § Singular and plural verification methods
- also: palantir/docs/foundry/functions/unit-test-ontology-edits.md:224-224 · docs copy, copied 2026-11-28 · § Verify link creation to an object
- also: palantir/docs/foundry/functions/unit-test-users-groups.md:52-54 · docs copy, copied 2026-11-28 · § Group mocks
- also: palantir/docs/foundry/ontology-sdk/typescript-osdk-testing.md:146-146 · docs copy, copied 2026-11-28 · § Arguments
- also: palantir/docs/foundry/ontology-sdk/typescript-osdk-testing.md:275-279 · docs copy, copied 2026-11-28 · § Many-link with an array
- also: palantir/docs/foundry/ontology-sdk/typescript-osdk-testing.md:417-419 · docs copy, copied 2026-11-28 · § Multiple stubs on the same client
- also: palantir/docs/foundry/ontology-sdk/typescript-osdk-testing.md:602-604 · docs copy, copied 2026-11-28 · § Stub a Platform call

## `toolchain-logic.local-preview`: Should code that uses the Ontology be previewed on local seed data or on live objects, and what does each preview mode allow?

- decides: palantir/docs/foundry/superrepo/advanced-workflows.md:83-92 · docs copy, copied 2026-12-05 · § Choose preview data
- decides: palantir/docs/foundry/superrepo/advanced-workflows.md:109-109 · docs copy, copied 2026-12-05 · § Read Foundry data
- decides: palantir/docs/foundry/superrepo/advanced-workflows.md:113-113 · docs copy, copied 2026-12-05 · § Define seed data
- decides: palantir/docs/foundry/superrepo/advanced-workflows.md:124-124 · docs copy, copied 2026-12-05 · § Define seed data
- decides: palantir/docs/foundry/superrepo/advanced-workflows.md:146-150 · docs copy, copied 2026-12-05 · § Define seed data
- decides: palantir/docs/foundry/superrepo/advanced-workflows.md:174-191 · docs copy, copied 2026-12-05 · § Platform API proxy
- also: palantir/docs/foundry/superrepo/advanced-workflows.md:94-105 · docs copy, copied 2026-12-05 · § Read Foundry data

## `toolchain-logic.observability`: How is each agent execution and its Ontology actions traced, inspected and kept as a record?

- decides: palantir/docs/foundry/agents/create-agent.md:110-112 · docs copy, copied 2026-11-28 · § Log and debug the agent
- decides: palantir/docs/foundry/agents/create-agent.md:121-121 · docs copy, copied 2026-11-28 · § Log and debug the agent
- decides: palantir/docs/foundry/logic/execution-mode-settings.md:17-17 · docs copy, copied 2026-11-28 · § User-scoped execution
- decides: palantir/docs/foundry/logic/execution-mode-settings.md:29-31 · docs copy, copied 2026-11-28 · § Run history dataset
- also: palantir/docs/foundry/agent-manager/overview.md:24-27 · docs copy, copied 2026-11-20 · § Agent Manager
- also: palantir/docs/foundry/agent-manager/session-debugging.md:15-23 · docs copy, copied 2026-11-20 · § Investigate a session
- also: palantir/docs/foundry/agents/create-agent.md:114-119 · docs copy, copied 2026-11-28 · § Log and debug the agent
- also: palantir/docs/foundry/ai-fde/security-and-governance.md:53-55 · docs copy, copied 2026-11-20 · § Security and governance
- also: palantir/docs/foundry/aip-evals/analyze-run-results.md:19-19 · docs copy, copied 2026-12-05 · § Test case debug view
- also: palantir/docs/foundry/aip-evals/metrics-dashboard.md:23-23 · docs copy, copied 2026-12-05 · § Evaluations metrics dashboard
- also: palantir/docs/foundry/aip-observability/overview.md:15-15 · docs copy, copied 2026-11-20 · § Ontology and AIP observability
- also: palantir/docs/foundry/aip-observability/overview.md:22-29 · docs copy, copied 2026-11-20 · § Ontology and AIP observability
- also: palantir/docs/foundry/aip-observability/overview.md:34-39 · docs copy, copied 2026-11-20 · § Ontology and AIP observability
- also: palantir/docs/foundry/aip-observability/overview.md:48-52 · docs copy, copied 2026-11-20 · § Monitoring performance and optimization
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:649-666 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs
- also: palantir/docs/foundry/logic/getting-started.md:77-79 · docs copy, copied 2026-11-28 · § Run panel
- also: palantir/docs/foundry/logic/logic-metrics.md:21-23 · docs copy, copied 2026-11-28 · § AIP Logic metrics
- also: palantir/docs/foundry/object-indexing/funnel-batch-pipelines.md:137-145 · docs copy · § Monitor Funnel pipelines
- also: palantir/docs/foundry/object-indexing/funnel-batch-pipelines.md:149-153 · docs copy · § Debug a pipeline
- also: palantir/docs/foundry/ontology/why-ontology.md:79-79 · docs copy, copied 2026-11-20 · § Security
- said (latest): palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:125-129 · talk transcript, devcon7 · § [19:00-22:37] Agent Manager and an Agent SDK agent · confirmed by palantir/docs/foundry/agent-manager/overview.md
- said: palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:114-116 · talk transcript, devcon5 · § [14:22-15:51] Observability in Workflow Builder · confirmed by palantir/docs/foundry/agent-manager/overview.md
- said: palantir/talks/devcon6/devcon6-05-GZHSCMz6Aio.md:62-66 · talk transcript, devcon6 · § [00:00-03:09] What production ready means · confirmed by palantir/docs/foundry/agent-manager/overview.md
- said: palantir/talks/devcon6/devcon6-05-GZHSCMz6Aio.md:71-77 · talk transcript, devcon6 · § [03:09-06:21] Demo: observability in AIP Autopilot · confirmed by palantir/docs/foundry/agent-manager/overview.md
- said: palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:141-141 · talk transcript, devcon7 · § [23:41-25:20] Recap and closing · confirmed by palantir/docs/foundry/agent-manager/overview.md
- said: palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:75-75 · talk transcript, devcon7 · § [03:31-05:54] Sovereignty and platform building blocks · confirmed by palantir/docs/foundry/agent-manager/overview.md

## `toolchain-logic.optimization`: Can an agent be optimized automatically against an objective or its eval suite, and how is a change validated?

- decides: palantir/docs/foundry/aip-evolve/overview.md:11-11 · docs copy, copied 2026-12-05 · § AIP Evolve
- decides: palantir/docs/foundry/aip-evolve/overview.md:31-31 · docs copy, copied 2026-12-05 · § Example workflow
- decides: palantir/docs/foundry/aip-evolve/overview.md:35-35 · docs copy, copied 2026-12-05 · § Example workflow
- also: palantir/docs/foundry/aip-evals/analyze-run-results.md:76-76 · docs copy, copied 2026-12-05 · § Analyze results with AI FDE
- also: palantir/docs/foundry/aip-evals/experiments.md:11-13 · docs copy, copied 2026-11-28 · § Run experiments
- said (latest): palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:165-171 · talk transcript, devcon7 · § [12:18-14:03] AIP Evolve · confirmed by palantir/docs/foundry/aip-evolve/overview.md
- said: palantir/talks/devcon6/devcon6-01-sohHJ-RL7xc.md:62-62 · talk transcript, devcon6 · § [02:05-02:50] AIP Evolve · confirmed by palantir/docs/foundry/aip-evolve/overview.md
- said: palantir/talks/devcon6/devcon6-05-GZHSCMz6Aio.md:91-93 · talk transcript, devcon6 · § [07:37-09:44] Launch of AIP Evolve · confirmed by palantir/docs/foundry/aip-evolve/overview.md
- said: palantir/talks/devcon6/devcon6-05-GZHSCMz6Aio.md:96-102 · talk transcript, devcon6 · § [09:44-12:30] Demo: configuring an Evolve run · confirmed by palantir/docs/foundry/aip-evolve/overview.md
- said: palantir/talks/devcon6/devcon6-05-GZHSCMz6Aio.md:107-115 · talk transcript, devcon6 · § [12:38-15:36] Evolve results · confirmed by palantir/docs/foundry/aip-evolve/overview.md

## `toolchain-logic.sdk-integration-test`: How is code that uses the SDK tested against a local Ontology server with seeded data, and what does such a test not cover?

- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk-integration-testing.md:15-17 · docs copy, copied 2026-11-28 · § Integration testing TypeScript OSDK code
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk-integration-testing.md:120-122 · docs copy, copied 2026-11-28 · § Create and change test data
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk-integration-testing.md:174-174 · docs copy, copied 2026-11-28 · § Create objects and links together
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk-integration-testing.md:196-198 · docs copy, copied 2026-11-28 · § Stub function queries
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk-integration-testing.md:216-220 · docs copy, copied 2026-11-28 · § Keep tests independent
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk-integration-testing.md:222-222 · docs copy, copied 2026-11-28 · § Keep tests independent
- also: palantir/docs/foundry/ontology-sdk/typescript-osdk-integration-testing.md:27-27 · docs copy, copied 2026-11-28 · § Install `@osdk/integration-testing` and prepare your environment
- also: palantir/docs/foundry/ontology-sdk/typescript-osdk-integration-testing.md:124-135 · docs copy, copied 2026-11-28 · § Create and change test data

## `toolchain-logic.staged-write-preview`: Where can a function that writes to the Ontology be previewed before it is published?

- decides: palantir/docs/foundry/functions/python-staged-writes.md:11-14 · docs copy, copied 2026-11-28 · § Staged writes in Python \[Beta]
- decides: palantir/docs/foundry/functions/typescript-v2-staged-writes.md:19-19 · docs copy, copied 2026-11-20 · § Staged writes [Beta]

## `toolchain-logic.type-usage`: How is an object type's use by applications and users measured, so that the impact of a breaking change is known before it is made?

- decides: palantir/docs/foundry/ontology-manager/view-usage.md:15-15 · docs copy, copied 2026-11-28 · § Key terminology
- decides: palantir/docs/foundry/ontology-manager/view-usage.md:16-16 · docs copy, copied 2026-11-28 · § Key terminology
- decides: palantir/docs/foundry/ontology-manager/view-usage.md:24-24 · docs copy, copied 2026-11-28 · § Viewing usage
- decides: palantir/docs/foundry/ontology-manager/view-usage.md:32-32 · docs copy, copied 2026-11-28 · § Viewing usage
- decides: palantir/docs/foundry/ontology-manager/view-usage.md:38-38 · docs copy, copied 2026-11-28 · § Enabling Ontology usage
- also: palantir/docs/foundry/ontology-manager/view-usage.md:42-42 · docs copy, copied 2026-11-28 · § Shared Ontology usage
