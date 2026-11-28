# DevCon 7 (October 2026)

## 1. Beating the Frontier with Sovereign AI (4:29, hype-reel)
- File: [devcon7-01-rlfYLQzzrcQ.md](devcon7-01-rlfYLQzzrcQ.md)
- Speakers: Shyam Sankar; Unknown speakers 2-21
- Organizations: Palantir, Claude
- Products: AIP, Orchestrator, Agent Builder, AIP Logic, AI FDE, Model Studio, Regional GPU Hubs, OSDK, Ontology, Gemma
- Summary: A DevCon 7 hype reel on sovereign AI, built from short clips. Speakers define sovereignty as ownership of the value an organization creates, argue that trust and operational benchmarks matter more than frontier-model scores, and show a tuned four billion parameter model reaching about 73% balanced accuracy with 20% as many false alerts. It announces Regional GPU Hubs for AIP and multi-adapter deployments, teases several upcoming features, and ends with hackathon participants describing how fine-tuning custom models and the new toolkit let them beat the frontier in 36 hours.

## 2. Agent Stack (25:20, product-launch)
- File: [devcon7-02-ZZEv9ZwtVXw.md](devcon7-02-ZZEv9ZwtVXw.md)
- Speakers: Natasha Armbrust; Xin Yi
- Organizations: Palantir, Agent Air
- Products: Agent Builder, Agent Manager, Agent Engine, Orchestrator, Agent SDK, Ontology, AIP Logic, Chatbot Studio, OSDK, Workshop, Ontology SQL, Automate
- Summary: Natasha Armbrust and Xin Yi launch Agent Builder and Agent Manager, completing the Agent Stack introduced at the previous DevCon. Using an airline rebooking agent, they present five lessons from production agents and model the agent as a state machine built on sessions, context items and events. A demo shows a basic Agent Builder agent improved with logic before the agent runs, custom tools and a code execution sandbox, with a chart of speed, quality and cost across heavy, medium and light models. Natasha then shows Agent Manager debugging, an Agent SDK agent, Automate-driven live-update events and adapters for existing SDKs.

## 3. Own Your Evals (15:07, deep-dive)
- File: [devcon7-03-Y8noCH9zjLk.md](devcon7-03-Y8noCH9zjLk.md)
- Speakers: Asbjørn; Ankit; Faisal; Christian
- Organizations: Palantir
- Products: AIP, Ontology, Scenarios, AIP Evolve, Agent Manager
- Summary: Asbjørn, Ankit, Faisal and Christian argue that organizations must own their evals because public benchmarks are static proxies that cannot say which model gets passengers home. Using the airline rebooking agent from the previous talk, they show how production sessions captured through the Ontology become test cases, how graders run inside Ontology scenarios, and how a new Ontology snapshotting feature replays the exact world state so tests stay valid when data changes. AIP Evolve then runs experiments and a model sweep to propose a cheaper model and a logic fix that passes all eval cases. They tie this to sovereignty and a single connected loop for operations and model training.

## 4. Training & Compute Primitives (27:17, product-launch)
- File: [devcon7-04-qxeQQFSyY6k.md](devcon7-04-qxeQQFSyY6k.md)
- Speakers: Gaurav; Alex
- Organizations: McCarthy
- Products: AIP, Agent Engine, AIP Evolve, AIP Evals, Ontology, Model Studio, Rubix, Iceberg, Regional GPU Hubs, Multimodal Data Plane (MMDP), LoRA, SFT, RLVR, Gemma, AIP Autopilot, Foundry
- Summary: Gaurav and Alex present the observability, training and compute layers of the AIP agent stack. Telemetry storage moved to Iceberg tables with security marking propagation, and a trace curation service turns traces into datasets. Model Studio gains post-training (including LoRA adapters and RLVR), shown in a demo that fine-tunes a refund-triage agent on ontology-curated traces so it beats the base model and a frontier model. Regional GPU Hubs and Multi-Adapter Deployments are launched for deploying post-trained models cheaply.

## 5. Fine-Tuning x McCarthy for Improved Cost Certainty (9:22, code-in-prod)
- File: [devcon7-05--DwUZpvHjsg.md](devcon7-05--DwUZpvHjsg.md)
- Speakers: Vova Koval; Leo Deuker
- Organizations: McCarthy Building Companies, Palantir
- Products: Foundry, Model Studio, Ontology, AIP Evals, AIP, Regional GPU Hubs, LoRA, SFT, Apollo, Rubix, Multimodal Data Plane (MMDP)
- Summary: McCarthy Building Companies and Palantir describe fine-tuning a small open-weight model in Foundry's Model Studio to flag RFIs that may require a change order. About 110,000 historical RFIs labeled for cost impact were refined using ontology links to change orders, then used for supervised fine-tuning on a GPU hub. The tuned four-billion-parameter model reached about 73% balanced accuracy, beating a frontier model baseline at a fraction of the cost and with 20% as many false alerts.

## 6. Embedding LLMs at the Edge x HD Hyundai for Sea Trials (10:25, code-in-prod)
- File: [devcon7-06-7iBVrkvlYR4.md](devcon7-06-7iBVrkvlYR4.md)
- Speakers: Jinsoo; Greg
- Organizations: HD Hyundai, Palantir, Google
- Products: Foundry, Ontology, Embedded Ontology, OSDK, Ontology Manager, AIP, Mimesis, Gemma
- Summary: HD Hyundai and Palantir show an offline progressive web app built with the OSDK on Embedded Ontology for ship sea trials, where connectivity is unreliable. The app reads and edits ontology data offline and syncs when reconnected. An open Gemma model downloaded from Foundry runs on-device through WebGPU to transcribe voice, fill forms, and generate titles and comments. The packaging is a Foundry artifact called Mimesis, offered to attendees.

## 7. Data Sovereignty with Multi-Modal Data Plane (21:15, product-launch)
- File: [devcon7-07-8DQPp2hp0xc.md](devcon7-07-8DQPp2hp0xc.md)
- Speakers: Ted; Zander
- Organizations: Palantir, Databricks, Snowflake, BigQuery
- Products: Foundry, Multimodal Data Plane (MMDP), Iceberg, Virtual Tables, SQL Studio, Pipeline Builder, Ontology, Pipeline Agents, Code Repositories
- Summary: Ted and Zander explain data sovereignty in Foundry for the data and the compute and logic layers. The Iceberg catalog is now generally available, with branch schemas, transactional builds, managed maintenance, time travel and a compare tool demonstrated. For compute and logic, they cover one-click conversion between DataFusion and Spark in Pipeline Builder, Pipeline Agents that convert PySpark to Polars, adjudicated runtime upgrades, managed profiles and upcoming Serverless Python Transforms running a trivial job in 0.66 seconds instead of 22.

