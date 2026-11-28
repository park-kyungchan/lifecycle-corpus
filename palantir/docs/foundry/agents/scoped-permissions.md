---
title: "Scoped permissions for pro-code agents"
source_url: "https://www.palantir.com/docs/foundry/agents/scoped-permissions/"
category: "AIP agents"
date_copied: "2026-11-19"
notes: "Copied by the ws-lifecycle Opus Lead at the user's order of 2026-11-19 (the Ontology as the base of the life cycle), from the Markdown the page embeds in its page data."
---

# Scoped permissions for pro-code agents

Pro-code agents authenticate against the [Ontology SDK (OSDK)](/docs/foundry/ontology-sdk/overview/), [Ontology MCP (OMCP)](/docs/foundry/ontology-mcp/overview/), and [Palantir MCP](/docs/foundry/palantir-mcp/overview/) with scoped permissions out of the box. You do not need to provision a client ID and secret or pass a Foundry token to call tools.

## How scoped permissions work

When you create a pro-code agent from the [agent template](/docs/foundry/agents/agent-templates/), Foundry provisions the credentials the agent needs to call OSDK, OMCP, and Palantir MCP on your behalf. The template resolves connection details at runtime, including the service URL and authorization headers, through helper functions provided by the agent library. Your agent code requests a configured client or MCP connection and uses it directly.

Because credentials are scoped and managed by the platform, the following are not required in agent code:

* A client ID and secret
* A Foundry token
* Manual OAuth client setup

The pro-code agent only has access to the resources permitted by its scope. Access is governed by the [Ontology binding](/docs/foundry/agents/publish-and-call/#ontology-binding) selected when the agent is published and the [application restrictions](/docs/foundry/developer-console/application-restrictions/) that apply to the underlying client.

## Retrieve an Ontology MCP connection

The agent library (`@palantir/agent-templates-bundle`) exposes a helper that returns a ready-to-use Ontology MCP connection. The connection includes the resolved URL and authorization headers, so no client ID, secret, or Foundry token is required. For implementation details, see [Pro-code agent templates](/docs/foundry/agents/agent-templates/#ontology-mcp).

## Retrieve an OSDK client

The agent library also provides a helper to construct an OSDK client bound to your selected Ontology. For implementation details, see [Pro-code agent templates](/docs/foundry/agents/agent-templates/#ontology-sdk).

## Next steps

* [Configure OSDK and Ontology MCP connections in your agent code.](/docs/foundry/agents/agent-templates/)
* [Build and publish your first pro-code agent.](/docs/foundry/agents/create-agent/)

