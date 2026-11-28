---
title: "Documentation | How-to guides > Build a pro-code agent with Continue"
source_url: "https://www.palantir.com/docs/foundry/agents/build-agent-continue/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-11-28"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Build a pro-code agent with Continue

You can use [Palantir MCP](/docs/foundry/palantir-mcp/overview/) with [Continue ↗](https://www.continue.dev/) to build your agent directly from your editor using natural-language prompts. Continue can help with any part of building your agent, including managing the [Ontology SDK (OSDK)](/docs/foundry/ontology-sdk/overview/) and [Ontology MCP (OMCP)](/docs/foundry/ontology-mcp/overview/) attached to the agent without leaving your development environment.

![Using Continue to build an Agent in the code repository.](/docs/resources/foundry/agents/agent-continue.png)

## Capabilities

Using Palantir MCP with Continue, you can perform the following:

* Write and iterate on any part of your agent, such as updating the system prompt, defining arguments, or adding custom tools.
* Manage the Ontology resources available to your agent through the OSDK and OMCP.
* Publish your agent.

## Prerequisites

Before you begin, ensure that you have the following:

* An agent repository created using the [agent template](/docs/foundry/agents/agent-templates/). See [Build a pro-code agent in Foundry](/docs/foundry/agents/create-agent/).
* [Palantir MCP](/docs/foundry/palantir-mcp/installation/) installed in your editor.
* The [Continue ↗](https://www.continue.dev/) extension installed in your editor.

## Build your agent

Continue can help with any agent-building task. For example, prompt Continue to update your agent's behavior:

```text
Update the system prompt so the agent summarizes results in two sentences.
```

For more information on the tools available through Palantir MCP, review the [Palantir MCP documentation](/docs/foundry/palantir-mcp/overview/).

## Manage the SDK and OMCP scope

Prompt Continue to add the Ontology resources your agent needs to the SDK. For example:

```text
Add MyObjectTypeApiName to the SDK and install it here.
```

In response, Continue creates an [Ontology SDK](/docs/foundry/ontology-sdk/overview/) if one does not exist. It then looks up the object type or action type, adds it to the SDK, generates a new SDK version, and installs it in your repository. Because the [Ontology MCP](/docs/foundry/ontology-mcp/overview/) is created from the same SDK resources, the resources you add also become available as OMCP tools.

## Publish your agent

When your agent is ready, prompt Continue to publish it:

```text
Publish this agent.
```

For more detail on the publishing flow, review [Publish and call a pro-code agent](/docs/foundry/agents/publish-and-call/).

## Next steps

* [Build your first pro-code agent in Foundry.](/docs/foundry/agents/create-agent/)
* [Understand how the agent authenticates without client credentials.](/docs/foundry/agents/scoped-permissions/)
* [Learn more about the tools available through Palantir MCP.](/docs/foundry/palantir-mcp/getting-started/)
