# DevCon 5

## 1. Hype Reel (3:03, hype-reel)
- File: [devcon5-01-V_K0XM3_X94.md](devcon5-01-V_K0XM3_X94.md)
- Speakers: Unknown speaker 1; Unknown speaker 2; Unknown speaker 3; Unknown speaker 4; Unknown speaker 5; Unknown speaker 6; Unknown speaker 7; Unknown speaker 8; Unknown speaker 9; Unknown speaker 10; Unknown speaker 11; Unknown speaker 12; Unknown speaker 13; Unknown speaker 14; Unknown speaker 15; Unknown speaker 16; Unknown speaker 17; Unknown speaker 18; Unknown speaker 19; Unknown speaker 20
- Organizations: n/a
- Products: AI FDE, AIP Logic, Orchestrator, Ontology, Scenarios, Foundry CLI, SuperRepo, Foundry, AIP
- Summary: A short montage of clips from DevCon 5 speakers and attendees. Topics include building compounding agentic systems with AI FDE, AI FDE creating and modifying AIP Logic, the new Orchestrator for long-running function executions, Scenarios as a persistent sandbox in the Ontology, and pro-code developer tooling in Foundry (Foundry CLI, SuperRepo). It closes with a customer anecdote of an agent system built in two days through AI FDE.

## 2. Akshay Krishnaswamy Opening Remarks (6:50, keynote)
- File: [devcon5-02-4wJMa-wMBUA.md](devcon5-02-4wJMa-wMBUA.md)
- Speakers: Akshay Krishnaswamy
- Organizations: n/a
- Products: Ontology
- Summary: Akshay Krishnaswamy opens DevCon 5, the fifth DevCon in about 15 months, by describing the human-computer symbiosis seen with coding agents and asking how to get the same leverage across enterprise operations. He argues that vibe-coded point applications do not compound, and that agents need an encoded decision space, secure sandboxed evolution and simulation of real-world consequences, which is the role of the Ontology. He calls for agent-composable integration, flexible orchestration and validation anchored in real operations, and closes on human-agent teaming that produces "alpha" rather than "beta".

## 3. Product Launch: AI FDE (15:57, product-launch)
- File: [devcon5-03-pyudERNI1Qo.md](devcon5-03-pyudERNI1Qo.md)
- Speakers: Speaker 1; Speaker 2
- Organizations: OSHA
- Products: AI FDE, AIP, AIP Logic, AIP Evals, Workshop, Ontology, Foundry, Automate
- Summary: The session launches new capabilities in AI FDE through a running demo. A manual safety-incident triage process at a notional manufacturer is turned into an agent. AI FDE explores the Ontology and OSHA documents, builds an AIP Logic function, writes and runs an eval suite, and debugs it from 90% failing to 90% passing in one iteration. Ontology-linked user feedback is then used by AI FDE to fix failures through evals-driven development, and a second agent is built to ask clarifying questions on vague feedback. The closing slides announce AI FDE creating and editing Workshop applications and Automates, automatic mode switching, smart context management and Solution Design tools.

## 4. Product Launch: Enterprise Automation (16:49, product-launch)
- File: [devcon5-04-JDtWhYXHj5k.md](devcon5-04-JDtWhYXHj5k.md)
- Speakers: Matt Hawes; Vishesh
- Organizations: Commonwealth Care
- Products: Orchestrator, Ontology, AIP Logic, Workflow Builder, OSDK, Workshop, Foundry, AIP, Automate
- Summary: Matt Hawes and Vishesh launch Orchestrator, a new execution runtime for long-running, durable, interruptible and traceable functions, along with observability features and an object set watcher for live-reloading OSDK and Workshop applications. They demo a medical payer pre-authorization workflow in which an orchestration agent evaluates payer criteria, asks a human for missing information through an Ontology object, suspends on an await condition, and resumes when a document is uploaded and an approval email arrives. Workflow Builder is then used to show metrics such as P99 duration, model usage and line-by-line log search across executions. Orchestrator is announced as available to try in the build sessions.

## 5. Product Launch: Ontology Foundations (16:54, product-launch)
- File: [devcon5-05-dz20P3j3GMc.md](devcon5-05-dz20P3j3GMc.md)
- Speakers: Kevin; Laura
- Organizations: n/a
- Products: Ontology, Scenarios, Object Security Policies, OSDK, Workflow Lineage, Foundry
- Summary: Kevin and Laura present new foundational Ontology features for agentic workflows through a notional operating room scheduling app that Laura built over a weekend. A nurse uses a voice agent to build scheduling options in Ontology Scenarios, an administrator edits and merges the scenario into production, and the merge triggers an outbound voice call that verifies the patient's identity before sharing details. They then explain Object Security Policies, the security layers on voice agents (network control, model security, identity checks), the Workflow Lineage view of the app, and transactions for atomic multi-action functions. Some features are still in development but are available in some form on the DevCon stack.

## 6. Product Launch: Developer Experience (8:18, product-launch)
- File: [devcon5-06-vckWTAbGly4.md](devcon5-06-vckWTAbGly4.md)
- Speakers: John
- Organizations: n/a
- Products: Foundry, Ontology Manager, Ontology, Code Repositories, Dev Console, OSDK, Foundry CLI, SuperRepo, Embedded Ontology
- Summary: John previews the future of developer experience in Foundry. He first walks through the many UI steps needed today to build a full-stack app (ontology, function back end, Dev Console front end with an Ontology SDK). He then demos a new Foundry CLI that scaffolds the same stack as code in one repo (the "super repo") in about 8 seconds, runs it locally with the Embedded Ontology, and propagates code and ontology changes through the generated SDK into the React app with hot reload.

## 7. Product Launch: Mindkit (10:29, product-launch)
- File: [devcon5-07-YLBnmtqeljw.md](devcon5-07-YLBnmtqeljw.md)
- Speakers: Ben
- Organizations: n/a
- Products: AI Hivemind, Ontology, AIP Logic, AI FDE, Foundry
- Summary: Ben presents AI Hivemind (session title "Mindkit"), a capability that dynamically creates swarms of agents on the fly, orchestrated through the Ontology, to solve complex problems. In a demo he plays a military operational planner responding to a natural disaster, where Hivemind frames the problem, generates ideas, spawns tailored critique and planning agents, and writes all work back to the Ontology. He explains the building blocks (AIP Logic functions on Automate conditions, deployed through Marketplace), the iterative "annealing" refinement process, and the hand-off of finished plans to AI FDE for execution.

## 8. Deep Dive: Interoperability at Scale with the Multimodal Data Plane (18:13, deep-dive)
- File: [devcon5-08-0tdfM8SIbz8.md](devcon5-08-0tdfM8SIbz8.md)
- Speakers: Ted
- Organizations: Databricks, BigQuery, Snowflake, Palantir
- Products: Foundry, AIP, Multimodal Data Plane (MMDP), Virtual Tables, Iceberg, Furnace, SQL Studio, Ontology SQL, Pipeline Builder, Ontology, Ontology Manager, Workshop, AI FDE, MCP
- Summary: Ted, who co-leads the data plane group, introduces the Multimodal Data Plane (MMDP) as the open data and compute architecture beneath Foundry and AIP, organized into core, storage and compute pillars. He deep dives on two areas. First, the new SQL console, the Furnace dataset query engine, and SQL functions, with a demo from a dataset query to an ontology function, plus a roadmap of integrations. Second, federated compute, including a deep Snowflake integration that lets Foundry-authored Pipeline Builder transforms run on Snowflake over Iceberg tables.

## 9. Deep Dive: Advanced Ontology (24:39, deep-dive)
- File: [devcon5-09-_b2qsKz_Ifk.md](devcon5-09-_b2qsKz_Ifk.md)
- Speakers: Landon Carter
- Organizations: Palantir
- Products: Ontology, Foundry, AIP, Gotham, Pipeline Builder, AIP Logic, Workshop, OSDK, Object Security Policies
- Summary: Landon Carter walks through advanced Ontology features and four Ontology design principles borrowed from software engineering: domain-driven design, Don't Repeat Yourself, Open-Closed, and Producer Extends, Consumer Super. He covers interfaces (including multi-inheritance), structs with reducers and struct main fields, derived properties, security layering up to sub-cell security and entity resolution, and object-backed link types, tying each feature back to the principles. The talk argues the Ontology is effectively the software powering an organization and that its depth is battle-tested from Gotham through Foundry and AIP.

## 10. Deep Dive: Agentic Acceleration at Army Software Factory (25:01, deep-dive)
- File: [devcon5-10-Osa9yw_IFgc.md](devcon5-10-Osa9yw_IFgc.md)
- Speakers: Lieutenant Colonel Mark Escue; Alan Monahan
- Organizations: Army Software Factory, U.S. Army
- Products: Foundry, AI FDE, AIP Logic, Ontology, Palantir, AI Hivemind
- Summary: Lieutenant Colonel Mark Escue introduces the Army Software Factory, and Alan Monahan demonstrates an agentic pipeline that converts legacy SAS forecasting code into Foundry transforms for an Army training-forecasting process. The pipeline has five stages: decompose, warnings, reconnaissance, decode to pseudocode, and encode into Foundry transforms with an assessment agent, orchestrator agent, transform contracts, subagents and a compilation agent. Humans review warnings and recon reports. The team reports converting a six-file model in about two weeks of effort and processing six files in about an hour, and shares best practices.

