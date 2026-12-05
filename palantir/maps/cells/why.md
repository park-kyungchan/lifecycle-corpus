Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/concepts.json, palantir/index/decisions.jsonl, palantir/index/routes.jsonl and palantir/index/conflicts.jsonl; do not edit it by hand.

# Why the Ontology (`why`)

What the Ontology is and why it exists: it represents the decisions of an enterprise as data, logic, action and security, it is a Language, an Engine and a Toolchain rather than a semantic layer, and it gives humans and agents one representation to work on in a closed loop that keeps the lineage of each decision.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the docs passage that decides it; also: a passage that adds to it; said: what a talk said (a talk, never documentation), the latest first. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict: every value with its lines, date and class,
  which value is current and why; the conflicts of this cell close the map.

## `why.decisions`: What does the Ontology represent, and which components make up a decision in it?

- decides: palantir/docs/foundry/architecture-center/ontology-system.md:25-25 · docs copy · § How the Ontology models decisions
- decides: palantir/docs/foundry/ontology/why-ontology.md:17-17 · docs copy, copied 2026-11-20 · § Why create an Ontology?
- decides: palantir/docs/foundry/ontology/why-ontology.md:22-31 · docs copy, copied 2026-11-20 · § Why create an Ontology?
- also: palantir/docs/foundry/architecture-center/ontology-system.md:29-33 · docs copy · § How the Ontology models decisions
- also: palantir/docs/foundry/ontology/overview.md:15-15 · docs copy · § Ontology building
- also: palantir/docs/foundry/ontology/why-ontology.md:137-139 · docs copy, copied 2026-11-20 · § Learning from decisions
- also: palantir/docs/foundry/platform-overview/overview.md:28-28 · docs copy · § The Ontology
- also: palantir/docs/foundry/platform-overview/overview.md:34-38 · docs copy · § Decision components
- also: palantir/writing/blog/connecting-agents-to-decisions-277dee8ddb40.md:21-28 · publisher writing: blog, copied 2026-11-20 · § Connecting Agents to Decisions
- also: palantir/writing/blog/connecting-ai-to-decisions-with-the-palantir-ontology-c73f7b0a1a72.md:12-18 · publisher writing: blog, copied 2026-11-20 · § Connecting AI to Decisions with the Palantir Ontology
- said (latest): palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:57-57 · talk transcript, devcon5 · § [00:00-04:03] Introduction and Ontology journey · confirmed by palantir/docs/foundry/architecture-center/ontology-system.md

## `why.operating-layer`: Where does the Ontology sit for humans and agents: the layer on which decisions are made, acted on and recorded?

- decides: palantir/docs/foundry/architecture-center/ontology-system.md:13-13 · docs copy · § The Ontology system
- decides: palantir/docs/foundry/ontology/why-ontology.md:17-17 · docs copy, copied 2026-11-20 · § Why create an Ontology?
- also: palantir/docs/foundry/architecture-center/ontology-system.md:75-77 · docs copy · § A digital representation of your world
- also: palantir/docs/foundry/ontology/why-ontology.md:35-39 · docs copy, copied 2026-11-20 · § Data
- also: palantir/docs/foundry/ontology/why-ontology.md:130-130 · docs copy, copied 2026-11-20 · § Learning from decisions
- also: palantir/docs/foundry/platform-overview/overview.md:101-101 · docs copy · § Actions
- also: palantir/writing/blog/connecting-agents-to-decisions-277dee8ddb40.md:41-41 · publisher writing: blog, copied 2026-11-20 · § Connecting Agents to Decisions
- also: palantir/writing/blog/connecting-agents-to-decisions-277dee8ddb40.md:132-132 · publisher writing: blog, copied 2026-11-20 · § Connecting Agents to Decisions
- also: palantir/writing/blog/connecting-ai-to-decisions-with-the-palantir-ontology-c73f7b0a1a72.md:30-32 · publisher writing: blog, copied 2026-11-20 · § **Data**
- also: palantir/writing/blog/connecting-ai-to-decisions-with-the-palantir-ontology-c73f7b0a1a72.md:124-124 · publisher writing: blog, copied 2026-11-20 · § **Action**
- also: palantir/writing/blog/ontology-oriented-software-development-68d7353fdb12.md:329-347 · publisher writing: blog, copied 2026-11-20 · § Ontology-Oriented Software Development
- said (latest): palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:83-91 · talk transcript, devcon7 · § [03:31-05:54] Sovereignty and platform building blocks · confirmed by palantir/docs/foundry/architecture-center/ontology-system.md
- said: palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:68-68 · talk transcript, devcon5 · § [02:24-04:52] What enterprise automation takes · confirmed by palantir/docs/foundry/architecture-center/ontology-system.md
- said: palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:104-104 · talk transcript, devcon5 · § [11:16-12:28] Deep dive: where MMDP sits in AIP · confirmed by palantir/docs/foundry/architecture-center/ontology-system.md

## `why.semantic-layer`: Is the Ontology a semantic layer over data, or a system of many components?

- decides: palantir/docs/foundry/architecture-center/ontology-system.md:57-59 · docs copy · § The Ontology Language, Ontology Engine, and Ontology Toolchain
- also: palantir/docs/foundry/architecture-center/aip-architecture.md:24-27 · docs copy, copied 2026-11-20 · § AIP architecture
- also: palantir/docs/foundry/architecture-center/ontology-system.md:61-63 · docs copy · § The Ontology Language, Ontology Engine, and Ontology Toolchain
- also: palantir/docs/foundry/architecture-center/ontology-system.md:65-65 · docs copy · § The Ontology Language, Ontology Engine, and Ontology Toolchain
- also: palantir/docs/foundry/architecture-center/platforms.md:27-33 · docs copy · § AIP, Foundry, and Apollo: An Enterprise Operating System
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:50-50 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs
- also: palantir/writing/blog/ontology-oriented-software-development-68d7353fdb12.md:85-91 · publisher writing: blog, copied 2026-11-20 · § Ontology-Oriented Software Development
