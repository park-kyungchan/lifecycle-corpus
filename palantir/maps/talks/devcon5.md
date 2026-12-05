Rendered by `python3 -I -B ci/check_palantir.py --render` from the front matter of the session files under palantir/talks/ and palantir/index/routes.jsonl; do not edit it by hand.

# Said at devcon5, by cell

Each route of role said: the decision, the transcript lines, and the docs copy that confirms it or `not documented yet`. Cite a talk as a talk ("said at <event>"), never as documentation.

## Why the Ontology (`why`)

- `why.decisions`: What does the Ontology represent, and which components make up a decision in it? · palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:57-57 · confirmed by palantir/docs/foundry/architecture-center/ontology-system.md
- `why.operating-layer`: Where does the Ontology sit for humans and agents: the layer on which decisions are made, acted on and recorded? · palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:68-68 · confirmed by palantir/docs/foundry/architecture-center/ontology-system.md
- `why.operating-layer`: Where does the Ontology sit for humans and agents: the layer on which decisions are made, acted on and recorded? · palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:104-104 · confirmed by palantir/docs/foundry/architecture-center/ontology-system.md

## Language: data (`language-data`)

- `language-data.derived-or-stored`: Should a value be stored on the object by a pipeline or derived at query time from properties and links? · palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:121-123 · confirmed by palantir/docs/foundry/ontology/derived-properties.md
- `language-data.interface`: What is an interface, and how does it differ from an object type? · palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:81-81 · confirmed by palantir/docs/foundry/ontology/core-concepts.md
- `language-data.interface-design`: What should an interface capture, and should a shared shape be an interface rather than a type hierarchy? · palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:73-73 · confirmed by palantir/docs/foundry/interfaces/interface-overview.md
- `language-data.interface-design`: What should an interface capture, and should a shared shape be an interface rather than a type hierarchy? · palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:83-83 · confirmed by palantir/docs/foundry/interfaces/interface-overview.md
- `language-data.interface-design`: What should an interface capture, and should a shared shape be an interface rather than a type hierarchy? · palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:89-89 · not documented yet
- `language-data.interface-design`: What should an interface capture, and should a shared shape be an interface rather than a type hierarchy? · palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:91-91 · confirmed by palantir/docs/foundry/interfaces/interface-overview.md
- `language-data.interface-design`: What should an interface capture, and should a shared shape be an interface rather than a type hierarchy? · palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:95-97 · confirmed by palantir/docs/foundry/interfaces/interface-overview.md
- `language-data.link-backing`: Should a link be direct or object-backed, with an object that holds the relationship's own properties? · palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:143-143 · confirmed by palantir/docs/foundry/ontology/ontology-structural-guidance.md
- `language-data.link-backing`: Should a link be direct or object-backed, with an object that holds the relationship's own properties? · palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:145-145 · confirmed by palantir/docs/foundry/ontology/ontology-structural-guidance.md
- `language-data.struct`: When should related fields be one struct property rather than several flat properties? · palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:101-103 · confirmed by palantir/docs/foundry/ontology/ontology-structural-guidance.md
- `language-data.struct`: When should related fields be one struct property rather than several flat properties? · palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:105-107 · confirmed by palantir/docs/foundry/ontology/ontology-structural-guidance.md
- `language-data.struct`: When should related fields be one struct property rather than several flat properties? · palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:109-109 · confirmed by palantir/docs/foundry/ontology/ontology-structural-guidance.md
- `language-data.struct`: When should related fields be one struct property rather than several flat properties? · palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:115-115 · confirmed by palantir/docs/foundry/ontology/ontology-structural-guidance.md
- `language-data.struct`: When should related fields be one struct property rather than several flat properties? · palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:117-117 · confirmed by palantir/docs/foundry/ontology/ontology-structural-guidance.md

## Language: logic (`language-logic`)

- `language-logic.function-on-scenario`: Does a function read and edit a scenario as it does the main Ontology? · palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:141-141 · confirmed by palantir/docs/foundry/ontology/overview-ontology-scenario.md
- `language-logic.llm-function-edits`: How may an LLM function edit the Ontology: staged writes applied by an action type, or legacy mode? · palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:99-99 · confirmed by palantir/docs/foundry/logic/core-concepts.md
- `language-logic.scenario`: What is a scenario for, and is it a way to version the Ontology's data? · palantir/talks/devcon5/devcon5-01-V_K0XM3_X94.md:85-85 · confirmed by palantir/docs/foundry/ontology/overview-ontology-scenario.md
- `language-logic.scenario`: What is a scenario for, and is it a way to version the Ontology's data? · palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:75-75 · confirmed by palantir/docs/foundry/ontology/overview-ontology-scenario.md
- `language-logic.scenario`: What is a scenario for, and is it a way to version the Ontology's data? · palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:139-139 · confirmed by palantir/docs/foundry/ontology/overview-ontology-scenario.md
- `language-logic.scenario`: What is a scenario for, and is it a way to version the Ontology's data? · palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:153-153 · confirmed by palantir/docs/foundry/ontology/overview-ontology-scenario.md
- `language-logic.scenario-lifetime`: How long does a scenario live, how is it rebased onto main, and what limits its merge? · palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:82-82 · confirmed by palantir/docs/foundry/ontology/overview-ontology-scenario.md
- `language-logic.sql-function`: Can a function on the Ontology be written as a parameterized SQL query and published? · palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:86-88 · confirmed by palantir/docs/foundry/announcements/2026-11.md
- `language-logic.sql-function`: Can a function on the Ontology be written as a parameterized SQL query and published? · palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:94-96 · confirmed by palantir/docs/foundry/announcements/2026-11.md

## Language: action (`language-action`)

- `language-action.automation`: What can start an automation, a condition on objects or on time, and which effects may it run? · palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:81-81 · confirmed by palantir/docs/foundry/automate/effects.md

## Language: security (`language-security`)

- `language-security.design`: How should an Ontology's security be designed, and should object types be split to enforce it? · palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:139-139 · confirmed by palantir/docs/foundry/ontology/ontology-structural-guidance.md
- `language-security.object-policies`: How do object and property security policies decide whether a user sees an object and each property? · palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:117-117 · confirmed by palantir/docs/foundry/object-permissioning/object-security-policies.md
- `language-security.object-policies`: How do object and property security policies decide whether a user sees an object and each property? · palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:119-123 · confirmed by palantir/docs/foundry/object-permissioning/object-security-policies.md
- `language-security.object-policies`: How do object and property security policies decide whether a user sees an object and each property? · palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:129-129 · confirmed by palantir/docs/foundry/object-permissioning/object-security-policies.md
- `language-security.object-policies`: How do object and property security policies decide whether a user sees an object and each property? · palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:133-133 · not documented yet

## Engine: data (`engine-data`)

- `engine-data.data-plane`: Which guarantees hold for the data beneath the Ontology when it is stored or computed on an external platform? · palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:62-62 · confirmed by palantir/docs/foundry/architecture-center/multimodal-data-plane.md
- `engine-data.data-plane`: Which guarantees hold for the data beneath the Ontology when it is stored or computed on an external platform? · palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:64-66 · confirmed by palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md
- `engine-data.data-plane`: Which guarantees hold for the data beneath the Ontology when it is stored or computed on an external platform? · palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:68-68 · confirmed by palantir/docs/foundry/architecture-center/multimodal-data-plane.md
- `engine-data.data-plane`: Which guarantees hold for the data beneath the Ontology when it is stored or computed on an external platform? · palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:114-116 · confirmed by palantir/docs/foundry/architecture-center/multimodal-data-plane.md
- `engine-data.data-plane`: Which guarantees hold for the data beneath the Ontology when it is stored or computed on an external platform? · palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:120-126 · confirmed by palantir/docs/foundry/architecture-center/multimodal-data-plane.md
- `engine-data.sql`: Can the Ontology be queried with SQL, and does SQL keep its security, interfaces, branches and scenarios? · palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:74-74 · confirmed by palantir/docs/foundry/announcements/2026-11.md
- `engine-data.sql`: Can the Ontology be queried with SQL, and does SQL keep its security, interfaces, branches and scenarios? · palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:80-80 · confirmed by palantir/docs/foundry/announcements/2026-11.md
- `engine-data.sql`: Can the Ontology be queried with SQL, and does SQL keep its security, interfaces, branches and scenarios? · palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:100-100 · confirmed by palantir/docs/foundry/announcements/2026-11.md

## Engine: logic (`engine-logic`)

- `engine-logic.embedded`: Can the Ontology, its functions and models run embedded on a laptop or a device, for tests or at the edge? · palantir/talks/devcon5/devcon5-06-vckWTAbGly4.md:71-71 · confirmed by palantir/docs/foundry/superrepo/advanced-workflows.md
- `engine-logic.models`: Which models can the Ontology's functions and agents call, external, registered or post-trained, and where do they run? · palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:128-132 · not documented yet

## Engine: action (`engine-action`)

- `engine-action.atomicity`: Is one action applied all or nothing, and is a batch of actions atomic? · palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:144-148 · confirmed by palantir/docs/foundry/action-types/consistency-guarantees.md
- `engine-action.atomicity`: Is one action applied all or nothing, and is a batch of actions atomic? · palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:150-150 · confirmed by palantir/docs/foundry/action-types/consistency-guarantees.md

## Toolchain: data (`toolchain-data`)

- `toolchain-data.schema-as-code`: Where is a type defined as code changed, and how are existing types brought into the repository? · palantir/talks/devcon5/devcon5-01-V_K0XM3_X94.md:90-90 · confirmed by palantir/docs/foundry/superrepo/core-concepts.md
- `toolchain-data.schema-as-code`: Where is a type defined as code changed, and how are existing types brought into the repository? · palantir/talks/devcon5/devcon5-06-vckWTAbGly4.md:63-65 · confirmed by palantir/docs/foundry/superrepo/core-concepts.md
- `toolchain-data.schema-change-consumers`: How does a breaking schema change reach the code that consumes the Ontology before it is deployed? · palantir/talks/devcon5/devcon5-06-vckWTAbGly4.md:79-79 · confirmed by palantir/docs/foundry/superrepo/core-concepts.md
- `toolchain-data.schema-change-consumers`: How does a breaking schema change reach the code that consumes the Ontology before it is deployed? · palantir/talks/devcon5/devcon5-06-vckWTAbGly4.md:81-83 · confirmed by palantir/docs/foundry/superrepo/core-concepts.md
- `toolchain-data.sdk`: How does code reach the Ontology's objects, actions and functions through an SDK generated from the schema, and what does it expose? · palantir/talks/devcon5/devcon5-06-vckWTAbGly4.md:53-57 · confirmed by palantir/docs/foundry/developer-console/overview.md

## Toolchain: logic (`toolchain-logic`)

- `toolchain-logic.observability`: How is each agent execution and its Ontology actions traced, inspected and kept as a record? · palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:114-116 · confirmed by palantir/docs/foundry/agent-manager/overview.md

## Toolchain: security (`toolchain-security`)

- `toolchain-security.agent-scope`: Under which identity and scope does an agent built on the Ontology reach its objects? · palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:89-101 · confirmed by palantir/docs/foundry/architecture-center/ontology-system.md

## Method (`method`)

- `method.kitchen-sink`: Which columns of a source become properties, and which stay out of the object type? · palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:85-85 · confirmed by palantir/docs/foundry/ontology/ontology-anti-patterns.md
- `method.model-reality`: How is a source dataset turned into object types that model the domain rather than its tables? · palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:67-67 · confirmed by palantir/docs/foundry/ontology/ontology-best-practices.md
- `method.principles`: Which design principles apply, in which order of priority, and when may one be compromised? · palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:67-71 · confirmed by palantir/docs/foundry/ontology/ontology-best-practices.md
- `method.rule-of-three`: When should duplicated object types or logic be refactored into a shared one? · palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:69-69 · confirmed by palantir/docs/foundry/ontology/ontology-best-practices.md
- `method.stable-core`: May a core object type in production be changed, and how is it extended safely? · palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:71-71 · confirmed by palantir/docs/foundry/ontology/ontology-best-practices.md
- `method.system-silos`: Should each source system get its own object type for the same real-world entity? · palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:135-137 · not documented yet

## Agents (`agents`)

- `agents.durable-execution`: How does a long-running agent survive a crash and resume without repeating a side effect? · palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:70-72 · not documented yet
- `agents.handoff`: Should an agent ask a human for input, or hand work to another agent, through objects of the Ontology? · palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:90-90 · not documented yet
- `agents.handoff`: Should an agent ask a human for input, or hand work to another agent, through objects of the Ontology? · palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:121-121 · confirmed by palantir/docs/foundry/aip/agent-stack.md
- `agents.platform-agent-capabilities`: What may an agent that builds on the platform create and change: functions, applications, triggers, pipelines? · palantir/talks/devcon5/devcon5-01-V_K0XM3_X94.md:71-71 · confirmed by palantir/docs/foundry/ai-fde/overview.md
- `agents.platform-agent-capabilities`: What may an agent that builds on the platform create and change: functions, applications, triggers, pipelines? · palantir/talks/devcon5/devcon5-03-pyudERNI1Qo.md:112-114 · confirmed by palantir/docs/foundry/announcements/2026-08.md
- `agents.platform-agent-capabilities`: What may an agent that builds on the platform create and change: functions, applications, triggers, pipelines? · palantir/talks/devcon5/devcon5-03-pyudERNI1Qo.md:116-118 · confirmed by palantir/docs/foundry/ai-fde/overview.md
- `agents.suspend-await`: How does an agent wait hours or weeks for a human, an event or an object's state without holding resources? · palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:74-76 · confirmed by palantir/docs/foundry/agent-sdk/advanced-customization.md
- `agents.suspend-await`: How does an agent wait hours or weeks for a human, an event or an object's state without holding resources? · palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:102-102 · not documented yet
- `agents.suspend-await`: How does an agent wait hours or weeks for a human, an event or an object's state without holding resources? · palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:104-104 · not documented yet
- `agents.suspend-await`: How does an agent wait hours or weeks for a human, an event or an object's state without holding resources? · palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:109-111 · confirmed by palantir/docs/foundry/agent-sdk/advanced-customization.md
- `agents.tools`: Which tools should an agent get over the Ontology: actions, fixed queries, SQL or code, and how are they typed? · palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:82-82 · confirmed by palantir/docs/foundry/agent-builder/core-concepts.md
