---
title: "Pro-code agents"
source_url: "https://www.palantir.com/docs/foundry/agents/overview/"
category: "AIP agents"
date_copied: "2026-11-19"
notes: "Copied by the ws-lifecycle Opus Lead at the user's order of 2026-11-19 (the Ontology as the base of the life cycle), from the Markdown the page embeds in its page data."
---

# Pro-code agents

You can use third-party agent SDKs in Code Repositories to build agents backed by a large language model (LLM). A pro-code agent is custom logic written in a Foundry code repository and published as a Foundry function. The agent can reason over a prompt and call tools that read and write data in your environment. Supported third-party agent SDKs include the Claude Agent SDK, OpenAI Agents SDK, and Google ADK.

Pro-code agents can accomplish tasks such as reading and writing Ontology data, building platform resources, and migrating legacy systems. For more ways to use pro-code agents, see the [use cases documentation](/docs/foundry/agents/use-cases/).

Pro-code agents authenticate against the [Ontology SDK (OSDK)](/docs/foundry/ontology-sdk/overview/), [Ontology MCP (OMCP)](/docs/foundry/ontology-mcp/overview/), and [Palantir MCP](/docs/foundry/palantir-mcp/overview/) with scoped permissions out of the box. You do not need to pass a client ID and secret to call tools. After you publish a pro-code agent, you can call it from [Workshop](/docs/foundry/workshop/overview/) or the [Ontology SDK](/docs/foundry/ontology-sdk/overview/) without any additional configuration.

## How pro-code agents work

A pro-code agent is defined in a code repository created from an agent template. The template includes:

1. **An OSDK client** bound to your selected Ontology, used to read and write Ontology data.
2. **Ontology MCP and Palantir MCP configuration**, exposing Ontology resources and platform tools to the agent's LLM.
3. **The agent's logic**, where you define the prompt, the tools the agent can call, and how the agent consumes the model's response stream.

When you publish the agent, Foundry registers it with an Ontology binding and an agent API name. The [published](/docs/foundry/agents/publish-and-call/) agent is exposed as an asynchronous function. We recommend triggering agents from [Automate](/docs/foundry/automate/overview/), but you can also call them from Workshop, the Ontology SDK, and Ontology actions.

## Key capabilities

* **Scoped permissions out of the box:** Pro-code agents authenticate against OSDK, OMCP, and Palantir MCP with [scoped permissions](/docs/foundry/agents/scoped-permissions/) automatically. You do not wire up client credentials manually to use tools.
* **Templates for the Claude Agent SDK, OpenAI Agents SDK, and Google ADK:** Create your pro-code agent from a [template](/docs/foundry/agents/agent-templates/) for the [Claude Agent SDK ↗](https://platform.claude.com/docs/en/agent-sdk/typescript), [OpenAI Agents SDK ↗](https://openai.github.io/openai-agents-js/), or [Google Agent Development Kit (ADK) ↗](https://google.github.io/adk-docs/). Each template ships with simplified configuration for OMCP, Palantir MCP, and the OSDK client, with common setup provided by the agent library.
* **Published with an Ontology binding and agent API name:** Every pro-code agent is [published](/docs/foundry/agents/publish-and-call/) with an Ontology binding and an agent API name, making its function callable from both Workshop and OSDK.
* **Developed with Global Branching:** Develop, test, and publish a [pro-code agent on a global branch](/docs/foundry/agents/branching/) alongside branched Ontology and application changes without affecting `main`.
* **Guided walkthrough:** After you create a pro-code agent, a **Build agents in Foundry** landing page walks you through the [next steps](/docs/foundry/agents/create-agent/) of building, publishing, and calling your agent.
* **Build your agent with Continue:** Use Palantir MCP with [Continue ↗](https://www.continue.dev/) to [manage both the SDK and the OMCP scope](/docs/foundry/agents/build-agent-continue/) attached to the pro-code agent, directly from your editor.

## Next steps

* [Build your first pro-code agent in Foundry.](/docs/foundry/agents/create-agent/)

