Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/concepts.json, palantir/index/decisions.jsonl, palantir/index/routes.jsonl and palantir/index/conflicts.jsonl; do not edit it by hand.

# Agents (`agents`)

How agents work on the Ontology: the agent stack, the tools and context an agent gets, collaboration with humans, and agents that develop on the platform itself.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the docs passage that decides it; also: a passage that adds to it; said: what a talk said (a talk, never documentation), the latest first. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict: every value with its lines, date and class,
  which value is current and why; the conflicts of this cell close the map.

## `agents.agent-design`: What must be decided before an agent is built: its purpose, the minimum data and tools it needs, and what a human reviews?

- decides: palantir/docs/foundry/agents/use-cases.md:13-13 · docs copy, copied 2026-11-28 · § Use cases for pro-code agents

## `agents.approval`: Which operations of an agent need a human's explicit approval?

- decides: palantir/docs/foundry/ai-fde/security-and-governance.md:33-41 · docs copy, copied 2026-11-20 · § Security and governance
- decides: palantir/docs/foundry/palantir-mcp/security.md:73-75 · docs copy, copied 2026-11-28 · § Write access
- said (latest): palantir/talks/devcon6/devcon6-03-ZTw66mjYATo.md:101-107 · talk transcript, devcon6 · § [13:32-17:01] Demo in TypeScript · confirmed by palantir/docs/foundry/ai-fde/security-and-governance.md

## `agents.code-execution`: Should an agent process many objects by running code in a sandbox rather than loading them into its context?

- decides: palantir/docs/foundry/aip-analyst/compute-usage.md:109-110 · docs copy, copied 2026-12-05 · § Integrated tools compared with functions and agents
- also: palantir/docs/foundry/aip-analyst/compute-usage.md:100-105 · docs copy, copied 2026-12-05 · § Integrated tools compared with functions and agents
- said (latest): palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:105-107 · talk transcript, devcon7 · § [10:10-18:52] Improving an agent in Agent Builder · not documented yet

## `agents.durable-execution`: How does a long-running agent survive a crash and resume without repeating a side effect?

- decides: palantir/docs/foundry/aip/agent-stack.md:36-36 · docs copy, copied 2026-11-20 · § Sessions
- decides: palantir/docs/foundry/automate/effect-settings.md:55-65 · docs copy, copied 2026-12-05 · § Execution guarantees
- also: palantir/docs/foundry/agent-sdk/advanced-customization.md:299-301 · docs copy, copied 2026-11-28 · § Custom effects
- said (latest): palantir/talks/devcon6/devcon6-03-ZTw66mjYATo.md:64-64 · talk transcript, devcon6 · § [02:11-05:37] Why agents fail in production · not documented yet
- said: palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:70-72 · talk transcript, devcon5 · § [02:24-04:52] What enterprise automation takes · not documented yet
- said: palantir/talks/devcon6/devcon6-03-ZTw66mjYATo.md:80-84 · talk transcript, devcon6 · § [07:03-10:23] Orchestrator: orchestrator.run and orchestrator.signal · not documented yet

## `agents.feedback-loop`: How does an LLM function learn from human feedback on its earlier recommendations?

- decides: palantir/docs/foundry/logic/faq.md:80-85 · docs copy, copied 2026-11-28 · § How can an LLM “learn” from feedback?

## `agents.handoff`: Should an agent ask a human for input, or hand work to another agent, through objects of the Ontology?

- decides: palantir/docs/foundry/agent-sdk/advanced-customization.md:240-242 · docs copy, copied 2026-11-28 · § Human-in-the-loop tools
- decides: palantir/docs/foundry/agents/publish-and-call.md:42-42 · docs copy, copied 2026-11-28 · § Trigger an agent from Workshop, Ontology SDK, or Ontology actions
- decides: palantir/docs/foundry/aip/agent-stack.md:19-19 · docs copy, copied 2026-11-20 · § The Agent Stack
- said (latest): palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:90-90 · talk transcript, devcon5 · § [07:07-08:59] Feature one: the Ontology as shared substrate · not documented yet
- said: palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:121-121 · talk transcript, devcon5 · § [15:44-16:49] Recap and availability · confirmed by palantir/docs/foundry/aip/agent-stack.md

## `agents.platform-agent-capabilities`: What may an agent that builds on the platform create and change: functions, applications, triggers, pipelines?

- decides: palantir/docs/foundry/palantir-mcp/example-mcp-workflows.md:45-49 · docs copy, copied 2026-11-28 · § Dataset search and creation
- decides: palantir/docs/foundry/palantir-mcp/security.md:77-77 · docs copy, copied 2026-11-28 · § Write access
- also: palantir/docs/foundry/agents/use-cases.md:23-29 · docs copy, copied 2026-11-28 · § Platform resource agents
- also: palantir/docs/foundry/agents/use-cases.md:31-37 · docs copy, copied 2026-11-28 · § Migration agents
- also: palantir/docs/foundry/ai-fde/overview.md:13-13 · docs copy, copied 2026-12-05 · § AI FDE
- also: palantir/docs/foundry/ai-fde/overview.md:40-46 · docs copy, copied 2026-12-05 · § Closed-loop operation
- also: palantir/docs/foundry/ai-fde/overview.md:47-51 · docs copy, copied 2026-12-05 · § Closed-loop operation
- also: palantir/docs/foundry/ai-fde/overview.md:61-70 · docs copy, copied 2026-12-05 · § Capabilities
- also: palantir/docs/foundry/announcements/2026-08.md:21-21 · docs copy, copied 2026-12-05 · § Configure business automation with Automate in AI FDE
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:444-452 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs
- also: palantir/docs/foundry/palantir-mcp/getting-started.md:39-41 · docs copy, copied 2026-11-28 · § Create an Ontology object with notional data
- also: palantir/docs/foundry/palantir-mcp/overview.md:45-45 · docs copy, copied 2026-11-20 · § Build OSDK applications
- said (latest): palantir/talks/devcon7/devcon7-07-8DQPp2hp0xc.md:90-90 · talk transcript, devcon7 · § [15:36-17:22] Pipeline Agents · confirmed by palantir/docs/foundry/announcements/2026-08.md
- said: palantir/talks/devcon5/devcon5-01-V_K0XM3_X94.md:71-71 · talk transcript, devcon5 · § [00:35-00:50] AI FDE and AIP Logic · confirmed by palantir/docs/foundry/ai-fde/overview.md
- said: palantir/talks/devcon5/devcon5-03-pyudERNI1Qo.md:112-114 · talk transcript, devcon5 · § [13:34-15:55] New AI FDE capabilities (slides) · confirmed by palantir/docs/foundry/announcements/2026-08.md
- said: palantir/talks/devcon5/devcon5-03-pyudERNI1Qo.md:116-118 · talk transcript, devcon5 · § [13:34-15:55] New AI FDE capabilities (slides) · confirmed by palantir/docs/foundry/ai-fde/overview.md

## `agents.precomputed`: Do actions in an agent's pre-computed variables run when the prompt does not reference them?

- decides: palantir/docs/foundry/agent-builder/core-concepts.md:27-31 · docs copy, copied 2026-11-20 · § Core concepts
- also: palantir/docs/foundry/agent-builder/getting-started.md:41-41 · docs copy, copied 2026-11-20 · § Pre-computed variables

## `agents.preview`: Does testing an agent in preview change the Ontology's data?

- decides: palantir/docs/foundry/agent-builder/getting-started.md:70-70 · docs copy, copied 2026-11-20 · § Session completion

## `agents.pro-code-agent`: How is an agent written in code published on the Ontology, how is it triggered, and how is its output consumed?

- decides: palantir/docs/foundry/agent-sdk/getting-started.md:19-21 · docs copy, copied 2026-11-28 · § Create an agent repository
- decides: palantir/docs/foundry/agents/create-agent.md:93-95 · docs copy, copied 2026-11-28 · § Step 5: Publish the pro-code agent
- decides: palantir/docs/foundry/agents/create-agent.md:104-108 · docs copy, copied 2026-11-28 · § Step 6: Run the pro-code agent
- decides: palantir/docs/foundry/agents/publish-and-call.md:11-11 · docs copy, copied 2026-11-28 · § Publish and call a pro-code agent
- decides: palantir/docs/foundry/agents/publish-and-call.md:27-29 · docs copy, copied 2026-11-28 · § Trigger a pro-code agent
- decides: palantir/docs/foundry/agents/publish-and-call.md:31-33 · docs copy, copied 2026-11-28 · § Trigger an agent from Automate (recommended)
- decides: palantir/docs/foundry/agents/publish-and-call.md:39-43 · docs copy, copied 2026-11-28 · § Trigger an agent from Workshop, Ontology SDK, or Ontology actions
- decides: palantir/docs/foundry/agents/publish-and-call.md:49-49 · docs copy, copied 2026-11-28 · § Pass arguments to a pro-code agent
- also: palantir/docs/foundry/agents/agent-templates.md:11-11 · docs copy, copied 2026-11-28 · § Pro-code agent templates
- also: palantir/docs/foundry/agents/agent-templates.md:44-48 · docs copy, copied 2026-11-28 · § Project structure
- also: palantir/docs/foundry/agents/agent-templates.md:58-71 · docs copy, copied 2026-11-28 · § Agent arguments
- also: palantir/docs/foundry/agents/create-agent.md:24-29 · docs copy, copied 2026-11-28 · § Step 1: Create the pro-code agent
- also: palantir/docs/foundry/agents/use-cases.md:15-17 · docs copy, copied 2026-11-28 · § Ontology data agents

## `agents.retrieval`: Does an agent's tool need semantic search, and how is a failed retrieval debugged?

- decides: palantir/docs/foundry/ontology/ontology-augmented-generation.md:13-15 · docs copy, copied 2026-12-05 · § Ontology-augmented generation
- decides: palantir/docs/foundry/ontology/ontology-augmented-generation.md:42-53 · docs copy, copied 2026-12-05 · § Advanced retrieval
- also: palantir/docs/foundry/logic/faq.md:78-78 · docs copy, copied 2026-11-28 · § Is it possible to support semantic search workflows using Logic?
- also: palantir/docs/foundry/ontology/ontology-augmented-generation.md:20-25 · docs copy, copied 2026-12-05 · § Basic semantic search
- also: palantir/docs/foundry/ontology/ontology-augmented-generation.md:49-51 · docs copy, copied 2026-12-05 · § HyDE (Hypothetical document embeddings)
- also: palantir/docs/foundry/ontology/ontology-augmented-generation.md:87-87 · docs copy, copied 2026-12-05 · § HyDE (Hypothetical document embeddings)
- also: palantir/docs/foundry/ontology/ontology-augmented-generation.md:113-119 · docs copy, copied 2026-12-05 · § Ranked keyword-based search
- also: palantir/docs/foundry/ontology/ontology-augmented-generation.md:137-145 · docs copy, copied 2026-12-05 · § Query enriching
- also: palantir/docs/foundry/ontology/ontology-augmented-generation.md:223-227 · docs copy, copied 2026-12-05 · § Hybrid search: Combining semantic and keyword search with reciprocal rank fusion (RRF)
- also: palantir/docs/foundry/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow.md:71-71 · docs copy, copied 2026-12-05 · § Use AIP Chatbot (no-code)

## `agents.session-model`: How is an agent's session recorded: as typed context items, events and states rather than free text?

- decides: palantir/docs/foundry/agent-sdk/advanced-customization.md:106-106 · docs copy, copied 2026-11-28 · § Custom context items
- decides: palantir/docs/foundry/agent-sdk/advanced-customization.md:179-179 · docs copy, copied 2026-11-28 · § Tools that update session state
- decides: palantir/docs/foundry/agent-sdk/advanced-customization.md:278-278 · docs copy, copied 2026-11-28 · § State machine
- decides: palantir/docs/foundry/agent-sdk/advanced-customization.md:284-297 · docs copy, copied 2026-11-28 · § Custom events
- decides: palantir/docs/foundry/agent-sdk/customize-agent.md:62-62 · docs copy, copied 2026-11-28 · § Tools
- decides: palantir/docs/foundry/agent-sdk/customize-agent.md:206-215 · docs copy, copied 2026-11-28 · § Agent state and creation arguments
- also: palantir/docs/foundry/agent-builder/core-concepts.md:50-57 · docs copy, copied 2026-11-20 · § Core concepts
- also: palantir/docs/foundry/agent-sdk/advanced-customization.md:11-15 · docs copy, copied 2026-11-28 · § Advanced customization of agents in Agent SDK
- also: palantir/docs/foundry/agent-sdk/advanced-customization.md:31-31 · docs copy, copied 2026-11-28 · § Dynamic system prompt
- also: palantir/docs/foundry/agent-sdk/getting-started.md:62-64 · docs copy, copied 2026-11-28 · § Run a session
- also: palantir/docs/foundry/aip/agent-stack.md:34-36 · docs copy, copied 2026-11-20 · § Sessions
- also: palantir/docs/foundry/aip/agent-stack.md:44-46 · docs copy, copied 2026-11-20 · § Context items
- also: palantir/docs/foundry/aip/agent-stack.md:54-56 · docs copy, copied 2026-11-20 · § Events and state transitions
- said (latest): palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:77-79 · talk transcript, devcon7 · § [04:01-06:55] The Agent Stack architecture · confirmed by palantir/docs/foundry/aip/agent-stack.md
- said: palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:70-70 · talk transcript, devcon6 · § [05:40-11:39] Demo 1 and primitives · confirmed by palantir/docs/foundry/aip/agent-stack.md
- said: palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:79-79 · talk transcript, devcon6 · § [11:39-18:13] Demo 2: approval, typed rendering, incoming data · confirmed by palantir/docs/foundry/aip/agent-stack.md
- said: palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:91-93 · talk transcript, devcon7 · § [06:55-10:10] Demo: Agent Air rebooking app · confirmed by palantir/docs/foundry/aip/agent-stack.md

## `agents.stack`: Which layers make up the agent stack, and what must an agent runtime give beyond a model calling tools in a loop?

- decides: palantir/docs/foundry/aip/agent-stack.md:17-21 · docs copy, copied 2026-11-20 · § The Agent Stack
- decides: palantir/docs/foundry/aip/agent-stack.md:30-56 · docs copy, copied 2026-11-20 · § The Agent Stack
- also: palantir/docs/foundry/agent-builder/getting-started.md:75-80 · docs copy, copied 2026-11-20 · § Session completion
- also: palantir/docs/foundry/agent-builder/overview.md:19-19 · docs copy, copied 2026-11-20 · § Agent Builder
- also: palantir/docs/foundry/agent-sdk/advanced-customization.md:282-282 · docs copy, copied 2026-11-28 · § State machine
- also: palantir/docs/foundry/agent-sdk/customize-agent.md:11-11 · docs copy, copied 2026-11-28 · § Customize agents with Agent SDK
- also: palantir/docs/foundry/agent-sdk/overview.md:15-17 · docs copy, copied 2026-11-20 · § Agent SDK
- also: palantir/docs/foundry/agent-sdk/overview.md:24-27 · docs copy, copied 2026-11-20 · § Agent SDK
- also: palantir/docs/foundry/agents/overview.md:11-15 · docs copy, copied 2026-11-19 · § Pro-code agents
- also: palantir/docs/foundry/agents/overview.md:17-25 · docs copy, copied 2026-11-19 · § How pro-code agents work
- also: palantir/docs/foundry/aip/agent-stack.md:65-73 · docs copy, copied 2026-11-20 · § Events and state transitions
- also: palantir/docs/foundry/aip/agent-stack.md:95-103 · docs copy, copied 2026-11-20 · § Events and state transitions
- also: palantir/docs/foundry/aip/overview.md:17-17 · docs copy · § AIP overview
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:499-503 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs
- said (latest): palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:63-63 · talk transcript, devcon7 · § [00:10-04:01] Launch and the five lessons · confirmed by palantir/docs/foundry/aip/agent-stack.md
- said: palantir/talks/devcon6/devcon6-01-sohHJ-RL7xc.md:48-50 · talk transcript, devcon6 · § [00:06-01:23] Agent trust and Orchestrator · not documented yet
- said: palantir/talks/devcon6/devcon6-02-6_6OvDIET_w.md:68-70 · talk transcript, devcon6 · § [06:00-07:18] Durable execution and other challenges · not documented yet
- said: palantir/talks/devcon6/devcon6-02-6_6OvDIET_w.md:73-75 · talk transcript, devcon6 · § [07:18-09:30] Launching the Agent Stack · not documented yet
- said: palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:55-55 · talk transcript, devcon6 · § [01:10-05:40] Lessons learned at the agent design layer · confirmed by palantir/docs/foundry/aip/agent-stack.md
- said: palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:86-90 · talk transcript, devcon6 · § [18:13-19:50] Recap and what is coming · not documented yet
- said: palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:65-69 · talk transcript, devcon7 · § [00:10-04:01] Launch and the five lessons · confirmed by palantir/docs/foundry/aip/agent-stack.md
- said: palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:75-75 · talk transcript, devcon7 · § [04:01-06:55] The Agent Stack architecture · not documented yet
- said: palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:133-135 · talk transcript, devcon7 · § [22:37-23:41] Integrations and adapters for existing SDKs · confirmed by palantir/docs/foundry/aip/agent-stack.md

## `agents.stage-for-review`: Should an automated change apply at once or be staged for a human's review, and what is decided first?

- decides: palantir/docs/foundry/automate/overview.md:30-30 · docs copy, copied 2026-11-20 · § Automate
- decides: palantir/docs/foundry/logic/aip-logic-integration-automate.md:32-32 · docs copy, copied 2026-11-20 · § AIP Logic integration with Automate
- decides: palantir/docs/foundry/logic/aip-logic-integration-automate.md:79-81 · docs copy, copied 2026-11-20 · § Why can I not see any proposals?
- also: palantir/docs/foundry/aip/aip-features.md:79-79 · docs copy, copied 2026-12-05 · § Automate
- also: palantir/docs/foundry/logic/aip-logic-integration-automate.md:25-30 · docs copy, copied 2026-11-20 · § AIP Logic integration with Automate
- also: palantir/docs/foundry/logic/aip-logic-integration-automate.md:57-72 · docs copy, copied 2026-11-20 · § AIP Logic integration with Automate
- also: palantir/docs/foundry/ontology/why-ontology.md:122-124 · docs copy, copied 2026-11-20 · § Executing decisions and taking action
- also: palantir/docs/foundry/platform-overview/overview.md:109-109 · docs copy · § Actions
- also: palantir/writing/blog/connecting-agents-to-decisions-277dee8ddb40.md:124-126 · publisher writing: blog, copied 2026-11-20 · § Connecting Agents to Decisions
- also: palantir/writing/blog/connecting-ai-to-decisions-with-the-palantir-ontology-c73f7b0a1a72.md:54-56 · publisher writing: blog, copied 2026-11-20 · § **Action**
- also: palantir/writing/blog/connecting-ai-to-decisions-with-the-palantir-ontology-c73f7b0a1a72.md:114-116 · publisher writing: blog, copied 2026-11-20 · § **Action**
- said (latest): palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:68-68 · talk transcript, devcon6 · § [05:40-11:39] Demo 1 and primitives · confirmed by palantir/docs/foundry/automate/overview.md
- said: palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:75-77 · talk transcript, devcon6 · § [11:39-18:13] Demo 2: approval, typed rendering, incoming data · confirmed by palantir/docs/foundry/automate/overview.md
- said: palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:83-83 · talk transcript, devcon6 · § [11:39-18:13] Demo 2: approval, typed rendering, incoming data · confirmed by palantir/docs/foundry/aip/agent-stack.md
- said: palantir/talks/devcon6/devcon6-07-mZcpr3vX_XY.md:88-96 · talk transcript, devcon6 · § [06:46-10:04] Demo: scenario agent after a vessel delay · confirmed by palantir/docs/foundry/platform-overview/overview.md

## `agents.suspend-await`: How does an agent wait hours or weeks for a human, an event or an object's state without holding resources?

- decides: palantir/docs/foundry/agent-sdk/advanced-customization.md:127-127 · docs copy, copied 2026-11-28 · § Custom context items
- decides: palantir/docs/foundry/agent-sdk/advanced-customization.md:240-242 · docs copy, copied 2026-11-28 · § Human-in-the-loop tools
- also: palantir/docs/foundry/agent-sdk/advanced-customization.md:183-187 · docs copy, copied 2026-11-28 · § Custom tool loading UI
- said (latest): palantir/talks/devcon6/devcon6-03-ZTw66mjYATo.md:86-86 · talk transcript, devcon6 · § [07:03-10:23] Orchestrator: orchestrator.run and orchestrator.signal · not documented yet
- said: palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:74-76 · talk transcript, devcon5 · § [02:24-04:52] What enterprise automation takes · confirmed by palantir/docs/foundry/agent-sdk/advanced-customization.md
- said: palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:102-102 · talk transcript, devcon5 · § [10:23-11:32] Feature two: suspend on an Ontological condition · not documented yet
- said: palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:104-104 · talk transcript, devcon5 · § [10:23-11:32] Feature two: suspend on an Ontological condition · not documented yet
- said: palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:109-111 · talk transcript, devcon5 · § [11:32-14:22] Resuming, long-running and durable executions, and the approval · confirmed by palantir/docs/foundry/agent-sdk/advanced-customization.md
- said: palantir/talks/devcon6/devcon6-03-ZTw66mjYATo.md:92-96 · talk transcript, devcon6 · § [11:37-13:32] Architecture · not documented yet
- said: palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:57-59 · talk transcript, devcon6 · § [01:10-05:40] Lessons learned at the agent design layer · confirmed by palantir/docs/foundry/agent-sdk/advanced-customization.md

## `agents.tool-discovery`: Should an agent see every tool at start or discover tools by search, and does a hidden tool stay callable and restricted?

- decides: palantir/docs/foundry/palantir-mcp/available-tools.md:199-201 · docs copy, copied 2026-11-28 · § Tool discovery
- decides: palantir/docs/foundry/palantir-mcp/tool-search.md:11-11 · docs copy, copied 2026-11-28 · § Tool search
- decides: palantir/docs/foundry/palantir-mcp/tool-search.md:26-26 · docs copy, copied 2026-11-28 · § How tool search works
- decides: palantir/docs/foundry/palantir-mcp/tool-search.md:28-30 · docs copy, copied 2026-11-28 · § How tool search works
- decides: palantir/docs/foundry/palantir-mcp/tool-search.md:36-43 · docs copy, copied 2026-11-28 · § Disable tool search
- also: palantir/docs/foundry/agents/agent-templates.md:50-50 · docs copy, copied 2026-11-28 · § Project structure
- also: palantir/docs/foundry/palantir-mcp/getting-started.md:62-62 · docs copy, copied 2026-11-28 · § Ask what tools are available
- also: palantir/docs/foundry/palantir-mcp/installation.md:21-21 · docs copy, copied 2026-11-28 · § Installation
- also: palantir/docs/foundry/palantir-mcp/tool-search.md:13-24 · docs copy, copied 2026-11-28 · § How tool search works

## `agents.tools`: Which tools should an agent get over the Ontology: actions, fixed queries, SQL or code, and how are they typed?

- decides: palantir/docs/foundry/agent-sdk/customize-agent.md:60-62 · docs copy, copied 2026-11-28 · § Tools
- decides: palantir/docs/foundry/agents/agent-templates.md:247-249 · docs copy, copied 2026-11-28 · § Ontology MCP
- decides: palantir/docs/foundry/logic/blocks.md:44-44 · docs copy, copied 2026-11-28 · § Tools
- also: palantir/docs/foundry/agent-builder/core-concepts.md:43-45 · docs copy, copied 2026-11-20 · § Core concepts
- also: palantir/docs/foundry/agent-builder/getting-started.md:47-47 · docs copy, copied 2026-11-20 · § Tools
- also: palantir/docs/foundry/agent-builder/overview.md:24-42 · docs copy, copied 2026-11-20 · § Agent Builder
- also: palantir/docs/foundry/agent-sdk/advanced-customization.md:133-133 · docs copy, copied 2026-11-28 · § Dynamic tools
- also: palantir/docs/foundry/agent-sdk/customize-agent.md:97-97 · docs copy, copied 2026-11-28 · § Tools
- also: palantir/docs/foundry/agents/build-agent-continue.md:49-49 · docs copy, copied 2026-11-28 · § Manage the SDK and OMCP scope
- also: palantir/docs/foundry/chatbot-studio/tools.md:22-30 · docs copy, copied 2026-11-20 · § Tools
- also: palantir/docs/foundry/chatbot-studio/tools.md:37-38 · docs copy, copied 2026-11-20 · § Tools
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:492-494 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs
- also: palantir/docs/foundry/logic/blocks.md:77-79 · docs copy, copied 2026-11-28 · § Query objects
- also: palantir/docs/foundry/logic/faq.md:109-111 · docs copy, copied 2026-11-28 · § Can I configure how many objects my tools give to the LLM blocks?
- also: palantir/docs/foundry/ontology-mcp/debugging-with-mcp-inspector.md:31-33 · docs copy, copied 2026-12-05 · § List available tools
- also: palantir/docs/foundry/ontology-mcp/getting-started.md:22-22 · docs copy, copied 2026-12-05 · § Getting started
- also: palantir/docs/foundry/ontology-mcp/mcp-tools-and-agent-configuration.md:11-13 · docs copy, copied 2026-11-19 · § Action tool description
- also: palantir/docs/foundry/ontology-mcp/mcp-tools-and-agent-configuration.md:17-21 · docs copy, copied 2026-11-19 · § Using Ontology MCP with Claude skills
- also: palantir/docs/foundry/ontology-mcp/sample-architecture.md:32-38 · docs copy, copied 2026-11-19 · § Tools exposed through Ontology MCP
- also: palantir/docs/foundry/ontology-mcp/sample-architecture.md:40-42 · docs copy, copied 2026-11-19 · § Agents as tools
- also: palantir/docs/foundry/palantir-mcp/available-tools.md:13-20 · docs copy, copied 2026-11-28 · § Tool availability
- also: palantir/docs/foundry/palantir-mcp/available-tools.md:102-108 · docs copy, copied 2026-11-28 · § Object set tools
- also: palantir/docs/foundry/palantir-mcp/example-mcp-workflows.md:74-76 · docs copy, copied 2026-11-28 · § Ontology exploration
- also: palantir/writing/blog/connecting-agents-to-decisions-277dee8ddb40.md:116-118 · publisher writing: blog, copied 2026-11-20 · § Connecting Agents to Decisions
- said (latest): palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:101-103 · talk transcript, devcon7 · § [10:10-18:52] Improving an agent in Agent Builder · confirmed by palantir/docs/foundry/agent-builder/core-concepts.md
- said: palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:82-82 · talk transcript, devcon5 · § [05:23-06:39] Fast by design, Furnace, and agents · confirmed by palantir/docs/foundry/agent-builder/core-concepts.md
- said: palantir/talks/devcon6/devcon6-02-6_6OvDIET_w.md:51-53 · talk transcript, devcon6 · § [00:46-03:14] Building a trivial agent and why it gets complex · confirmed by palantir/docs/foundry/agent-builder/core-concepts.md
- said: palantir/talks/devcon6/devcon6-02-6_6OvDIET_w.md:60-62 · talk transcript, devcon6 · § [03:14-05:27] Front ends, trust and structured sessions · confirmed by palantir/docs/foundry/agent-builder/core-concepts.md
- said: palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:66-66 · talk transcript, devcon6 · § [05:40-11:39] Demo 1 and primitives · confirmed by palantir/docs/foundry/agent-builder/core-concepts.md
- said: palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:111-115 · talk transcript, devcon7 · § [10:10-18:52] Improving an agent in Agent Builder · not documented yet

## Conflict `agents.chatbot-studio-release-stage`: The release stage of AIP Chatbot Studio (formerly AIP Agent Studio).

- Chatbot Studio (formerly Agent Studio) [Beta] · palantir/docs/foundry/workshop/concepts-events.md:125-125 · undated · docs copy, copied 2026-12-05
- AIP Agent Studio generally available the week of May 5, 2025 · palantir/docs/foundry/announcements/2025-04.md:272-274 · 2025-04-22 · docs copy, copied 2026-12-05
- AIP Agent Studio [GA], generally available the week of May 5 · palantir/docs/foundry/release-notes/2025.md:7222-7228 · 2025-04-22 · docs copy, copied 2026-12-05
- current: generally available (since the week of 2025-05-05). Why: The dated GA announcement, re-annotated after the April 2026 rename, outranks the undated [Beta] tag left in the Workshop events page.

## Conflict `agents.chatbot-studio-rename-target`: The name AIP Agent Studio was given in the rename of the week of April 27, 2026.

- renamed AIP Agent Studio (same name) · palantir/docs/foundry/announcements/2024-10.md:442-446 · 2024-10-01 · docs copy, copied 2026-12-05
- renamed AIP Chatbot Studio · palantir/docs/foundry/announcements/2024-11.md:389-391 · 2024-11-07 · docs copy, copied 2026-12-05
- AIP Chatbot Studio, previously known as AIP Agent Studio · palantir/docs/foundry/chatbot-studio/overview.md:9-11 · undated · docs copy, copied 2026-12-05
- current: AIP Chatbot Studio. Why: Every other rename note and the product overview say AIP Chatbot Studio; the 2024-10 note under the AIP Terminal item repeats the old name, a publisher typo.
