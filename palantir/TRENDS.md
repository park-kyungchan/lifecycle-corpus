Rendered by `python3 -I -B ci/check_palantir.py --render` from the front matter of the session files under palantir/talks/ and from palantir/index/routes.jsonl; do not edit it by hand.

# Palantir: what was said, by event

From the newest event: its session files, then the routes of role said by cell, each with the documentation that confirms it.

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
| `why.operating-layer`: Where does the Ontology sit for humans and agents: the layer on which decisions are made, acted on and recorded? | palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:80-88 | palantir/docs/foundry/architecture-center/ontology-system.md |

#### Language: action (`language-action`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `language-action.automation`: What can start an automation, a condition on objects or on time, and which effects may it run? | palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:118-120 | palantir/docs/foundry/automate/effects.md |

#### Engine: data (`engine-data`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `engine-data.data-plane`: Which guarantees hold for the data beneath the Ontology when it is stored or computed on an external platform? | palantir/talks/devcon7/devcon7-07-8DQPp2hp0xc.md:48-50 | not documented yet |
| `engine-data.data-plane`: Which guarantees hold for the data beneath the Ontology when it is stored or computed on an external platform? | palantir/talks/devcon7/devcon7-07-8DQPp2hp0xc.md:93-93 | not documented yet |

#### Engine: logic (`engine-logic`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `engine-logic.embedded`: Can the Ontology, its functions and models run embedded on a laptop or a device, for tests or at the edge? | palantir/talks/devcon7/devcon7-06-7iBVrkvlYR4.md:79-81 | palantir/docs/foundry/superrepo/advanced-workflows.md |
| `engine-logic.models`: Which models can the Ontology's functions and agents call, external, registered or post-trained, and where do they run? | palantir/talks/devcon7/devcon7-01-rlfYLQzzrcQ.md:66-66 | palantir/docs/foundry/ontology/models.md |
| `engine-logic.models`: Which models can the Ontology's functions and agents call, external, registered or post-trained, and where do they run? | palantir/talks/devcon7/devcon7-04-qxeQQFSyY6k.md:69-71 | palantir/docs/foundry/ontology/models.md |
| `engine-logic.models`: Which models can the Ontology's functions and agents call, external, registered or post-trained, and where do they run? | palantir/talks/devcon7/devcon7-04-qxeQQFSyY6k.md:107-109 | palantir/docs/foundry/ontology/models.md |

#### Toolchain: logic (`toolchain-logic`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `toolchain-logic.eval-edits`: How is a function that edits the Ontology evaluated without changing the real Ontology? | palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:74-78 | palantir/docs/foundry/aip-evals/ontology-edits.md |
| `toolchain-logic.eval-edits`: How is a function that edits the Ontology evaluated without changing the real Ontology? | palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:118-124 | palantir/docs/foundry/aip-evals/ontology-edits.md |
| `toolchain-logic.eval-edits`: How is a function that edits the Ontology evaluated without changing the real Ontology? | palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:126-138 | palantir/docs/foundry/aip-evals/ontology-edits.md |
| `toolchain-logic.eval-edits`: How is a function that edits the Ontology evaluated without changing the real Ontology? | palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:140-150 | palantir/docs/foundry/aip-evals/ontology-edits.md |
| `toolchain-logic.eval-verdict`: Where do an evaluation suite's cases come from, how does it decide pass or fail, and what must a custom evaluator return? | palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:64-68 | palantir/docs/foundry/aip-evals/create-suite.md |
| `toolchain-logic.eval-verdict`: Where do an evaluation suite's cases come from, how does it decide pass or fail, and what must a custom evaluator return? | palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:106-116 | palantir/docs/foundry/aip-evals/create-suite.md |
| `toolchain-logic.observability`: How is each agent execution and its Ontology actions traced, inspected and kept as a record? | palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:122-126 | palantir/docs/foundry/agent-manager/overview.md |
| `toolchain-logic.observability`: How is each agent execution and its Ontology actions traced, inspected and kept as a record? | palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:138-138 | palantir/docs/foundry/agent-manager/overview.md |
| `toolchain-logic.observability`: How is each agent execution and its Ontology actions traced, inspected and kept as a record? | palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:72-72 | palantir/docs/foundry/agent-manager/overview.md |
| `toolchain-logic.optimization`: Can an agent be optimized automatically against an objective or its eval suite, and how is a change validated? | palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:162-168 | not documented yet |

#### Toolchain: action (`toolchain-action`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `toolchain-action.branch-scope`: What does a change on a branch affect on main, and are edits made by actions on a branch ever merged? | palantir/talks/devcon7/devcon7-01-rlfYLQzzrcQ.md:72-80 | palantir/docs/foundry/global-branching/core-concepts.md |

#### Agents (`agents`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `agents.code-execution`: Should an agent process many objects by running code in a sandbox rather than loading them into its context? | palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:102-104 | not documented yet |
| `agents.platform-agent-capabilities`: What may an agent that builds on the platform create and change: functions, applications, triggers, pipelines? | palantir/talks/devcon7/devcon7-07-8DQPp2hp0xc.md:87-87 | palantir/docs/foundry/ai-fde/overview.md |
| `agents.precomputed`: Do actions in an agent's pre-computed variables run when the prompt does not reference them? | palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:96-96 | palantir/docs/foundry/agent-builder/core-concepts.md |
| `agents.session-model`: How is an agent's session recorded: as typed context items, events and states rather than free text? | palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:74-76 | palantir/docs/foundry/aip/agent-stack.md |
| `agents.session-model`: How is an agent's session recorded: as typed context items, events and states rather than free text? | palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:88-90 | palantir/docs/foundry/aip/agent-stack.md |
| `agents.stack`: Which layers make up the agent stack, and what must an agent runtime give beyond a model calling tools in a loop? | palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:60-60 | palantir/docs/foundry/agent-builder/overview.md |
| `agents.stack`: Which layers make up the agent stack, and what must an agent runtime give beyond a model calling tools in a loop? | palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:62-66 | palantir/docs/foundry/agent-builder/overview.md |
| `agents.stack`: Which layers make up the agent stack, and what must an agent runtime give beyond a model calling tools in a loop? | palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:72-72 | palantir/docs/foundry/agent-builder/overview.md |
| `agents.stack`: Which layers make up the agent stack, and what must an agent runtime give beyond a model calling tools in a loop? | palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:130-132 | palantir/docs/foundry/agent-builder/overview.md |
| `agents.tools`: Which tools should an agent get over the Ontology: actions, fixed queries, SQL or code, and how are they typed? | palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:98-100 | palantir/docs/foundry/agent-builder/core-concepts.md |
| `agents.tools`: Which tools should an agent get over the Ontology: actions, fixed queries, SQL or code, and how are they typed? | palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:108-112 | palantir/docs/foundry/agent-builder/core-concepts.md |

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

#### Why the Ontology (`why`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `why.operating-layer`: Where does the Ontology sit for humans and agents: the layer on which decisions are made, acted on and recorded? | palantir/talks/devcon6/devcon6-02-6_6OvDIET_w.md:62-62 | palantir/docs/foundry/architecture-center/ontology-system.md |

#### Language: data (`language-data`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `language-data.interface`: What is an interface, and how does it differ from an object type? | palantir/talks/devcon6/devcon6-16--QAUe2SoJFs.md:37-37 | palantir/docs/foundry/ontology/core-concepts.md |
| `language-data.interface-unsupported`: Should an interface be defined where a tool does not yet support interfaces? | palantir/talks/devcon6/devcon6-16--QAUe2SoJFs.md:41-41 | palantir/docs/foundry/ontology/ontology-structural-guidance.md |
| `language-data.interface-unsupported`: Should an interface be defined where a tool does not yet support interfaces? | palantir/talks/devcon6/devcon6-16--QAUe2SoJFs.md:45-45 | palantir/docs/foundry/ontology/ontology-structural-guidance.md |

#### Language: logic (`language-logic`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `language-logic.function`: What is a function on the Ontology: its inputs, its output, and the objects and edits it may return? | palantir/talks/devcon6/devcon6-20-zDxL3OHLpqM.md:36-40 | palantir/docs/foundry/ontology/core-concepts.md |
| `language-logic.function-on-scenario`: Does a function read and edit a scenario as it does the main Ontology? | palantir/talks/devcon6/devcon6-07-mZcpr3vX_XY.md:98-100 | palantir/docs/foundry/ontology/overview-ontology-scenario.md |
| `language-logic.scenario`: What is a scenario for, and is it a way to version the Ontology's data? | palantir/talks/devcon6/devcon6-07-mZcpr3vX_XY.md:52-52 | palantir/docs/foundry/ontology/overview-ontology-scenario.md |
| `language-logic.scenario`: What is a scenario for, and is it a way to version the Ontology's data? | palantir/talks/devcon6/devcon6-07-mZcpr3vX_XY.md:59-65 | palantir/docs/foundry/ontology/overview-ontology-scenario.md |
| `language-logic.scenario`: What is a scenario for, and is it a way to version the Ontology's data? | palantir/talks/devcon6/devcon6-07-mZcpr3vX_XY.md:71-73 | palantir/docs/foundry/ontology/overview-ontology-scenario.md |
| `language-logic.scenario`: What is a scenario for, and is it a way to version the Ontology's data? | palantir/talks/devcon6/devcon6-07-mZcpr3vX_XY.md:76-78 | palantir/docs/foundry/ontology/overview-ontology-scenario.md |
| `language-logic.scenario`: What is a scenario for, and is it a way to version the Ontology's data? | palantir/talks/devcon6/devcon6-07-mZcpr3vX_XY.md:80-80 | palantir/docs/foundry/ontology/overview-ontology-scenario.md |
| `language-logic.sql-function`: Can a function on the Ontology be written as a parameterized SQL query and published? | palantir/talks/devcon6/devcon6-17-hFbogwIcuEk.md:44-44 | not documented yet |

#### Engine: data (`engine-data`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `engine-data.data-plane`: Which guarantees hold for the data beneath the Ontology when it is stored or computed on an external platform? | palantir/talks/devcon6/devcon6-13-R-JBTgydLy0.md:44-44 | not documented yet |
| `engine-data.sql`: Can the Ontology be queried with SQL, and does SQL keep its security, interfaces, branches and scenarios? | palantir/talks/devcon6/devcon6-13-R-JBTgydLy0.md:36-36 | palantir/docs/foundry/announcements/2026-11-ontology-excerpt.md |
| `engine-data.sql`: Can the Ontology be queried with SQL, and does SQL keep its security, interfaces, branches and scenarios? | palantir/talks/devcon6/devcon6-15-Czuw6QT16ws.md:35-35 | palantir/docs/foundry/announcements/2026-11-ontology-excerpt.md |
| `engine-data.sql`: Can the Ontology be queried with SQL, and does SQL keep its security, interfaces, branches and scenarios? | palantir/talks/devcon6/devcon6-17-hFbogwIcuEk.md:36-36 | palantir/docs/foundry/announcements/2026-11-ontology-excerpt.md |
| `engine-data.sql`: Can the Ontology be queried with SQL, and does SQL keep its security, interfaces, branches and scenarios? | palantir/talks/devcon6/devcon6-17-hFbogwIcuEk.md:40-40 | palantir/docs/foundry/announcements/2026-11-ontology-excerpt.md |

#### Engine: logic (`engine-logic`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `engine-logic.embedded`: Can the Ontology, its functions and models run embedded on a laptop or a device, for tests or at the edge? | palantir/talks/devcon6/devcon6-08-elzenOIEdtI.md:71-71 | palantir/docs/foundry/superrepo/advanced-workflows.md |
| `engine-logic.embedded`: Can the Ontology, its functions and models run embedded on a laptop or a device, for tests or at the edge? | palantir/talks/devcon6/devcon6-08-elzenOIEdtI.md:96-98 | palantir/docs/foundry/superrepo/advanced-workflows.md |
| `engine-logic.models`: Which models can the Ontology's functions and agents call, external, registered or post-trained, and where do they run? | palantir/talks/devcon6/devcon6-12-Kr8D6xm14NU.md:41-45 | palantir/docs/foundry/ontology/models.md |
| `engine-logic.models`: Which models can the Ontology's functions and agents call, external, registered or post-trained, and where do they run? | palantir/talks/devcon6/devcon6-19-U_KHJ5x5-8M.md:40-40 | palantir/docs/foundry/ontology/models.md |

#### Toolchain: data (`toolchain-data`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `toolchain-data.schema-as-code`: Where is a type defined as code changed, and how are existing types brought into the repository? | palantir/talks/devcon6/devcon6-01-sohHJ-RL7xc.md:64-66 | palantir/docs/foundry/superrepo/core-concepts.md |
| `toolchain-data.schema-as-code`: Where is a type defined as code changed, and how are existing types brought into the repository? | palantir/talks/devcon6/devcon6-08-elzenOIEdtI.md:55-55 | palantir/docs/foundry/superrepo/core-concepts.md |
| `toolchain-data.schema-as-code`: Where is a type defined as code changed, and how are existing types brought into the repository? | palantir/talks/devcon6/devcon6-08-elzenOIEdtI.md:60-66 | palantir/docs/foundry/superrepo/core-concepts.md |
| `toolchain-data.schema-as-code`: Where is a type defined as code changed, and how are existing types brought into the repository? | palantir/talks/devcon6/devcon6-08-elzenOIEdtI.md:82-86 | palantir/docs/foundry/superrepo/core-concepts.md |
| `toolchain-data.schema-change-consumers`: How does a breaking schema change reach the code that consumes the Ontology before it is deployed? | palantir/talks/devcon6/devcon6-08-elzenOIEdtI.md:57-57 | palantir/docs/foundry/superrepo/core-concepts.md |
| `toolchain-data.schema-change-consumers`: How does a breaking schema change reach the code that consumes the Ontology before it is deployed? | palantir/talks/devcon6/devcon6-08-elzenOIEdtI.md:89-91 | palantir/docs/foundry/superrepo/core-concepts.md |

#### Toolchain: logic (`toolchain-logic`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `toolchain-logic.observability`: How is each agent execution and its Ontology actions traced, inspected and kept as a record? | palantir/talks/devcon6/devcon6-05-GZHSCMz6Aio.md:55-57 | palantir/docs/foundry/agent-manager/overview.md |
| `toolchain-logic.observability`: How is each agent execution and its Ontology actions traced, inspected and kept as a record? | palantir/talks/devcon6/devcon6-05-GZHSCMz6Aio.md:59-63 | palantir/docs/foundry/agent-manager/overview.md |
| `toolchain-logic.observability`: How is each agent execution and its Ontology actions traced, inspected and kept as a record? | palantir/talks/devcon6/devcon6-05-GZHSCMz6Aio.md:68-74 | palantir/docs/foundry/agent-manager/overview.md |
| `toolchain-logic.observability`: How is each agent execution and its Ontology actions traced, inspected and kept as a record? | palantir/talks/devcon6/devcon6-05-GZHSCMz6Aio.md:79-81 | palantir/docs/foundry/agent-manager/overview.md |
| `toolchain-logic.optimization`: Can an agent be optimized automatically against an objective or its eval suite, and how is a change validated? | palantir/talks/devcon6/devcon6-01-sohHJ-RL7xc.md:59-59 | not documented yet |
| `toolchain-logic.optimization`: Can an agent be optimized automatically against an objective or its eval suite, and how is a change validated? | palantir/talks/devcon6/devcon6-05-GZHSCMz6Aio.md:88-90 | not documented yet |
| `toolchain-logic.optimization`: Can an agent be optimized automatically against an objective or its eval suite, and how is a change validated? | palantir/talks/devcon6/devcon6-05-GZHSCMz6Aio.md:93-99 | not documented yet |
| `toolchain-logic.optimization`: Can an agent be optimized automatically against an objective or its eval suite, and how is a change validated? | palantir/talks/devcon6/devcon6-05-GZHSCMz6Aio.md:104-112 | not documented yet |

#### Toolchain: action (`toolchain-action`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `toolchain-action.branch-scope`: What does a change on a branch affect on main, and are edits made by actions on a branch ever merged? | palantir/talks/devcon6/devcon6-19-U_KHJ5x5-8M.md:36-36 | palantir/docs/foundry/global-branching/core-concepts.md |
| `toolchain-action.deploy-as-code`: How is an Ontology defined as code deployed from its repository to several environments? | palantir/talks/devcon6/devcon6-08-elzenOIEdtI.md:73-75 | palantir/docs/foundry/superrepo/core-concepts.md |
| `toolchain-action.proposal-merge`: Who may propose a branch's merge, what must pass before it, and what blocks it? | palantir/talks/devcon6/devcon6-15-Czuw6QT16ws.md:43-43 | palantir/docs/foundry/global-branching/core-concepts.md |

#### Toolchain: security (`toolchain-security`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `toolchain-security.agent-scope`: Under which identity and scope does an agent built on the Ontology reach its objects? | palantir/talks/devcon6/devcon6-02-6_6OvDIET_w.md:67-67 | palantir/docs/foundry/architecture-center/ontology-system.md |
| `toolchain-security.agent-scope`: Under which identity and scope does an agent built on the Ontology reach its objects? | palantir/talks/devcon6/devcon6-03-ZTw66mjYATo.md:70-72 | palantir/docs/foundry/architecture-center/ontology-system.md |
| `toolchain-security.agent-scope`: Under which identity and scope does an agent built on the Ontology reach its objects? | palantir/talks/devcon6/devcon6-03-ZTw66mjYATo.md:86-86 | palantir/docs/foundry/architecture-center/ontology-system.md |

#### Agents (`agents`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `agents.approval`: Which operations of an agent need a human's explicit approval? | palantir/talks/devcon6/devcon6-03-ZTw66mjYATo.md:98-104 | palantir/docs/foundry/ai-fde/security-and-governance.md |
| `agents.code-execution`: Should an agent process many objects by running code in a sandbox rather than loading them into its context? | palantir/talks/devcon6/devcon6-14-QILBZl9XUmc.md:38-42 | not documented yet |
| `agents.durable-execution`: How does a long-running agent survive a crash and resume without repeating a side effect? | palantir/talks/devcon6/devcon6-03-ZTw66mjYATo.md:56-56 | not documented yet |
| `agents.durable-execution`: How does a long-running agent survive a crash and resume without repeating a side effect? | palantir/talks/devcon6/devcon6-03-ZTw66mjYATo.md:61-61 | not documented yet |
| `agents.durable-execution`: How does a long-running agent survive a crash and resume without repeating a side effect? | palantir/talks/devcon6/devcon6-03-ZTw66mjYATo.md:63-67 | not documented yet |
| `agents.durable-execution`: How does a long-running agent survive a crash and resume without repeating a side effect? | palantir/talks/devcon6/devcon6-03-ZTw66mjYATo.md:77-81 | not documented yet |
| `agents.session-model`: How is an agent's session recorded: as typed context items, events and states rather than free text? | palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:67-67 | palantir/docs/foundry/aip/agent-stack.md |
| `agents.session-model`: How is an agent's session recorded: as typed context items, events and states rather than free text? | palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:76-76 | palantir/docs/foundry/aip/agent-stack.md |
| `agents.stack`: Which layers make up the agent stack, and what must an agent runtime give beyond a model calling tools in a loop? | palantir/talks/devcon6/devcon6-01-sohHJ-RL7xc.md:45-47 | palantir/docs/foundry/agent-builder/overview.md |
| `agents.stack`: Which layers make up the agent stack, and what must an agent runtime give beyond a model calling tools in a loop? | palantir/talks/devcon6/devcon6-02-6_6OvDIET_w.md:65-67 | palantir/docs/foundry/agent-builder/overview.md |
| `agents.stack`: Which layers make up the agent stack, and what must an agent runtime give beyond a model calling tools in a loop? | palantir/talks/devcon6/devcon6-02-6_6OvDIET_w.md:70-72 | palantir/docs/foundry/agent-builder/overview.md |
| `agents.stack`: Which layers make up the agent stack, and what must an agent runtime give beyond a model calling tools in a loop? | palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:50-52 | palantir/docs/foundry/agent-builder/overview.md |
| `agents.stack`: Which layers make up the agent stack, and what must an agent runtime give beyond a model calling tools in a loop? | palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:83-87 | palantir/docs/foundry/agent-builder/overview.md |
| `agents.stage-for-review`: Should an automated change apply at once or be staged for a human's review, and what is decided first? | palantir/talks/devcon6/devcon6-02-6_6OvDIET_w.md:53-53 | palantir/docs/foundry/automate/overview.md |
| `agents.stage-for-review`: Should an automated change apply at once or be staged for a human's review, and what is decided first? | palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:65-65 | palantir/docs/foundry/automate/overview.md |
| `agents.stage-for-review`: Should an automated change apply at once or be staged for a human's review, and what is decided first? | palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:72-74 | palantir/docs/foundry/automate/overview.md |
| `agents.stage-for-review`: Should an automated change apply at once or be staged for a human's review, and what is decided first? | palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:80-80 | palantir/docs/foundry/automate/overview.md |
| `agents.stage-for-review`: Should an automated change apply at once or be staged for a human's review, and what is decided first? | palantir/talks/devcon6/devcon6-07-mZcpr3vX_XY.md:85-93 | palantir/docs/foundry/automate/overview.md |
| `agents.suspend-await`: How does an agent wait hours or weeks for a human, an event or an object's state without holding resources? | palantir/talks/devcon6/devcon6-03-ZTw66mjYATo.md:83-83 | palantir/docs/foundry/agent-sdk/advanced-customization.md |
| `agents.suspend-await`: How does an agent wait hours or weeks for a human, an event or an object's state without holding resources? | palantir/talks/devcon6/devcon6-03-ZTw66mjYATo.md:89-93 | palantir/docs/foundry/agent-sdk/advanced-customization.md |
| `agents.suspend-await`: How does an agent wait hours or weeks for a human, an event or an object's state without holding resources? | palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:54-56 | palantir/docs/foundry/agent-sdk/advanced-customization.md |
| `agents.tools`: Which tools should an agent get over the Ontology: actions, fixed queries, SQL or code, and how are they typed? | palantir/talks/devcon6/devcon6-02-6_6OvDIET_w.md:48-50 | palantir/docs/foundry/agent-builder/core-concepts.md |
| `agents.tools`: Which tools should an agent get over the Ontology: actions, fixed queries, SQL or code, and how are they typed? | palantir/talks/devcon6/devcon6-02-6_6OvDIET_w.md:57-59 | palantir/docs/foundry/agent-builder/core-concepts.md |
| `agents.tools`: Which tools should an agent get over the Ontology: actions, fixed queries, SQL or code, and how are they typed? | palantir/talks/devcon6/devcon6-04-mDGjptFvePY.md:63-63 | palantir/docs/foundry/agent-builder/core-concepts.md |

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
| `why.decisions`: What does the Ontology represent, and which components make up a decision in it? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:54-54 | palantir/docs/foundry/architecture-center/ontology-system.md |
| `why.operating-layer`: Where does the Ontology sit for humans and agents: the layer on which decisions are made, acted on and recorded? | palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:65-65 | palantir/docs/foundry/architecture-center/ontology-system.md |
| `why.operating-layer`: Where does the Ontology sit for humans and agents: the layer on which decisions are made, acted on and recorded? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:101-101 | palantir/docs/foundry/architecture-center/ontology-system.md |

#### Language: data (`language-data`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `language-data.derived-or-stored`: Should a value be stored on the object by a pipeline or derived at query time from properties and links? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:118-120 | palantir/docs/foundry/ontology/derived-properties.md |
| `language-data.interface`: What is an interface, and how does it differ from an object type? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:78-78 | palantir/docs/foundry/ontology/core-concepts.md |
| `language-data.interface-design`: What should an interface capture, and should a shared shape be an interface rather than a type hierarchy? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:70-70 | palantir/docs/foundry/interfaces/interface-overview.md |
| `language-data.interface-design`: What should an interface capture, and should a shared shape be an interface rather than a type hierarchy? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:80-80 | palantir/docs/foundry/interfaces/interface-overview.md |
| `language-data.interface-design`: What should an interface capture, and should a shared shape be an interface rather than a type hierarchy? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:84-86 | palantir/docs/foundry/interfaces/interface-overview.md |
| `language-data.interface-design`: What should an interface capture, and should a shared shape be an interface rather than a type hierarchy? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:88-88 | palantir/docs/foundry/interfaces/interface-overview.md |
| `language-data.interface-design`: What should an interface capture, and should a shared shape be an interface rather than a type hierarchy? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:92-94 | palantir/docs/foundry/interfaces/interface-overview.md |
| `language-data.link-backing`: Should a link be direct or object-backed, with an object that holds the relationship's own properties? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:140-140 | palantir/docs/foundry/ontology/ontology-structural-guidance.md |
| `language-data.link-backing`: Should a link be direct or object-backed, with an object that holds the relationship's own properties? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:142-142 | palantir/docs/foundry/ontology/ontology-structural-guidance.md |
| `language-data.property`: What is a property of an object type, and when should one property be shared by several object types? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:108-110 | palantir/docs/foundry/ontology/core-concepts.md |
| `language-data.struct`: When should related fields be one struct property rather than several flat properties? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:98-100 | palantir/docs/foundry/ontology/ontology-structural-guidance.md |
| `language-data.struct`: When should related fields be one struct property rather than several flat properties? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:102-104 | palantir/docs/foundry/ontology/ontology-structural-guidance.md |
| `language-data.struct`: When should related fields be one struct property rather than several flat properties? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:106-106 | palantir/docs/foundry/ontology/ontology-structural-guidance.md |
| `language-data.struct`: When should related fields be one struct property rather than several flat properties? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:112-112 | palantir/docs/foundry/ontology/ontology-structural-guidance.md |
| `language-data.struct`: When should related fields be one struct property rather than several flat properties? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:114-114 | palantir/docs/foundry/ontology/ontology-structural-guidance.md |

#### Language: logic (`language-logic`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `language-logic.function-on-scenario`: Does a function read and edit a scenario as it does the main Ontology? | palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:138-138 | palantir/docs/foundry/ontology/overview-ontology-scenario.md |
| `language-logic.llm-function-edits`: How may an LLM function edit the Ontology: staged writes applied by an action type, or legacy mode? | palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:96-96 | palantir/docs/foundry/logic/core-concepts.md |
| `language-logic.scenario`: What is a scenario for, and is it a way to version the Ontology's data? | palantir/talks/devcon5/devcon5-01-V_K0XM3_X94.md:82-82 | palantir/docs/foundry/ontology/overview-ontology-scenario.md |
| `language-logic.scenario`: What is a scenario for, and is it a way to version the Ontology's data? | palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:72-72 | palantir/docs/foundry/ontology/overview-ontology-scenario.md |
| `language-logic.scenario`: What is a scenario for, and is it a way to version the Ontology's data? | palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:136-136 | palantir/docs/foundry/ontology/overview-ontology-scenario.md |
| `language-logic.scenario`: What is a scenario for, and is it a way to version the Ontology's data? | palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:150-150 | palantir/docs/foundry/ontology/overview-ontology-scenario.md |
| `language-logic.scenario-lifetime`: How long does a scenario live, how is it rebased onto main, and what limits its merge? | palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:79-79 | palantir/docs/foundry/ontology/overview-ontology-scenario.md |
| `language-logic.scenario-lifetime`: How long does a scenario live, how is it rebased onto main, and what limits its merge? | palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:81-81 | palantir/docs/foundry/ontology/overview-ontology-scenario.md |
| `language-logic.sql-function`: Can a function on the Ontology be written as a parameterized SQL query and published? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:83-85 | not documented yet |
| `language-logic.sql-function`: Can a function on the Ontology be written as a parameterized SQL query and published? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:91-93 | not documented yet |

#### Language: action (`language-action`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `language-action.automation`: What can start an automation, a condition on objects or on time, and which effects may it run? | palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:78-78 | palantir/docs/foundry/automate/effects.md |

#### Language: security (`language-security`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `language-security.design`: How should an Ontology's security be designed, and should object types be split to enforce it? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:136-136 | palantir/docs/foundry/ontology/ontology-structural-guidance.md |
| `language-security.object-policies`: How do object and property security policies decide whether a user sees an object and each property? | palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:114-114 | palantir/docs/foundry/object-permissioning/object-security-policies.md |
| `language-security.object-policies`: How do object and property security policies decide whether a user sees an object and each property? | palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:116-120 | palantir/docs/foundry/object-permissioning/object-security-policies.md |
| `language-security.object-policies`: How do object and property security policies decide whether a user sees an object and each property? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:126-126 | palantir/docs/foundry/object-permissioning/object-security-policies.md |
| `language-security.object-policies`: How do object and property security policies decide whether a user sees an object and each property? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:128-130 | palantir/docs/foundry/object-permissioning/object-security-policies.md |

#### Engine: data (`engine-data`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `engine-data.data-plane`: Which guarantees hold for the data beneath the Ontology when it is stored or computed on an external platform? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:55-55 | not documented yet |
| `engine-data.data-plane`: Which guarantees hold for the data beneath the Ontology when it is stored or computed on an external platform? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:59-59 | not documented yet |
| `engine-data.data-plane`: Which guarantees hold for the data beneath the Ontology when it is stored or computed on an external platform? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:61-63 | not documented yet |
| `engine-data.data-plane`: Which guarantees hold for the data beneath the Ontology when it is stored or computed on an external platform? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:65-65 | not documented yet |
| `engine-data.data-plane`: Which guarantees hold for the data beneath the Ontology when it is stored or computed on an external platform? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:89-89 | not documented yet |
| `engine-data.data-plane`: Which guarantees hold for the data beneath the Ontology when it is stored or computed on an external platform? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:111-113 | not documented yet |
| `engine-data.data-plane`: Which guarantees hold for the data beneath the Ontology when it is stored or computed on an external platform? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:117-123 | not documented yet |
| `engine-data.sql`: Can the Ontology be queried with SQL, and does SQL keep its security, interfaces, branches and scenarios? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:71-71 | palantir/docs/foundry/announcements/2026-11-ontology-excerpt.md |
| `engine-data.sql`: Can the Ontology be queried with SQL, and does SQL keep its security, interfaces, branches and scenarios? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:77-77 | palantir/docs/foundry/announcements/2026-11-ontology-excerpt.md |
| `engine-data.sql`: Can the Ontology be queried with SQL, and does SQL keep its security, interfaces, branches and scenarios? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:97-97 | palantir/docs/foundry/announcements/2026-11-ontology-excerpt.md |
| `engine-data.subscription`: Which object sets can an application subscribe to, and what must it do when the stream falls out of date? | palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:49-49 | palantir/docs/foundry/ontology-sdk/typescript-subscriptions.md |

#### Engine: logic (`engine-logic`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `engine-logic.embedded`: Can the Ontology, its functions and models run embedded on a laptop or a device, for tests or at the edge? | palantir/talks/devcon5/devcon5-06-vckWTAbGly4.md:68-68 | palantir/docs/foundry/superrepo/advanced-workflows.md |
| `engine-logic.models`: Which models can the Ontology's functions and agents call, external, registered or post-trained, and where do they run? | palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:125-129 | palantir/docs/foundry/ontology/models.md |

#### Engine: action (`engine-action`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `engine-action.atomicity`: Is one action applied all or nothing, and is a batch of actions atomic? | palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:141-145 | palantir/docs/foundry/action-types/consistency-guarantees.md |
| `engine-action.atomicity`: Is one action applied all or nothing, and is a batch of actions atomic? | palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:147-147 | palantir/docs/foundry/action-types/consistency-guarantees.md |

#### Toolchain: data (`toolchain-data`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `toolchain-data.schema-as-code`: Where is a type defined as code changed, and how are existing types brought into the repository? | palantir/talks/devcon5/devcon5-01-V_K0XM3_X94.md:87-87 | palantir/docs/foundry/superrepo/core-concepts.md |
| `toolchain-data.schema-as-code`: Where is a type defined as code changed, and how are existing types brought into the repository? | palantir/talks/devcon5/devcon5-06-vckWTAbGly4.md:48-48 | palantir/docs/foundry/superrepo/core-concepts.md |
| `toolchain-data.schema-as-code`: Where is a type defined as code changed, and how are existing types brought into the repository? | palantir/talks/devcon5/devcon5-06-vckWTAbGly4.md:60-62 | palantir/docs/foundry/superrepo/core-concepts.md |
| `toolchain-data.schema-as-code`: Where is a type defined as code changed, and how are existing types brought into the repository? | palantir/talks/devcon5/devcon5-06-vckWTAbGly4.md:64-66 | palantir/docs/foundry/superrepo/core-concepts.md |
| `toolchain-data.schema-as-code`: Where is a type defined as code changed, and how are existing types brought into the repository? | palantir/talks/devcon5/devcon5-06-vckWTAbGly4.md:84-84 | palantir/docs/foundry/superrepo/core-concepts.md |
| `toolchain-data.schema-change-consumers`: How does a breaking schema change reach the code that consumes the Ontology before it is deployed? | palantir/talks/devcon5/devcon5-06-vckWTAbGly4.md:76-76 | palantir/docs/foundry/superrepo/core-concepts.md |
| `toolchain-data.schema-change-consumers`: How does a breaking schema change reach the code that consumes the Ontology before it is deployed? | palantir/talks/devcon5/devcon5-06-vckWTAbGly4.md:78-80 | palantir/docs/foundry/superrepo/core-concepts.md |
| `toolchain-data.sdk`: How does code reach the Ontology's objects, actions and functions through an SDK generated from the schema, and what does it expose? | palantir/talks/devcon5/devcon5-06-vckWTAbGly4.md:50-54 | palantir/docs/foundry/developer-console/overview.md |

#### Toolchain: logic (`toolchain-logic`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `toolchain-logic.observability`: How is each agent execution and its Ontology actions traced, inspected and kept as a record? | palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:111-113 | palantir/docs/foundry/agent-manager/overview.md |

#### Toolchain: security (`toolchain-security`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `toolchain-security.agent-scope`: Under which identity and scope does an agent built on the Ontology reach its objects? | palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:86-98 | palantir/docs/foundry/architecture-center/ontology-system.md |

#### Method (`method`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `method.kitchen-sink`: Which columns of a source become properties, and which stay out of the object type? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:82-82 | palantir/docs/foundry/ontology/ontology-anti-patterns.md |
| `method.model-reality`: How is a source dataset turned into object types that model the domain rather than its tables? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:64-64 | palantir/docs/foundry/ontology/ontology-best-practices.md |
| `method.principles`: Which design principles apply, in which order of priority, and when may one be compromised? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:62-62 | palantir/docs/foundry/ontology/ontology-best-practices.md |
| `method.principles`: Which design principles apply, in which order of priority, and when may one be compromised? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:72-74 | palantir/docs/foundry/ontology/ontology-best-practices.md |
| `method.rule-of-three`: When should duplicated object types or logic be refactored into a shared one? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:66-66 | palantir/docs/foundry/ontology/ontology-best-practices.md |
| `method.stable-core`: May a core object type in production be changed, and how is it extended safely? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:68-68 | palantir/docs/foundry/ontology/ontology-best-practices.md |
| `method.system-silos`: Should each source system get its own object type for the same real-world entity? | palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:132-134 | palantir/docs/foundry/ontology/ontology-anti-patterns.md |

#### Agents (`agents`)

| Decision | Said | Confirmed by |
| --- | --- | --- |
| `agents.durable-execution`: How does a long-running agent survive a crash and resume without repeating a side effect? | palantir/talks/devcon5/devcon5-01-V_K0XM3_X94.md:73-73 | not documented yet |
| `agents.durable-execution`: How does a long-running agent survive a crash and resume without repeating a side effect? | palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:67-69 | not documented yet |
| `agents.durable-execution`: How does a long-running agent survive a crash and resume without repeating a side effect? | palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:122-122 | not documented yet |
| `agents.handoff`: Should an agent ask a human for input, or hand work to another agent, through objects of the Ontology? | palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:87-87 | not documented yet |
| `agents.handoff`: Should an agent ask a human for input, or hand work to another agent, through objects of the Ontology? | palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:118-118 | not documented yet |
| `agents.platform-agent-capabilities`: What may an agent that builds on the platform create and change: functions, applications, triggers, pipelines? | palantir/talks/devcon5/devcon5-01-V_K0XM3_X94.md:68-68 | palantir/docs/foundry/ai-fde/overview.md |
| `agents.platform-agent-capabilities`: What may an agent that builds on the platform create and change: functions, applications, triggers, pipelines? | palantir/talks/devcon5/devcon5-03-pyudERNI1Qo.md:109-111 | palantir/docs/foundry/ai-fde/overview.md |
| `agents.platform-agent-capabilities`: What may an agent that builds on the platform create and change: functions, applications, triggers, pipelines? | palantir/talks/devcon5/devcon5-03-pyudERNI1Qo.md:113-115 | palantir/docs/foundry/ai-fde/overview.md |
| `agents.stack`: Which layers make up the agent stack, and what must an agent runtime give beyond a model calling tools in a loop? | palantir/talks/devcon5/devcon5-07-YLBnmtqeljw.md:50-50 | palantir/docs/foundry/agent-builder/overview.md |
| `agents.suspend-await`: How does an agent wait hours or weeks for a human, an event or an object's state without holding resources? | palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:71-73 | palantir/docs/foundry/agent-sdk/advanced-customization.md |
| `agents.suspend-await`: How does an agent wait hours or weeks for a human, an event or an object's state without holding resources? | palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:99-99 | palantir/docs/foundry/agent-sdk/advanced-customization.md |
| `agents.suspend-await`: How does an agent wait hours or weeks for a human, an event or an object's state without holding resources? | palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:101-101 | palantir/docs/foundry/agent-sdk/advanced-customization.md |
| `agents.suspend-await`: How does an agent wait hours or weeks for a human, an event or an object's state without holding resources? | palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:106-108 | palantir/docs/foundry/agent-sdk/advanced-customization.md |
| `agents.tools`: Which tools should an agent get over the Ontology: actions, fixed queries, SQL or code, and how are they typed? | palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:57-57 | palantir/docs/foundry/agent-builder/core-concepts.md |
| `agents.tools`: Which tools should an agent get over the Ontology: actions, fixed queries, SQL or code, and how are they typed? | palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:79-79 | palantir/docs/foundry/agent-builder/core-concepts.md |
