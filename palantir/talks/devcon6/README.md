# DevCon 6 (July 2026)

## 1. Agents That Do Real Work | Hype Reel (4:08, hype-reel)
- File: [devcon6-01-sohHJ-RL7xc.md](devcon6-01-sohHJ-RL7xc.md)
- Speakers: Unknown speaker 1; Unknown speaker 2; Unknown speaker 3; Unknown speaker 4; Unknown speaker 5; Unknown speaker 6
- Organizations: n/a
- Products: Orchestrator, Agent Engine, Agent SDK, AIP Evolve, SuperRepo, Foundry, Ontology, Palantir
- Summary: A hype reel for DevCon 6 that mixes Palantir presenter clips with customer and builder reactions. It introduces the Agent Stack, a set of products for production agents, and frames agent trust as the main bottleneck. Orchestrator is described as providing suspension, durability and isolation. Agent Engine and Agent SDK, AIP Evolve (stated to cut latency by 60 to 90%) and the SuperRepo developer experience are teased. A maritime example shows an Agent Engine agent rerouting ships after a human rejects an alert.

## 2. Ankit Shankar Opening Remarks (9:30, keynote)
- File: [devcon6-02-6_6OvDIET_w.md](devcon6-02-6_6OvDIET_w.md)
- Speakers: Ankit Shankar
- Organizations: n/a
- Products: Palantir, AIP, AIP Assist, AIP Analyst, Ontology, Orchestrator, Agent Engine, Agent SDK, Agent Builder, Agent Manager, AIP Evolve
- Summary: Opening remarks that frame DevCon 6 around agents doing real work in production. The speaker builds a trivial agent in code to show why production agents are hard: tool state machines, multiplayer interaction, untyped tool parameters, rendering sessions for decision-makers, durable execution, security, retries and model migration. He then launches the Agent Stack and walks through its layers: Orchestrator, Agent Engine, Agent SDK, Agent Builder, Agent Manager and AIP Evolve, all built on the Ontology.

## 3. Product Launch: Agent Infrastructure Layer: Orchestrator (17:30, product-launch)
- File: [devcon6-03-ZTw66mjYATo.md](devcon6-03-ZTw66mjYATo.md)
- Speakers: Dan Becker
- Organizations: n/a
- Products: Orchestrator, Foundry, Cordite, Ontology, Palantir
- Summary: Dan Becker launches Orchestrator, the durable-execution infrastructure layer of the Agent Stack. He builds a patient discharge agent and shows how it fails in production: lost state, non-deterministic context variables, duplicate side effects, inability to wait, and no replay. Orchestrator fixes these with two SDK methods, orchestrator.run (a durable ledger with exactly-once execution) and orchestrator.signal (suspension with no resources held). He covers microVM isolation, sub-agent orchestration, security and the architecture (queue, event loop, Cordite, signal services), then runs a TypeScript demo.

## 4. Product Launch: Agent Engine (19:50, product-launch)
- File: [devcon6-04-mDGjptFvePY.md](devcon6-04-mDGjptFvePY.md)
- Speakers: Natasha Armbrust
- Organizations: Claude Code
- Products: Agent Engine, Agent SDK, Orchestrator, Agent Builder, Agent Manager, AI FDE, AIP Analyst, Ontology, Palantir
- Summary: Natasha Armbrust introduces Agent Engine, the API and runtime layer that hosts agent primitives, and the Agent SDK built on top of it, running on Orchestrator. She explains design lessons: agents come in many shapes, the real world is asynchronous and concurrent, and every participant needs a different view. Using a patient discharge demo she introduces three primitives (context items, events, effects) that form a distributed state machine, adds nurse approval, a typed UI and invalidation when a new lab result arrives. The Agent SDK is in beta at DevCon, with Agent Builder and a management application coming.

## 5. Product Launch: Agent Observability & Optimization (16:16, product-launch)
- File: [devcon6-05-GZHSCMz6Aio.md](devcon6-05-GZHSCMz6Aio.md)
- Speakers: Speaker 1; Colton
- Organizations: n/a
- Products: AIP, AIP Autopilot, AIP Logic, Orchestrator, Agent Engine, AIP Inspect, Agent Timeline, AIP Evolve, AI FDE, Ontology
- Summary: The session argues that "production ready" agents need observability and continuous optimization, not just primitives such as Agent Engine. A demo in AIP Autopilot follows a Delivery Fulfillment Agent handling an urgent work order, viewed through AIP Logic, the Orchestrator durable-compute ledger, AIP Inspect and Agent Timeline. The second half launches AIP Evolve, which hands an optimization goal, validation strategy and constraints to AI FDE. In the demo it cut latency on a work-order agent by 60 to 90 percent.

## 6. Code in Prod: AIP Evolve x Tampa General Hospital for Optimized Care (14:53, code-in-prod)
- File: [devcon6-06-WLleqr4GEAw.md](devcon6-06-WLleqr4GEAw.md)
- Speakers: David Satcher; Colton Rusch
- Organizations: Tampa General Hospital, Palantir
- Products: AIP, AIP Evolve, AIP Logic, Ontology, OSDK
- Summary: A Tampa General Hospital physician leader explains why utilization reviews are costly, high-stakes documents and how AI built on the hospital Ontology raised staff capacity. He says mass deployment brought large AI bills, and AIP Evolve cut them by almost 70 percent. Colton Rusch demonstrates Evolve on the Utilization Management Review Hub: a model swap and prompt rewrite cut cost 68 percent with expert review preferring the new version 90 percent of the time, and a deterministic TypeScript function replaced GPT calls in 84 percent of cases.

## 7. Code in Prod: Scenario Agents x HD Hyundai Oilbank for Blending Disruptions (12:06, code-in-prod)
- File: [devcon6-07-mZcpr3vX_XY.md](devcon6-07-mZcpr3vX_XY.md)
- Speakers: Simon; Jinho Kim
- Organizations: HD Hyundai Oilbank, Palantir
- Products: Foundry, Ontology, Scenarios, Workshop
- Summary: HD Hyundai Oilbank describes its Product Scheduling System (PSS), built on the Ontology, for refinery blending and shipping schedules. Frequent disruptions such as delayed vessels force costly manual replanning of hundreds of cells in Excel-like workflows. Palantir presents a rebuilt Scenarios feature, now a first-class Ontology primitive, in which an agent drafts, validates and cost-optimizes schedules in a sandbox before a human merges them to production. The session ends by announcing that scenario agents have shipped to everyone.

## 8. Product Launch: DevX: SuperRepo & Agent Development (17:24, product-launch)
- File: [devcon6-08-elzenOIEdtI.md](devcon6-08-elzenOIEdtI.md)
- Speakers: Ramzi Karam; John
- Organizations: Palantir, GitHub, CircleCI
- Products: Foundry, Ontology, SuperRepo, Embedded Ontology, OSDK, Workshop, Marketplace, Foundry CLI
- Summary: The presenter introduces SuperRepo, a monorepo that defines the whole application stack (Ontology objects, links, functions, actions, front end and agents) in code, built on top of the Ontology. A local embedded Ontology written in Rust gives a fast developer loop for humans and coding agents without waiting for CI. A live incident-triage demo adds a service object, a foreign key and agent changes, with some live hiccups. SuperRepo is in beta for DevCon users and reaches customer stacks by the end of the month; pipelines, an agent SDK and Python are still to come.

## 9. Deep Dive: Security Forge: Wielding Agents for Defensive Cyber (14:49, deep-dive)
- File: [devcon6-09-hymyfucOgSo.md](devcon6-09-hymyfucOgSo.md)
- Speakers: Nick
- Organizations: Palantir
- Products: Security Forge, AIP, Ontology, MCP
- Summary: Nick, an infrastructure security engineer at Palantir, describes how Palantir evolved from single Claude Code sessions to a multi-agent architecture enriched with internal engineering context, resulting in Security Forge. Security Forge closes the vulnerability remediation loop by detecting, validating, remediating and learning, coordinated through the Ontology. Orchestrators for service types, languages and vulnerability classes are modeled in the ontology and run by an execution engine, with findings grounded in CVE, CWE, MITRE ATT&CK and D3FEND. Agent introspection and write-back to the ontology make each run improve on the last.

## 10. Code in Prod: Apollo x NVIDIA for Sovereign AI (14:40, code-in-prod)
- File: [devcon6-10-IDZVaKc6MGQ.md](devcon6-10-IDZVaKc6MGQ.md)
- Speakers: Vasil; Tim
- Organizations: NVIDIA
- Products: Apollo, AIP, AIP Logic, Foundry, Ontology, Nemotron, NVIDIA NIM
- Summary: Vasil of Palantir and Tim of NVIDIA present a joint approach to sovereign AI that avoids a trade-off between owning the stack and frontier capability. Tim covers the Nemotron 3 family, including the 550 billion parameter Nemotron 3 Ultra, and NVIDIA NIM microservices. Vasil explains Apollo as the operating system for software delivery with a hub-and-spoke architecture and no ingress to spokes. A demo imports the Nemotron-3-Ultra NIM into an Apollo hub through a Release Importer, deploys the AIP proxy, registers the model in AIP, and uses it in AIP Logic.

## 11. Deep Dive: Design Patterns for Human-Agent Collaboration (16:52, deep-dive)
- File: [devcon6-11-O7aeOmnbCuo.md](devcon6-11-O7aeOmnbCuo.md)
- Speakers: Emmeline; Lida; Filip
- Organizations: Palantir
- Products: Agent Engine, Orchestrator, OSDK, AI FDE, Foundry, Ontology
- Summary: Three Palantir product designers present design patterns for human-agent collaboration, organized as common UX mistakes and fixes. The mistakes are opaque agent decisions, agent workflows separated from human workflows, and plain markdown responses that are dead ends. A bonus section addresses apps that look like AI slop, proposing a shared OSDK components library, design.md and agent skills, including skills as Foundry resources supported in AI FDE.

## 12. Feature Release: Bring Your Own Model to AIP with Registered Models (1:55, feature-release)
- File: [devcon6-12-Kr8D6xm14NU.md](devcon6-12-Kr8D6xm14NU.md)
- Speakers: Saakshaat
- Organizations: n/a
- Products: AIP, Foundry, AI FDE
- Summary: Saakshaat of the AIP Infra team introduces Registered Models, a way to bring models from any provider or account into Foundry and use them across AIP apps. Models can come from a hosted provider through a REST API Data Connection or from a compute module in Foundry. The demo registers a Gemma 4 model running in a compute module through Control Panel and then uses it in AI FDE. Compute modules backed by registered models support LLM federation and self-hosted, sovereign AI.

## 13. Feature Release: SQL Studio, Incremental Job Debugging & Time Travel in the Data Plane (1:43, feature-release)
- File: [devcon6-13-R-JBTgydLy0.md](devcon6-13-R-JBTgydLy0.md)
- Speakers: Daniel
- Organizations: n/a
- Products: Foundry, SQL Studio, AIP, Ontology
- Summary: Daniel from the Data Plane team presents three launches since the last DevCon. SQL Studio is generally available as a dedicated SQL environment running on managed warm compute pools with routing to engines such as Trino. Incremental job debugging now has standardized reports across resource and compute types. Time Travel lets users inspect a table at different points in time, and Data Bisect searches history for the moment a value first appeared.

## 14. Feature Release: Code Execution for AIP Agents (1:03, feature-release)
- File: [devcon6-14-QILBZl9XUmc.md](devcon6-14-QILBZl9XUmc.md)
- Speakers: Krish
- Organizations: n/a
- Products: AIP, Chatbot Studio, AIP Analyst, OSDK
- Summary: Krish from the Agent Infra team presents agentic code execution infrastructure, a shared sandbox where agents run code and iterate on files. It was built after nearly every agent on Chatbot Studio needed code execution. AIP Analyst already uses it with SQL and Python, no-code agents can use it in Chatbot Studio, and an SDK serves pro-code workflows. Custom environments with arbitrary libraries are planned through OSDK.

## 15. Feature Release: Native SQL, Widget Controls & Visual Rebasing in Workshop (1:11, feature-release)
- File: [devcon6-15-Czuw6QT16ws.md](devcon6-15-Czuw6QT16ws.md)
- Speakers: Landon
- Organizations: n/a
- Products: Workshop, Ontology, Ontology SQL, AIP
- Summary: Landon, a group lead at Palantir, presents three Workshop features. SQL variables can be added directly to a Workshop app, built on upcoming SQL ontology functions. Widget display optimization gives control over mount and unmount behavior. A visual branch rebasing UX replaces line-by-line JSON comparison with no-code review in the UI.

## 16. Feature Release: Interfaces in Workshop (1:03, feature-release)
- File: [devcon6-16--QAUe2SoJFs.md](devcon6-16--QAUe2SoJFs.md)
- Speakers: Minghao
- Organizations: n/a
- Products: Workshop, Ontology, AIP Logic, AI FDE
- Summary: Minghao of the Ontology team announces interface support in Workshop. Builders can create interface object set variables and build an app against an interface so that all conforming object types work, shown in separate tabs or one table. Interfaces also work with most other widgets. Partial support exists in AIP Logic and Automate, with AI FDE support coming soon.

## 17. Feature Release: Query the Ontology Directly in Ontology SQL (1:01, feature-release)
- File: [devcon6-17-hFbogwIcuEk.md](devcon6-17-hFbogwIcuEk.md)
- Speakers: Gaetan
- Organizations: n/a
- Products: Ontology SQL, Ontology, Foundry, OSDK
- Summary: Gaetan of Object Set Service announces Ontology SQL, a rewritten ontology query engine that parses, plans, optimizes and runs SQL directly against ontology storage. It supports ontology governance and modeling primitives such as interfaces, derived properties, branching and scenarios, using the Spark SQL and ANSI dialect. A platform SDK endpoint is released, and SQL native functions are a new kind of Foundry function with parameters from the DECLARE statement.

## 18. Feature Release: LLM Evals in Pipeline Builder (2:02, feature-release)
- File: [devcon6-18-0oIygFB-014.md](devcon6-18-0oIygFB-014.md)
- Speakers: Unknown speaker 1
- Organizations: n/a
- Products: Pipeline Builder, AIP, AIP Evals
- Summary: A presenter demonstrates LLM evaluations in Pipeline Builder using a pipeline that summarizes action items from construction site messages. The demo creates an evaluation on an LLM node with test data and an output dataset, then adds a string length evaluator and an LLM-as-a-judge evaluator. After running, results show average and passing percentage; a changed prompt is rerun, compared with the old run, and a prompt diff allows reverting.

## 19. Feature Release: Global Branching & Bulk Model Migration in Workflow Lineage (1:08, feature-release)
- File: [devcon6-19-U_KHJ5x5-8M.md](devcon6-19-U_KHJ5x5-8M.md)
- Speakers: James
- Organizations: n/a
- Products: Workflow Lineage, Workflow Builder, AIP Logic
- Summary: James from the Workflow Lineage and Workflow Builder team announces global branching in Workflow Lineage, including bulk editing, validation and branch-change color modes. Workflow Lineage also supports bulk model upgrading, letting users migrate all AIP Logic functions using one model to another in one click. Workflow Builder adds loop and subgraph node types, multi-run test runs, previews of past failed runs, and Marketplace and global branching support.

## 20. Feature Release: Text Extract in AIP Workflow Optimization (0:44, feature-release)
- File: [devcon6-20-zDxL3OHLpqM.md](devcon6-20-zDxL3OHLpqM.md)
- Speakers: Christian
- Organizations: n/a
- Products: AIP Logic, AIP
- Summary: Christian demonstrates the new native PDF extraction block in AIP Logic. The demo sets start and end pages to extract only the first page, shows raw text and markdown extraction, and shows a layout-preserving mode that splits each page into image blocks, text blocks and tables with bounding boxes, language data and reading order. This lets downstream LLMs consume unstructured data with better context.

## 21. Startup Fellowship 002: Infiltrate Bio (5:57, startup-fellowship)
- File: [devcon6-21-4aIIO8lBtC4.md](devcon6-21-4aIIO8lBtC4.md)
- Speakers: Jon Chen
- Organizations: Infiltrate Bio, Georgia Tech, IsoPlexis
- Products: Foundry, Ontology, AIP
- Summary: Jon Chen, CEO and co-founder of Infiltrate Bio, describes a platform that optimizes cell and immune therapies for solid tumors by recreating tumor blood vessel physiology on a chip and observing how cells behave. The platform produces large amounts of unstructured data, so the company built on Foundry, modeling sensor runs and cell tracks as ontology objects forming a digital twin. In about 8 weeks Foundry took them from an internal analysis tool toward a SaaS product. A dashboard demo compares cell products across development stages, with an AI analyst assisting reporting.

## 22. Startup Fellowship 002: Antonine (5:31, startup-fellowship)
- File: [devcon6-22-0OVIL8Yb4dA.md](devcon6-22-0OVIL8Yb4dA.md)
- Speakers: Zach Wilson
- Organizations: Antonine
- Products: Foundry, Ontology
- Summary: Zach Wilson presents Antonine, a deal-intelligence product for private equity firms, family offices and real estate investors. It turns a deal teaser into a diligence screen, a first-pass IC memo and a pre-populated financial model in under 10 minutes, work that he says takes an analyst 6 to 10 hours. A demo shows an Excel model saved as a template into the Ontology and a teaser uploaded to produce a scored digest, memo and populated model. He closes with why Foundry mattered, citing the Ontology, agent orchestration and multi-tenant security. The transcript has a short gap between 02:35 and 03:50 in the source.

## 23. Startup Fellowship 002: Monq (7:36, startup-fellowship)
- File: [devcon6-23-g7HncApSIR0.md](devcon6-23-g7HncApSIR0.md)
- Speakers: Jared Staron
- Organizations: Monq, Pacific Aluminum Corp, Claude, Cursor, GitHub, React
- Products: Foundry, Ontology, OSDK
- Summary: Jared Staron presents Monq, an AI-powered procurement intelligence platform, and its Negotiation Intelligence Engine (NIE). The NIE generates a supplier negotiation playbook in one click and answers freeform questions through an agent. The stack has four layers on Foundry (data, Ontology, a Claude agent in a Foundry compute module, and a React UI using the OSDK) and is managed as infrastructure as code in a single GitHub monorepo via the Palantir MCP server and REST APIs. A demo shows playbook generation for Pacific Aluminum Corp and a follow-up question answered with MCP tools. Monq is onboarding production clients, starting with a major Turkish automotive manufacturer.

## 24. Startup Fellowship 002: Balto Energy (7:30, startup-fellowship)
- File: [devcon6-24-quawnFQ0V-o.md](devcon6-24-quawnFQ0V-o.md)
- Speakers: Frank Chen
- Organizations: Balto Energy, Northern Pacific, Salesforce
- Products: Foundry, Ontology
- Summary: Frank Chen presents Balto Energy, a vertical AI roll-up of home energy companies that acquires solar and battery contractors and rebuilt the company around Foundry and the Ontology in three months. He describes a single company context graph operationalized in Foundry, with production use cases such as campaign automation and sales-task agents, and two loops: a contractor loop that captures tacit knowledge, and a homeowner loop that builds physics-based digital twins to underwrite energy outcomes. He gives figures for acquisition multiples, campaign speed, hours saved and simulation scale, and closes with scaling plans including term sheets, a first priced round and tax-offset sales.

## 25. Startup Fellowship 002: Elmeeda (6:19, startup-fellowship)
- File: [devcon6-25-WmHu-sO42fk.md](devcon6-25-WmHu-sO42fk.md)
- Speakers: Abdu Kholmatov; Tony
- Organizations: Elmeeda, Fyda Freightliner
- Products: Foundry, Ontology
- Summary: Abdu Kholmatov presents Elmeeda, which builds a decision and execution layer for fleet maintenance. Its AI agent Tony reads engine and fleet data when a truck breaks down, chooses a repair shop, calls the driver and coordinates cargo handling. A live demo shows a DEF system fault on unit 3820 handled by phone. He states Tony cuts a decision that takes a human coordinator 30 to 40 minutes, grounds every decision in one Ontology on Foundry, and is live across 2,000 power units, with plans to extend to other heavy-asset industries.

