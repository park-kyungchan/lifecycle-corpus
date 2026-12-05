Rendered by `python3 -I -B ci/check_palantir.py --render` from the front matter of the session files under palantir/talks/ and from palantir/index/routes.jsonl; do not edit it by hand.

# Palantir: what was said, by event

From the newest event: its session files, then the routes of role said by cell, each with the documentation that confirms it.

## platforms-aip

| File | Title | Session type | Duration |
| --- | --- | --- | --- |
| palantir/talks/platforms-aip/platforms-aip-02-vSJ5H00V7Es.md | Building with Palantir AIP: the Ontology Software Development Kit | demo | 16:02 |

### Said, by cell

No route of role said yet.

## developers

| File | Title | Session type | Duration |
| --- | --- | --- | --- |
| palantir/talks/developers/developers-01-8aBPbQgqU5U.md | Pipeline Monitoring \| How to Start Monitoring Data Health in Palantir Foundry | tutorial | 5:58 |
| palantir/talks/developers/developers-02-GONnAl2wwvw.md | Foundry Reference Project \| Ontology | tutorial | 10:04 |
| palantir/talks/developers/developers-03-GUP99JByHxQ.md | Quiver \| How to Build an Analysis in Palantir Foundry | tutorial | 7:11 |
| palantir/talks/developers/developers-04-R8LVvy4v7Es.md | Code Repositories \| How to Write Incremental Data Transforms in Palantir Foundry | tutorial | 8:19 |
| palantir/talks/developers/developers-05-l5cfAEUiyV4.md | Foundry Reference Project \|  Structure | tutorial | 8:19 |

### Said, by cell

No route of role said yet.

## devcon7

| File | Title | Session type | Duration |
| --- | --- | --- | --- |
| palantir/talks/devcon7/devcon7-01-rlfYLQzzrcQ.md | Beating the Frontier with Sovereign AI \| DevCon 7 | hype-reel | 4:29 |
| palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md | Agent Stack \| DevCon 7 | product-launch | 25:20 |
| palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md | Own Your Evals \| DevCon 7 | deep-dive | 15:07 |
| palantir/talks/devcon7/devcon7-04-qxeQQFSyY6k.md | Training & Compute Primitives \| DevCon 7 | product-launch | 27:17 |
| palantir/talks/devcon7/devcon7-05--DwUZpvHjsg.md | Fine-Tuning x McCarthy for Improved Cost Certainty \| DevCon 7 | code-in-prod | 9:22 |
| palantir/talks/devcon7/devcon7-06-7iBVrkvlYR4.md | Embedding LLMs at the Edge x HD Hyundai for Sea Trials \| DevCon 7 | code-in-prod | 10:25 |
| palantir/talks/devcon7/devcon7-07-8DQPp2hp0xc.md | Data Sovereignty with Multi-Modal Data Plane \| DevCon 7 | product-launch | 21:15 |

### Said, by cell

#### Why the Ontology (`why`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `why.operating-layer`: Where does the Ontology sit for humans and agents: the layer on which decisions are made, acted on and recorded? | palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:83-91 | palantir/docs/foundry/architecture-center/ontology-system.md |

#### Language: action (`language-action`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `language-action.automation`: What can start an automation, a condition on objects or on time, and which effects may it run? | palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:121-123 | palantir/docs/foundry/aip/agent-stack.md |

#### Engine: data (`engine-data`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `engine-data.data-plane`: Which guarantees hold for the data beneath the Ontology when it is stored or computed on an external platform? | palantir/talks/devcon7/devcon7-07-8DQPp2hp0xc.md:51-53 | palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md |

#### Engine: logic (`engine-logic`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `engine-logic.embedded`: Can the Ontology, its functions and models run embedded on a laptop or a device, for tests or at the edge? | palantir/talks/devcon7/devcon7-06-7iBVrkvlYR4.md:82-84 | not documented yet |
| `engine-logic.models`: Which models can the Ontology's functions and agents call, external, registered or post-trained, and where do they run? | palantir/talks/devcon7/devcon7-01-rlfYLQzzrcQ.md:69-69 | not documented yet |
| `engine-logic.models`: Which models can the Ontology's functions and agents call, external, registered or post-trained, and where do they run? | palantir/talks/devcon7/devcon7-04-qxeQQFSyY6k.md:72-74 | not documented yet |
| `engine-logic.models`: Which models can the Ontology's functions and agents call, external, registered or post-trained, and where do they run? | palantir/talks/devcon7/devcon7-04-qxeQQFSyY6k.md:110-112 | not documented yet |

#### Toolchain: logic (`toolchain-logic`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `toolchain-logic.eval-edits`: How is a function that edits the Ontology evaluated without changing the real Ontology? | palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:77-81 | not documented yet |
| `toolchain-logic.eval-edits`: How is a function that edits the Ontology evaluated without changing the real Ontology? | palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:121-127 | palantir/docs/foundry/aip-evals/ontology-edits.md |
| `toolchain-logic.eval-edits`: How is a function that edits the Ontology evaluated without changing the real Ontology? | palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:143-153 | not documented yet |
| `toolchain-logic.eval-verdict`: Where do an evaluation suite's cases come from, how does it decide pass or fail, and what must a custom evaluator return? | palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:109-119 | not documented yet |
| `toolchain-logic.observability`: How is each agent execution and its Ontology actions traced, inspected and kept as a record? | palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:125-129 | palantir/docs/foundry/agent-manager/overview.md |
| `toolchain-logic.observability`: How is each agent execution and its Ontology actions traced, inspected and kept as a record? | palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:141-141 | palantir/docs/foundry/agent-manager/overview.md |
| `toolchain-logic.observability`: How is each agent execution and its Ontology actions traced, inspected and kept as a record? | palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:75-75 | palantir/docs/foundry/agent-manager/overview.md |
| `toolchain-logic.optimization`: Can an agent be optimized automatically against an objective or its eval suite, and how is a change validated? | palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:165-171 | palantir/docs/foundry/aip-evolve/overview.md |

#### Agents (`agents`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `agents.code-execution`: Should an agent process many objects by running code in a sandbox rather than loading them into its context? | palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:105-107 | not documented yet |
| `agents.platform-agent-capabilities`: What may an agent that builds on the platform create and change: functions, applications, triggers, pipelines? | palantir/talks/devcon7/devcon7-07-8DQPp2hp0xc.md:90-90 | palantir/docs/foundry/announcements/2026-08.md |
| `agents.session-model`: How is an agent's session recorded: as typed context items, events and states rather than free text? | palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:77-79 | palantir/docs/foundry/aip/agent-stack.md |
| `agents.session-model`: How is an agent's session recorded: as typed context items, events and states rather than free text? | palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:91-93 | palantir/docs/foundry/aip/agent-stack.md |
| `agents.stack`: Which layers make up the agent stack, and what must an agent runtime give beyond a model calling tools in a loop? | palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:63-63 | palantir/docs/foundry/aip/agent-stack.md |
| `agents.stack`: Which layers make up the agent stack, and what must an agent runtime give beyond a model calling tools in a loop? | palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:65-69 | palantir/docs/foundry/aip/agent-stack.md |
| `agents.stack`: Which layers make up the agent stack, and what must an agent runtime give beyond a model calling tools in a loop? | palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:75-75 | not documented yet |
| `agents.stack`: Which layers make up the agent stack, and what must an agent runtime give beyond a model calling tools in a loop? | palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:133-135 | palantir/docs/foundry/aip/agent-stack.md |
| `agents.tools`: Which tools should an agent get over the Ontology: actions, fixed queries, SQL or code, and how are they typed? | palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:101-103 | palantir/docs/foundry/agent-builder/core-concepts.md |
| `agents.tools`: Which tools should an agent get over the Ontology: actions, fixed queries, SQL or code, and how are they typed? | palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:111-115 | not documented yet |

## devcon6

| File | Title | Session type | Duration |
| --- | --- | --- | --- |
| palantir/talks/devcon6/devcon6-01-sohHJ-RL7xc.md | Agents That Do Real Work \| Hype Reel \| DevCon 6 | hype-reel | 4:08 |
| palantir/talks/devcon6/devcon6-02-6_6OvDIET_w.md | Ankit Shankar Opening Remarks \| DevCon 6 | keynote | 9:30 |
| palantir/talks/devcon6/devcon6-03-ZTw66mjYATo.md | Product Launch: Agent Infrastructure Layer: Orchestrator \| DevCon 6 | product-launch | 17:30 |
| palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md | Product Launch: Agent Engine \| DevCon 6 | product-launch | 19:50 |
| palantir/talks/devcon6/devcon6-05-GZHSCMz6Aio.md | Product Launch: Agent Observability & Optimization \| DevCon 6 | product-launch | 16:16 |
| palantir/talks/devcon6/devcon6-06-WLleqr4GEAw.md | Code in Prod: AIP Evolve x Tampa General Hospital for Optimized Care \| DevCon 6 | code-in-prod | 14:53 |
| palantir/talks/devcon6/devcon6-07-mZcpr3vX_XY.md | Code in Prod: Scenario Agents x HD Hyundai Oilbank for Blending Disruptions \| DevCon 6 | code-in-prod | 12:06 |
| palantir/talks/devcon6/devcon6-08-elzenOIEdtI.md | Product Launch: DevX: SuperRepo & Agent Development \| DevCon 6 | product-launch | 17:24 |
| palantir/talks/devcon6/devcon6-09-hymyfucOgSo.md | Deep Dive: Security Forge: Wielding Agents for Defensive Cyber | deep-dive | 14:49 |
| palantir/talks/devcon6/devcon6-10-IDZVaKc6MGQ.md | Code in Prod: Apollo x NVIDIA for Sovereign AI | code-in-prod | 14:40 |
| palantir/talks/devcon6/devcon6-11-O7aeOmnbCuo.md | Deep Dive: Design Patterns for Human-Agent Collaboration | deep-dive | 16:52 |
| palantir/talks/devcon6/devcon6-12-Kr8D6xm14NU.md | Feature Release: Bring Your Own Model to AIP with Registered Models | feature-release | 1:55 |
| palantir/talks/devcon6/devcon6-13-R-JBTgydLy0.md | Feature Release: SQL Studio, Incremental Job Debugging & Time Travel in the Data Plane | feature-release | 1:43 |
| palantir/talks/devcon6/devcon6-14-QILBZl9XUmc.md | Feature Release: Code Execution for AIP Agents | feature-release | 1:03 |
| palantir/talks/devcon6/devcon6-15-Czuw6QT16ws.md | Feature Release: Native SQL, Widget Controls & Visual Rebasing in Workshop | feature-release | 1:11 |
| palantir/talks/devcon6/devcon6-16--QAUe2SoJFs.md | Feature Release: Interfaces in Workshop | feature-release | 1:03 |
| palantir/talks/devcon6/devcon6-17-hFbogwIcuEk.md | Feature Release: Query the Ontology Directly in Ontology SQL | feature-release | 1:01 |
| palantir/talks/devcon6/devcon6-18-0oIygFB-014.md | Feature Release: LLM Evals in Pipeline Builder | feature-release | 2:02 |
| palantir/talks/devcon6/devcon6-19-U_KHJ5x5-8M.md | Feature Release: Global Branching & Bulk Model Migration in Workflow Lineage | feature-release | 1:08 |
| palantir/talks/devcon6/devcon6-20-zDxL3OHLpqM.md | Feature Release: Text Extract in AIP Workflow Optimization | feature-release | 0:44 |
| palantir/talks/devcon6/devcon6-21-4aIIO8lBtC4.md | Startup Fellowship 002: Infiltrate Bio | startup-fellowship | 5:57 |
| palantir/talks/devcon6/devcon6-22-0OVIL8Yb4dA.md | Startup Fellowship 002: Antonine \| DevCon 6 | startup-fellowship | 5:31 |
| palantir/talks/devcon6/devcon6-23-g7HncApSIR0.md | Startup Fellowship 002: Monq \| DevCon 6 | startup-fellowship | 7:36 |
| palantir/talks/devcon6/devcon6-24-quawnFQ0V-o.md | Startup Fellowship 002: Balto Energy \| DevCon 6 | startup-fellowship | 7:30 |
| palantir/talks/devcon6/devcon6-25-WmHu-sO42fk.md | Startup Fellowship 002: Elmeeda \| DevCon 6 | startup-fellowship | 6:19 |

### Said, by cell

#### Language: data (`language-data`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `language-data.interface`: What is an interface, and how does it differ from an object type? | palantir/talks/devcon6/devcon6-16--QAUe2SoJFs.md:40-40 | palantir/docs/foundry/ontology/core-concepts.md |
| `language-data.interface-unsupported`: Should an interface be defined where a tool does not yet support interfaces? | palantir/talks/devcon6/devcon6-16--QAUe2SoJFs.md:44-44 | palantir/docs/foundry/interfaces/interface-overview.md |
| `language-data.interface-unsupported`: Should an interface be defined where a tool does not yet support interfaces? | palantir/talks/devcon6/devcon6-16--QAUe2SoJFs.md:48-48 | not documented yet |

#### Language: logic (`language-logic`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `language-logic.function-on-scenario`: Does a function read and edit a scenario as it does the main Ontology? | palantir/talks/devcon6/devcon6-07-mZcpr3vX_XY.md:101-103 | palantir/docs/foundry/ontology/overview-ontology-scenario.md |
| `language-logic.scenario`: What is a scenario for, and is it a way to version the Ontology's data? | palantir/talks/devcon6/devcon6-07-mZcpr3vX_XY.md:55-55 | palantir/docs/foundry/ontology/overview-ontology-scenario.md |
| `language-logic.scenario`: What is a scenario for, and is it a way to version the Ontology's data? | palantir/talks/devcon6/devcon6-07-mZcpr3vX_XY.md:62-68 | palantir/docs/foundry/ontology/overview-ontology-scenario.md |
| `language-logic.scenario`: What is a scenario for, and is it a way to version the Ontology's data? | palantir/talks/devcon6/devcon6-07-mZcpr3vX_XY.md:74-76 | palantir/docs/foundry/ontology/overview-ontology-scenario.md |
| `language-logic.scenario`: What is a scenario for, and is it a way to version the Ontology's data? | palantir/talks/devcon6/devcon6-07-mZcpr3vX_XY.md:79-81 | palantir/docs/foundry/ontology/overview-ontology-scenario.md |
| `language-logic.scenario`: What is a scenario for, and is it a way to version the Ontology's data? | palantir/talks/devcon6/devcon6-07-mZcpr3vX_XY.md:83-83 | palantir/docs/foundry/ontology/overview-ontology-scenario.md |
| `language-logic.sql-function`: Can a function on the Ontology be written as a parameterized SQL query and published? | palantir/talks/devcon6/devcon6-17-hFbogwIcuEk.md:47-47 | palantir/docs/foundry/announcements/2026-11.md |

#### Engine: data (`engine-data`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `engine-data.sql`: Can the Ontology be queried with SQL, and does SQL keep its security, interfaces, branches and scenarios? | palantir/talks/devcon6/devcon6-13-R-JBTgydLy0.md:39-39 | palantir/docs/foundry/announcements/2026-11.md |
| `engine-data.sql`: Can the Ontology be queried with SQL, and does SQL keep its security, interfaces, branches and scenarios? | palantir/talks/devcon6/devcon6-15-Czuw6QT16ws.md:38-38 | palantir/docs/foundry/announcements/2026-11.md |
| `engine-data.sql`: Can the Ontology be queried with SQL, and does SQL keep its security, interfaces, branches and scenarios? | palantir/talks/devcon6/devcon6-17-hFbogwIcuEk.md:39-39 | palantir/docs/foundry/announcements/2026-11.md |
| `engine-data.sql`: Can the Ontology be queried with SQL, and does SQL keep its security, interfaces, branches and scenarios? | palantir/talks/devcon6/devcon6-17-hFbogwIcuEk.md:43-43 | palantir/docs/foundry/sql-warehousing/ontology-sql.md |

#### Engine: logic (`engine-logic`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `engine-logic.embedded`: Can the Ontology, its functions and models run embedded on a laptop or a device, for tests or at the edge? | palantir/talks/devcon6/devcon6-08-elzenOIEdtI.md:74-74 | palantir/docs/foundry/superrepo/advanced-workflows.md |
| `engine-logic.embedded`: Can the Ontology, its functions and models run embedded on a laptop or a device, for tests or at the edge? | palantir/talks/devcon6/devcon6-08-elzenOIEdtI.md:99-101 | palantir/docs/foundry/superrepo/advanced-workflows.md |
| `engine-logic.models`: Which models can the Ontology's functions and agents call, external, registered or post-trained, and where do they run? | palantir/talks/devcon6/devcon6-12-Kr8D6xm14NU.md:44-48 | palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md |
| `engine-logic.models`: Which models can the Ontology's functions and agents call, external, registered or post-trained, and where do they run? | palantir/talks/devcon6/devcon6-19-U_KHJ5x5-8M.md:43-43 | palantir/docs/foundry/logic/blocks.md |

#### Toolchain: data (`toolchain-data`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `toolchain-data.schema-as-code`: Where is a type defined as code changed, and how are existing types brought into the repository? | palantir/talks/devcon6/devcon6-01-sohHJ-RL7xc.md:67-69 | palantir/docs/foundry/superrepo/core-concepts.md |
| `toolchain-data.schema-as-code`: Where is a type defined as code changed, and how are existing types brought into the repository? | palantir/talks/devcon6/devcon6-08-elzenOIEdtI.md:63-69 | palantir/docs/foundry/superrepo/core-concepts.md |
| `toolchain-data.schema-as-code`: Where is a type defined as code changed, and how are existing types brought into the repository? | palantir/talks/devcon6/devcon6-08-elzenOIEdtI.md:85-89 | palantir/docs/foundry/superrepo/core-concepts.md |
| `toolchain-data.schema-change-consumers`: How does a breaking schema change reach the code that consumes the Ontology before it is deployed? | palantir/talks/devcon6/devcon6-08-elzenOIEdtI.md:92-94 | palantir/docs/foundry/superrepo/core-concepts.md |

#### Toolchain: logic (`toolchain-logic`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `toolchain-logic.observability`: How is each agent execution and its Ontology actions traced, inspected and kept as a record? | palantir/talks/devcon6/devcon6-05-GZHSCMz6Aio.md:62-66 | palantir/docs/foundry/agent-manager/overview.md |
| `toolchain-logic.observability`: How is each agent execution and its Ontology actions traced, inspected and kept as a record? | palantir/talks/devcon6/devcon6-05-GZHSCMz6Aio.md:71-77 | palantir/docs/foundry/agent-manager/overview.md |
| `toolchain-logic.optimization`: Can an agent be optimized automatically against an objective or its eval suite, and how is a change validated? | palantir/talks/devcon6/devcon6-01-sohHJ-RL7xc.md:62-62 | palantir/docs/foundry/aip-evolve/overview.md |
| `toolchain-logic.optimization`: Can an agent be optimized automatically against an objective or its eval suite, and how is a change validated? | palantir/talks/devcon6/devcon6-05-GZHSCMz6Aio.md:91-93 | palantir/docs/foundry/aip-evolve/overview.md |
| `toolchain-logic.optimization`: Can an agent be optimized automatically against an objective or its eval suite, and how is a change validated? | palantir/talks/devcon6/devcon6-05-GZHSCMz6Aio.md:96-102 | palantir/docs/foundry/aip-evolve/overview.md |
| `toolchain-logic.optimization`: Can an agent be optimized automatically against an objective or its eval suite, and how is a change validated? | palantir/talks/devcon6/devcon6-05-GZHSCMz6Aio.md:107-115 | palantir/docs/foundry/aip-evolve/overview.md |

#### Toolchain: action (`toolchain-action`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `toolchain-action.branch-scope`: What does a change on a branch affect on main, and are edits made by actions on a branch ever merged? | palantir/talks/devcon6/devcon6-19-U_KHJ5x5-8M.md:39-39 | palantir/docs/foundry/release-notes/2026.md |
| `toolchain-action.deploy-as-code`: How is an Ontology defined as code deployed from its repository to several environments? | palantir/talks/devcon6/devcon6-08-elzenOIEdtI.md:76-78 | palantir/docs/foundry/superrepo/core-concepts.md |
| `toolchain-action.proposal-merge`: Who may propose a branch's merge, what must pass before it, and what blocks it? | palantir/talks/devcon6/devcon6-15-Czuw6QT16ws.md:46-46 | palantir/docs/foundry/global-branching/core-concepts.md |

#### Toolchain: security (`toolchain-security`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `toolchain-security.agent-scope`: Under which identity and scope does an agent built on the Ontology reach its objects? | palantir/talks/devcon6/devcon6-03-ZTw66mjYATo.md:89-89 | not documented yet |

#### Agents (`agents`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `agents.approval`: Which operations of an agent need a human's explicit approval? | palantir/talks/devcon6/devcon6-03-ZTw66mjYATo.md:101-107 | palantir/docs/foundry/ai-fde/security-and-governance.md |
| `agents.durable-execution`: How does a long-running agent survive a crash and resume without repeating a side effect? | palantir/talks/devcon6/devcon6-03-ZTw66mjYATo.md:64-64 | not documented yet |
| `agents.durable-execution`: How does a long-running agent survive a crash and resume without repeating a side effect? | palantir/talks/devcon6/devcon6-03-ZTw66mjYATo.md:80-84 | not documented yet |
| `agents.session-model`: How is an agent's session recorded: as typed context items, events and states rather than free text? | palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:70-70 | palantir/docs/foundry/aip/agent-stack.md |
| `agents.session-model`: How is an agent's session recorded: as typed context items, events and states rather than free text? | palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:79-79 | palantir/docs/foundry/aip/agent-stack.md |
| `agents.stack`: Which layers make up the agent stack, and what must an agent runtime give beyond a model calling tools in a loop? | palantir/talks/devcon6/devcon6-01-sohHJ-RL7xc.md:48-50 | not documented yet |
| `agents.stack`: Which layers make up the agent stack, and what must an agent runtime give beyond a model calling tools in a loop? | palantir/talks/devcon6/devcon6-02-6_6OvDIET_w.md:68-70 | not documented yet |
| `agents.stack`: Which layers make up the agent stack, and what must an agent runtime give beyond a model calling tools in a loop? | palantir/talks/devcon6/devcon6-02-6_6OvDIET_w.md:73-75 | not documented yet |
| `agents.stack`: Which layers make up the agent stack, and what must an agent runtime give beyond a model calling tools in a loop? | palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:55-55 | palantir/docs/foundry/aip/agent-stack.md |
| `agents.stack`: Which layers make up the agent stack, and what must an agent runtime give beyond a model calling tools in a loop? | palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:86-90 | not documented yet |
| `agents.stage-for-review`: Should an automated change apply at once or be staged for a human's review, and what is decided first? | palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:68-68 | palantir/docs/foundry/automate/overview.md |
| `agents.stage-for-review`: Should an automated change apply at once or be staged for a human's review, and what is decided first? | palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:75-77 | palantir/docs/foundry/automate/overview.md |
| `agents.stage-for-review`: Should an automated change apply at once or be staged for a human's review, and what is decided first? | palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:83-83 | palantir/docs/foundry/aip/agent-stack.md |
| `agents.stage-for-review`: Should an automated change apply at once or be staged for a human's review, and what is decided first? | palantir/talks/devcon6/devcon6-07-mZcpr3vX_XY.md:88-96 | palantir/docs/foundry/platform-overview/overview.md |
| `agents.suspend-await`: How does an agent wait hours or weeks for a human, an event or an object's state without holding resources? | palantir/talks/devcon6/devcon6-03-ZTw66mjYATo.md:86-86 | not documented yet |
| `agents.suspend-await`: How does an agent wait hours or weeks for a human, an event or an object's state without holding resources? | palantir/talks/devcon6/devcon6-03-ZTw66mjYATo.md:92-96 | not documented yet |
| `agents.suspend-await`: How does an agent wait hours or weeks for a human, an event or an object's state without holding resources? | palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:57-59 | palantir/docs/foundry/agent-sdk/advanced-customization.md |
| `agents.tools`: Which tools should an agent get over the Ontology: actions, fixed queries, SQL or code, and how are they typed? | palantir/talks/devcon6/devcon6-02-6_6OvDIET_w.md:51-53 | palantir/docs/foundry/agent-builder/core-concepts.md |
| `agents.tools`: Which tools should an agent get over the Ontology: actions, fixed queries, SQL or code, and how are they typed? | palantir/talks/devcon6/devcon6-02-6_6OvDIET_w.md:60-62 | palantir/docs/foundry/agent-builder/core-concepts.md |
| `agents.tools`: Which tools should an agent get over the Ontology: actions, fixed queries, SQL or code, and how are they typed? | palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:66-66 | palantir/docs/foundry/agent-builder/core-concepts.md |

## devcon5

| File | Title | Session type | Duration |
| --- | --- | --- | --- |
| palantir/talks/devcon5/devcon5-01-V_K0XM3_X94.md | Hype Reel \| DevCon 5 | hype-reel | 3:03 |
| palantir/talks/devcon5/devcon5-02-4wJMa-wMBUA.md | Akshay Krishnaswamy Opening Remarks \| DevCon 5 | keynote | 6:50 |
| palantir/talks/devcon5/devcon5-03-pyudERNI1Qo.md | Product Launch: AI FDE \| DevCon 5 | product-launch | 15:57 |
| palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md | Product Launch: Enterprise Automation \| DevCon 5 | product-launch | 16:49 |
| palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md | Product Launch: Ontology Foundations \| DevCon 5 | product-launch | 16:54 |
| palantir/talks/devcon5/devcon5-06-vckWTAbGly4.md | Product Launch: Developer Experience \| DevCon 5 | product-launch | 8:18 |
| palantir/talks/devcon5/devcon5-07-YLBnmtqeljw.md | Product Launch: Mindkit \| DevCon 5 | product-launch | 10:29 |
| palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md | Deep Dive: Interoperability at Scale with the Multimodal Data Plane \| DevCon 5 | deep-dive | 18:13 |
| palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md | Deep Dive: Advanced Ontology \| DevCon 5 | deep-dive | 24:39 |
| palantir/talks/devcon5/devcon5-10-Osa9yw_IFgc.md | Deep Dive: Agentic Acceleration at Army Software Factory \| DevCon 5 | deep-dive | 25:01 |

### Said, by cell

#### Why the Ontology (`why`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `why.decisions`: What does the Ontology represent, and which components make up a decision in it? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:57-57 | palantir/docs/foundry/architecture-center/ontology-system.md |
| `why.operating-layer`: Where does the Ontology sit for humans and agents: the layer on which decisions are made, acted on and recorded? | palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:68-68 | palantir/docs/foundry/architecture-center/ontology-system.md |
| `why.operating-layer`: Where does the Ontology sit for humans and agents: the layer on which decisions are made, acted on and recorded? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:104-104 | palantir/docs/foundry/architecture-center/ontology-system.md |

#### Language: data (`language-data`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `language-data.derived-or-stored`: Should a value be stored on the object by a pipeline or derived at query time from properties and links? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:121-123 | palantir/docs/foundry/ontology/derived-properties.md |
| `language-data.interface`: What is an interface, and how does it differ from an object type? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:81-81 | palantir/docs/foundry/ontology/core-concepts.md |
| `language-data.interface-design`: What should an interface capture, and should a shared shape be an interface rather than a type hierarchy? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:73-73 | palantir/docs/foundry/interfaces/interface-overview.md |
| `language-data.interface-design`: What should an interface capture, and should a shared shape be an interface rather than a type hierarchy? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:83-83 | palantir/docs/foundry/interfaces/interface-overview.md |
| `language-data.interface-design`: What should an interface capture, and should a shared shape be an interface rather than a type hierarchy? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:89-89 | not documented yet |
| `language-data.interface-design`: What should an interface capture, and should a shared shape be an interface rather than a type hierarchy? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:91-91 | palantir/docs/foundry/interfaces/interface-overview.md |
| `language-data.interface-design`: What should an interface capture, and should a shared shape be an interface rather than a type hierarchy? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:95-97 | palantir/docs/foundry/interfaces/interface-overview.md |
| `language-data.link-backing`: Should a link be direct or object-backed, with an object that holds the relationship's own properties? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:143-143 | palantir/docs/foundry/ontology/ontology-structural-guidance.md |
| `language-data.link-backing`: Should a link be direct or object-backed, with an object that holds the relationship's own properties? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:145-145 | palantir/docs/foundry/ontology/ontology-structural-guidance.md |
| `language-data.struct`: When should related fields be one struct property rather than several flat properties? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:101-103 | palantir/docs/foundry/ontology/ontology-structural-guidance.md |
| `language-data.struct`: When should related fields be one struct property rather than several flat properties? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:105-107 | palantir/docs/foundry/ontology/ontology-structural-guidance.md |
| `language-data.struct`: When should related fields be one struct property rather than several flat properties? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:109-109 | palantir/docs/foundry/ontology/ontology-structural-guidance.md |
| `language-data.struct`: When should related fields be one struct property rather than several flat properties? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:115-115 | palantir/docs/foundry/ontology/ontology-structural-guidance.md |
| `language-data.struct`: When should related fields be one struct property rather than several flat properties? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:117-117 | palantir/docs/foundry/ontology/ontology-structural-guidance.md |

#### Language: logic (`language-logic`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `language-logic.function-on-scenario`: Does a function read and edit a scenario as it does the main Ontology? | palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:141-141 | palantir/docs/foundry/ontology/overview-ontology-scenario.md |
| `language-logic.llm-function-edits`: How may an LLM function edit the Ontology: staged writes applied by an action type, or legacy mode? | palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:99-99 | palantir/docs/foundry/logic/core-concepts.md |
| `language-logic.scenario`: What is a scenario for, and is it a way to version the Ontology's data? | palantir/talks/devcon5/devcon5-01-V_K0XM3_X94.md:85-85 | palantir/docs/foundry/ontology/overview-ontology-scenario.md |
| `language-logic.scenario`: What is a scenario for, and is it a way to version the Ontology's data? | palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:75-75 | palantir/docs/foundry/ontology/overview-ontology-scenario.md |
| `language-logic.scenario`: What is a scenario for, and is it a way to version the Ontology's data? | palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:139-139 | palantir/docs/foundry/ontology/overview-ontology-scenario.md |
| `language-logic.scenario`: What is a scenario for, and is it a way to version the Ontology's data? | palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:153-153 | palantir/docs/foundry/ontology/overview-ontology-scenario.md |
| `language-logic.scenario-lifetime`: How long does a scenario live, how is it rebased onto main, and what limits its merge? | palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:82-82 | palantir/docs/foundry/ontology/overview-ontology-scenario.md |
| `language-logic.sql-function`: Can a function on the Ontology be written as a parameterized SQL query and published? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:86-88 | palantir/docs/foundry/announcements/2026-11.md |
| `language-logic.sql-function`: Can a function on the Ontology be written as a parameterized SQL query and published? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:94-96 | palantir/docs/foundry/announcements/2026-11.md |

#### Language: action (`language-action`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `language-action.automation`: What can start an automation, a condition on objects or on time, and which effects may it run? | palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:81-81 | palantir/docs/foundry/automate/effects.md |

#### Language: security (`language-security`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `language-security.design`: How should an Ontology's security be designed, and should object types be split to enforce it? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:139-139 | palantir/docs/foundry/ontology/ontology-structural-guidance.md |
| `language-security.object-policies`: How do object and property security policies decide whether a user sees an object and each property? | palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:117-117 | palantir/docs/foundry/object-permissioning/object-security-policies.md |
| `language-security.object-policies`: How do object and property security policies decide whether a user sees an object and each property? | palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:119-123 | palantir/docs/foundry/object-permissioning/object-security-policies.md |
| `language-security.object-policies`: How do object and property security policies decide whether a user sees an object and each property? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:129-129 | palantir/docs/foundry/object-permissioning/object-security-policies.md |
| `language-security.object-policies`: How do object and property security policies decide whether a user sees an object and each property? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:133-133 | not documented yet |

#### Engine: data (`engine-data`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `engine-data.data-plane`: Which guarantees hold for the data beneath the Ontology when it is stored or computed on an external platform? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:62-62 | palantir/docs/foundry/architecture-center/multimodal-data-plane.md |
| `engine-data.data-plane`: Which guarantees hold for the data beneath the Ontology when it is stored or computed on an external platform? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:64-66 | palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md |
| `engine-data.data-plane`: Which guarantees hold for the data beneath the Ontology when it is stored or computed on an external platform? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:68-68 | palantir/docs/foundry/architecture-center/multimodal-data-plane.md |
| `engine-data.data-plane`: Which guarantees hold for the data beneath the Ontology when it is stored or computed on an external platform? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:114-116 | palantir/docs/foundry/architecture-center/multimodal-data-plane.md |
| `engine-data.data-plane`: Which guarantees hold for the data beneath the Ontology when it is stored or computed on an external platform? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:120-126 | palantir/docs/foundry/architecture-center/multimodal-data-plane.md |
| `engine-data.sql`: Can the Ontology be queried with SQL, and does SQL keep its security, interfaces, branches and scenarios? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:74-74 | palantir/docs/foundry/announcements/2026-11.md |
| `engine-data.sql`: Can the Ontology be queried with SQL, and does SQL keep its security, interfaces, branches and scenarios? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:80-80 | palantir/docs/foundry/announcements/2026-11.md |
| `engine-data.sql`: Can the Ontology be queried with SQL, and does SQL keep its security, interfaces, branches and scenarios? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:100-100 | palantir/docs/foundry/announcements/2026-11.md |

#### Engine: logic (`engine-logic`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `engine-logic.embedded`: Can the Ontology, its functions and models run embedded on a laptop or a device, for tests or at the edge? | palantir/talks/devcon5/devcon5-06-vckWTAbGly4.md:71-71 | palantir/docs/foundry/superrepo/advanced-workflows.md |
| `engine-logic.models`: Which models can the Ontology's functions and agents call, external, registered or post-trained, and where do they run? | palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:128-132 | not documented yet |

#### Engine: action (`engine-action`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `engine-action.atomicity`: Is one action applied all or nothing, and is a batch of actions atomic? | palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:144-148 | palantir/docs/foundry/action-types/consistency-guarantees.md |
| `engine-action.atomicity`: Is one action applied all or nothing, and is a batch of actions atomic? | palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:150-150 | palantir/docs/foundry/action-types/consistency-guarantees.md |

#### Toolchain: data (`toolchain-data`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `toolchain-data.schema-as-code`: Where is a type defined as code changed, and how are existing types brought into the repository? | palantir/talks/devcon5/devcon5-01-V_K0XM3_X94.md:90-90 | palantir/docs/foundry/superrepo/core-concepts.md |
| `toolchain-data.schema-as-code`: Where is a type defined as code changed, and how are existing types brought into the repository? | palantir/talks/devcon5/devcon5-06-vckWTAbGly4.md:63-65 | palantir/docs/foundry/superrepo/core-concepts.md |
| `toolchain-data.schema-change-consumers`: How does a breaking schema change reach the code that consumes the Ontology before it is deployed? | palantir/talks/devcon5/devcon5-06-vckWTAbGly4.md:79-79 | palantir/docs/foundry/superrepo/core-concepts.md |
| `toolchain-data.schema-change-consumers`: How does a breaking schema change reach the code that consumes the Ontology before it is deployed? | palantir/talks/devcon5/devcon5-06-vckWTAbGly4.md:81-83 | palantir/docs/foundry/superrepo/core-concepts.md |
| `toolchain-data.sdk`: How does code reach the Ontology's objects, actions and functions through an SDK generated from the schema, and what does it expose? | palantir/talks/devcon5/devcon5-06-vckWTAbGly4.md:53-57 | palantir/docs/foundry/developer-console/overview.md |

#### Toolchain: logic (`toolchain-logic`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `toolchain-logic.observability`: How is each agent execution and its Ontology actions traced, inspected and kept as a record? | palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:114-116 | palantir/docs/foundry/agent-manager/overview.md |

#### Toolchain: security (`toolchain-security`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `toolchain-security.agent-scope`: Under which identity and scope does an agent built on the Ontology reach its objects? | palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:89-101 | palantir/docs/foundry/architecture-center/ontology-system.md |

#### Method (`method`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `method.kitchen-sink`: Which columns of a source become properties, and which stay out of the object type? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:85-85 | palantir/docs/foundry/ontology/ontology-anti-patterns.md |
| `method.model-reality`: How is a source dataset turned into object types that model the domain rather than its tables? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:67-67 | palantir/docs/foundry/ontology/ontology-best-practices.md |
| `method.principles`: Which design principles apply, in which order of priority, and when may one be compromised? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:67-71 | palantir/docs/foundry/ontology/ontology-best-practices.md |
| `method.rule-of-three`: When should duplicated object types or logic be refactored into a shared one? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:69-69 | palantir/docs/foundry/ontology/ontology-best-practices.md |
| `method.stable-core`: May a core object type in production be changed, and how is it extended safely? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:71-71 | palantir/docs/foundry/ontology/ontology-best-practices.md |
| `method.system-silos`: Should each source system get its own object type for the same real-world entity? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:135-137 | not documented yet |

#### Agents (`agents`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `agents.durable-execution`: How does a long-running agent survive a crash and resume without repeating a side effect? | palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:70-72 | not documented yet |
| `agents.handoff`: Should an agent ask a human for input, or hand work to another agent, through objects of the Ontology? | palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:90-90 | not documented yet |
| `agents.handoff`: Should an agent ask a human for input, or hand work to another agent, through objects of the Ontology? | palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:121-121 | palantir/docs/foundry/aip/agent-stack.md |
| `agents.platform-agent-capabilities`: What may an agent that builds on the platform create and change: functions, applications, triggers, pipelines? | palantir/talks/devcon5/devcon5-01-V_K0XM3_X94.md:71-71 | palantir/docs/foundry/ai-fde/overview.md |
| `agents.platform-agent-capabilities`: What may an agent that builds on the platform create and change: functions, applications, triggers, pipelines? | palantir/talks/devcon5/devcon5-03-pyudERNI1Qo.md:112-114 | palantir/docs/foundry/announcements/2026-08.md |
| `agents.platform-agent-capabilities`: What may an agent that builds on the platform create and change: functions, applications, triggers, pipelines? | palantir/talks/devcon5/devcon5-03-pyudERNI1Qo.md:116-118 | palantir/docs/foundry/ai-fde/overview.md |
| `agents.suspend-await`: How does an agent wait hours or weeks for a human, an event or an object's state without holding resources? | palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:74-76 | palantir/docs/foundry/agent-sdk/advanced-customization.md |
| `agents.suspend-await`: How does an agent wait hours or weeks for a human, an event or an object's state without holding resources? | palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:102-102 | not documented yet |
| `agents.suspend-await`: How does an agent wait hours or weeks for a human, an event or an object's state without holding resources? | palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:104-104 | not documented yet |
| `agents.suspend-await`: How does an agent wait hours or weeks for a human, an event or an object's state without holding resources? | palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:109-111 | palantir/docs/foundry/agent-sdk/advanced-customization.md |
| `agents.tools`: Which tools should an agent get over the Ontology: actions, fixed queries, SQL or code, and how are they typed? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:82-82 | palantir/docs/foundry/agent-builder/core-concepts.md |

## devcon4

| File | Title | Session type | Duration |
| --- | --- | --- | --- |
| palantir/talks/devcon4/devcon4-02-3-fIzVDnpvw.md | Code in Production: AI FDE x Lear & Trinity Industries \| DevCon 4 | code-in-prod | 18:04 |
| palantir/talks/devcon4/devcon4-03-7QzrPRM8Bqw.md | Deep Dive: Optimizing Data Pipelines with Iceberg Tables and Lightweight Compute \| DevCon 4 | deep-dive | 21:02 |
| palantir/talks/devcon4/devcon4-04-Cgn52Qqgxeg.md | Product Launch: Ontology-backed App Building \| DevCon 4 | product-launch | 22:33 |
| palantir/talks/devcon4/devcon4-05-Fsv-tyR78bE.md | Deep Dive: Building Partner Portals to Public Dashboards \| DevCon 4 | deep-dive | 16:27 |
| palantir/talks/devcon4/devcon4-06-QMKRMEuCoaU.md | Product Launch: AIP Agents and Ontology-MCP \| DevCon 4 | product-launch | 16:22 (last timestamp of the transcript) |
| palantir/talks/devcon4/devcon4-07-vEU_UgsQZAA.md | Product Launch: Provider API Proxy \| DevCon 4 | product-launch | 21:52 |
| palantir/talks/devcon4/devcon4-09-whRkufag0n8.md | Product Launch: Workflow Builder \| DevCon 4 | product-launch | 15:26 |

### Said, by cell

No route of role said yet.

## devcon3

| File | Title | Session type | Duration |
| --- | --- | --- | --- |
| palantir/talks/devcon3/devcon3-02-SDqkGVuL1b8.md | Product Launch: AI FDE \| DevCon 3 | product-launch | 16:09 (last timestamp of the transcript) |
| palantir/talks/devcon3/devcon3-03-f0x3m8BMNB0.md | Product Launch: AIP Deployment at Scale \| DevCon 3 | product-launch | 18:57 |
| palantir/talks/devcon3/devcon3-06-qpkVrAn8UiY.md | Product Launch: Autopilot \| DevCon3 | product-launch | 14:53 |

### Said, by cell

No route of role said yet.

## devcon2

| File | Title | Session type | Duration |
| --- | --- | --- | --- |
| palantir/talks/devcon2/devcon2-02-TySnDdKz-DY.md | Product Launch: Ontology-Driven Agents \| DevCon 2 | product-launch | 23:09 |
| palantir/talks/devcon2/devcon2-03-V8z6G-X486I.md | Product Launch: Eval-Driven Automation in AIP \| DevCon 2 | product-launch | 18:32 |
| palantir/talks/devcon2/devcon2-05-doTgOJ4yDNc.md | Product Launch: DevOps for AI Products \| DevCon 2 | product-launch | 22:50 |
| palantir/talks/devcon2/devcon2-06-io_RUmK-bv4.md | Product Launch: Media, Real-Time Updates, and Expressive Compute in OSDK \| DevCon 2 | product-launch | 10:14 |
| palantir/talks/devcon2/devcon2-07-jcspHs5etT4.md | ElevenLabs: Ontology-Driven Voice Agents \| DevCon 2 | code-in-prod | 29:13 |
| palantir/talks/devcon2/devcon2-08-miQx0k4cHPY.md | Product Launch: Edge Embedded Ontology \| DevCon 2 | product-launch | 18:02 |

### Said, by cell

No route of role said yet.

## devcon-archive

| File | Title | Session type | Duration |
| --- | --- | --- | --- |
| palantir/talks/devcon-archive/devcon-archive-01-3xbLyQfgwJI.md | Product Launch: Build Operational Apps with Your Developer Toolkit of Choice | product-launch | 26:08 |
| palantir/talks/devcon-archive/devcon-archive-02-FSeyHgGKfto.md | Deep Dive: Code-Based AI Development with Ontology | deep-dive | 28:44 |
| palantir/talks/devcon-archive/devcon-archive-03-FWQbRZ_2eP0.md | 7Bridges: Revolutionizing Logistics: AIP for fully Automated Invoice Auditing | customer-talk | 7:44 |
| palantir/talks/devcon-archive/devcon-archive-04-NrDiXtbpzIM.md | DTN: Beyond Building: Accelerating Value Delivery with Foundry | customer-talk | 8:28 |
| palantir/talks/devcon-archive/devcon-archive-05-SRkjOxZhXQE.md | Product Launch: Rapid Software Development with OSDK 2.0 | product-launch | 21:29 |
| palantir/talks/devcon-archive/devcon-archive-06-XX2hGUP9gds.md | Lennar: Scaling from Pilot to Production with Foundry | customer-talk | 6:01 |
| palantir/talks/devcon-archive/devcon-archive-08-iM5uSN3vvT8.md | Anduril: Ontology: Launchpad for Operations | customer-talk | 9:47 |
| palantir/talks/devcon-archive/devcon-archive-09-m2u6KL2Hz2I.md | Product Launch: Managing Production Applications with Workflow Builder | product-launch | 18:56 |
| palantir/talks/devcon-archive/devcon-archive-10-urJn66J-c3w.md | Applied AI: Scaling AI Workflows and Task Execution with AIP | keynote | 7:57 |

### Said, by cell

No route of role said yet.

## apollo-content-hub

| File | Title | Session type | Duration |
| --- | --- | --- | --- |
| palantir/talks/apollo-content-hub/apollo-content-hub-01-3kSGlg8d5mI.md | Palantir Apollo Demo Day | product-launch | 17:41 |
| palantir/talks/apollo-content-hub/apollo-content-hub-02-EJG1GDe6XKY.md | Palantir and Sarcos \| The Future of AI and Robotics at the Edge | customer-talk | 4:39 |
| palantir/talks/apollo-content-hub/apollo-content-hub-03-JfGdHo4NsS4.md | Palantir Apollo \| Powering Cloud 2.0 | product-launch | 6:59 |
| palantir/talks/apollo-content-hub/apollo-content-hub-04-Y9IHXu9NB9Y.md | Evolving Beyond Linear CI/CD with Palantir Apollo | hype-reel | 1:57 |

### Said, by cell

No route of role said yet.

## aipcon8

| File | Title | Session type | Duration |
| --- | --- | --- | --- |
| palantir/talks/aipcon8/aipcon8-01-3c4ekdck0kg.md | Unleashing Digital Potential with Next-Generation Telecom \| Lumen at AIPCon 8 | customer-talk | 14:17 |
| palantir/talks/aipcon8/aipcon8-02-DLx3ix6c0Oo.md | Transforming Network Planning for Aviation \| American Airlines at AIPCon 8 | customer-talk | 11:16 |
| palantir/talks/aipcon8/aipcon8-04-dQ8KeyVmfUM.md | Weeks to Hours: Accelerating Drug Discovery with AIP \| Novartis at AIPCon 8 | customer-talk | 12:00 |
| palantir/talks/aipcon8/aipcon8-05-sk2peD8SB3s.md | Supporting Flood Recovery in Texas \| Texas Department of Public Safety at AIPCon 8 | customer-talk | 12:12 |

### Said, by cell

No route of role said yet.

## aipcon7

| File | Title | Session type | Duration |
| --- | --- | --- | --- |
| palantir/talks/aipcon7/aipcon7-01-IZRCw5WnJm8.md | Redefining Wealth Management \| Citi Wealth at AIPCon 7 | customer-talk | 8:05 |
| palantir/talks/aipcon7/aipcon7-02-RRmIxjErmCI.md | Revolutionizing Customer Experience with Fleet OS \| Hertz at AIPCon 7 | customer-talk | 8:01 |
| palantir/talks/aipcon7/aipcon7-03-VM2XylCVYXI.md | Transforming Patient Journey \| Nebraska Medicine at AIPCon 7 | customer-talk | 9:19 |
| palantir/talks/aipcon7/aipcon7-04-d3FmKfVpn8c.md | AI-Enabled Medical Operations \| U.S. Department of State at AIPCon7 | customer-talk | 9:27 |

### Said, by cell

No route of role said yet.

## aipcon6

| File | Title | Session type | Duration |
| --- | --- | --- | --- |
| palantir/talks/aipcon6/aipcon6-02-8wX9YjrR_1k.md | Revolutionizing Supply Chain Agility for the Frosty \| Wendy’s QSCC at AIPCon 6 | customer-talk | 10:18 |
| palantir/talks/aipcon6/aipcon6-03-EX1T2CEJzL4.md | Enhancing Production Efficiency with MRPSpeed \| L3Harris at AIPCon 6 | customer-talk | 9:01 |
| palantir/talks/aipcon6/aipcon6-04-R1_nBKY8ySo.md | Enhancing Naval Reconnaissance \| Saildrone at AIPCon 6 | customer-talk | 6:12 |
| palantir/talks/aipcon6/aipcon6-05-uo6y_0DG29I.md | AI-Driven Supply Chain Transformation \| Heineken at AIPCon 6 | customer-talk | 11:10 |

### Said, by cell

No route of role said yet.

## aipcon5

| File | Title | Session type | Duration |
| --- | --- | --- | --- |
| palantir/talks/aipcon5/aipcon5-01-2CHsZe-1Hzk.md | Overcoming Challenges Amidst COVID-19 Supply Chain Disruptions \| TrinityRail at AIPCon 5 | customer-talk | 11:58 |
| palantir/talks/aipcon5/aipcon5-02-8yN-oigA-nc.md | Finding the Why with Palantir \| Associated Materials at AIPCon 5 | customer-talk | 8:55 |
| palantir/talks/aipcon5/aipcon5-05-q4bHiM-eePs.md | A Forward-deployed Approach to Clinical Workflows \| Tampa General at AIPCon 5 | customer-talk | 12:55 |

### Said, by cell

No route of role said yet.

## aipcon11

| File | Title | Session type | Duration |
| --- | --- | --- | --- |
| palantir/talks/aipcon11/aipcon11-02-1Zv4yxCUcsM.md | The Operating System for Aviation Safety \| FAA at AIPCon 11 | customer-talk | 9:16 |
| palantir/talks/aipcon11/aipcon11-05-HPUVkVmIitA.md | Connecting the Insurance Industry with Auris AI \| Acrisure at AIPCon 11 | customer-talk | 9:06 |
| palantir/talks/aipcon11/aipcon11-06-L4cV0iYYMX4.md | Sovereign Mission Autonomy at the Edge \| Ondas Sentinel at AIPCon 11 | customer-talk | 8:51 |
| palantir/talks/aipcon11/aipcon11-07-MfNBuQzENF8.md | From Customer Intelligence to Business Action \| Zeta at AIPCon 11 | customer-talk | 6:24 |
| palantir/talks/aipcon11/aipcon11-08-MvYs6UHy5Jg.md | AI Sovereignty at Maverick Speed \| L3Harris at AIPCon 11 | customer-talk | 10:23 |
| palantir/talks/aipcon11/aipcon11-10-PeaDoeI4n-8.md | Palantir Sovereign AI For NVIDIA’s Supply Chain \| AIPCon 11 | interview | 16:46 |
| palantir/talks/aipcon11/aipcon11-11-Qi9PsPw8OXM.md | Connecting Chemistry, Operations and Commercial \| Hexion at AIPCon 11 | customer-talk | 7:42 |
| palantir/talks/aipcon11/aipcon11-12-dIY9rBWkHHc.md | Palantir CEO Alex Karp Opening Remarks \| AIPCon 11 | keynote | 8:49 |
| palantir/talks/aipcon11/aipcon11-13-m8v0lu2Ygyk.md | Delivering the Power Infrastructure for AI \| Eaton at AIPCon 11 | customer-talk | 6:53 |
| palantir/talks/aipcon11/aipcon11-14-mRIES5fOFZ8.md | Helping Premium Journalism Find Its Audience \| USA TODAY Co. at AIPCon 11 | customer-talk | 10:16 |
| palantir/talks/aipcon11/aipcon11-15-r1cnPlc00jQ.md | The Secure Foundation for Sovereign AI \| Cisco at AIPCon 11 | keynote | 4:32 |
| palantir/talks/aipcon11/aipcon11-16-xZBaOenSZ9I.md | Sovereign AI for the Compute Supply Chain \| NVIDIA at AIPCon 11 | customer-talk | 11:41 |

### Said, by cell

No route of role said yet.
