Rendered by `python3 -I -B ci/check_palantir.py --render` from the front matter of the session files under palantir/talks/ and palantir/index/routes.jsonl; do not edit it by hand.

# Said at devcon7, by cell

Each route of role said: the decision, the transcript lines, and the docs copy that confirms it or `not documented yet`. Cite a talk as a talk ("said at <event>"), never as documentation.

## Why the Ontology (`why`)

- `why.operating-layer`: Where does the Ontology sit for humans and agents: the layer on which decisions are made, acted on and recorded? · palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:83-91 · confirmed by palantir/docs/foundry/architecture-center/ontology-system.md

## Language: action (`language-action`)

- `language-action.automation`: What can start an automation, a condition on objects or on time, and which effects may it run? · palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:121-123 · confirmed by palantir/docs/foundry/aip/agent-stack.md

## Engine: data (`engine-data`)

- `engine-data.data-plane`: Which guarantees hold for the data beneath the Ontology when it is stored or computed on an external platform? · palantir/talks/devcon7/devcon7-07-8DQPp2hp0xc.md:51-53 · confirmed by palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md

## Engine: logic (`engine-logic`)

- `engine-logic.embedded`: Can the Ontology, its functions and models run embedded on a laptop or a device, for tests or at the edge? · palantir/talks/devcon7/devcon7-06-7iBVrkvlYR4.md:82-84 · not documented yet
- `engine-logic.models`: Which models can the Ontology's functions and agents call, external, registered or post-trained, and where do they run? · palantir/talks/devcon7/devcon7-01-rlfYLQzzrcQ.md:69-69 · not documented yet
- `engine-logic.models`: Which models can the Ontology's functions and agents call, external, registered or post-trained, and where do they run? · palantir/talks/devcon7/devcon7-04-qxeQQFSyY6k.md:72-74 · not documented yet
- `engine-logic.models`: Which models can the Ontology's functions and agents call, external, registered or post-trained, and where do they run? · palantir/talks/devcon7/devcon7-04-qxeQQFSyY6k.md:110-112 · not documented yet

## Toolchain: logic (`toolchain-logic`)

- `toolchain-logic.eval-edits`: How is a function that edits the Ontology evaluated without changing the real Ontology? · palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:77-81 · not documented yet
- `toolchain-logic.eval-edits`: How is a function that edits the Ontology evaluated without changing the real Ontology? · palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:121-127 · confirmed by palantir/docs/foundry/aip-evals/ontology-edits.md
- `toolchain-logic.eval-edits`: How is a function that edits the Ontology evaluated without changing the real Ontology? · palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:143-153 · not documented yet
- `toolchain-logic.eval-verdict`: Where do an evaluation suite's cases come from, how does it decide pass or fail, and what must a custom evaluator return? · palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:109-119 · not documented yet
- `toolchain-logic.observability`: How is each agent execution and its Ontology actions traced, inspected and kept as a record? · palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:125-129 · confirmed by palantir/docs/foundry/agent-manager/overview.md
- `toolchain-logic.observability`: How is each agent execution and its Ontology actions traced, inspected and kept as a record? · palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:141-141 · confirmed by palantir/docs/foundry/agent-manager/overview.md
- `toolchain-logic.observability`: How is each agent execution and its Ontology actions traced, inspected and kept as a record? · palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:75-75 · confirmed by palantir/docs/foundry/agent-manager/overview.md
- `toolchain-logic.optimization`: Can an agent be optimized automatically against an objective or its eval suite, and how is a change validated? · palantir/talks/devcon7/devcon7-03-Y8noCH9zjLk.md:165-171 · confirmed by palantir/docs/foundry/aip-evolve/overview.md

## Agents (`agents`)

- `agents.code-execution`: Should an agent process many objects by running code in a sandbox rather than loading them into its context? · palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:105-107 · not documented yet
- `agents.platform-agent-capabilities`: What may an agent that builds on the platform create and change: functions, applications, triggers, pipelines? · palantir/talks/devcon7/devcon7-07-8DQPp2hp0xc.md:90-90 · confirmed by palantir/docs/foundry/announcements/2026-08.md
- `agents.session-model`: How is an agent's session recorded: as typed context items, events and states rather than free text? · palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:77-79 · confirmed by palantir/docs/foundry/aip/agent-stack.md
- `agents.session-model`: How is an agent's session recorded: as typed context items, events and states rather than free text? · palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:91-93 · confirmed by palantir/docs/foundry/aip/agent-stack.md
- `agents.stack`: Which layers make up the agent stack, and what must an agent runtime give beyond a model calling tools in a loop? · palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:63-63 · confirmed by palantir/docs/foundry/aip/agent-stack.md
- `agents.stack`: Which layers make up the agent stack, and what must an agent runtime give beyond a model calling tools in a loop? · palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:65-69 · confirmed by palantir/docs/foundry/aip/agent-stack.md
- `agents.stack`: Which layers make up the agent stack, and what must an agent runtime give beyond a model calling tools in a loop? · palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:75-75 · not documented yet
- `agents.stack`: Which layers make up the agent stack, and what must an agent runtime give beyond a model calling tools in a loop? · palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:133-135 · confirmed by palantir/docs/foundry/aip/agent-stack.md
- `agents.tools`: Which tools should an agent get over the Ontology: actions, fixed queries, SQL or code, and how are they typed? · palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:101-103 · confirmed by palantir/docs/foundry/agent-builder/core-concepts.md
- `agents.tools`: Which tools should an agent get over the Ontology: actions, fixed queries, SQL or code, and how are they typed? · palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:111-115 · not documented yet
