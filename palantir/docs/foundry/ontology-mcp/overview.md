---
title: "Documentation | Ontology MCP > Overview"
source_url: "https://www.palantir.com/docs/foundry/ontology-mcp/overview/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Ontology MCP (OMCP)

Ontology MCP (OMCP) is a Model Context Protocol (MCP) server that lets external agents read and write data in your ontology.

## What is Ontology MCP?

External AI agents can discover and use Ontology MCP tools to read objects, execute actions, and query ontology data. Access depends on the authenticated user's permissions and any [application restrictions](/docs/foundry/ontology-mcp/authentication-and-authorization/#scopes-and-restrictions).

The [Model Context Protocol ↗](https://modelcontextprotocol.io/docs/getting-started/intro) is an open standard that enables AI systems to securely connect to external data sources and tools. By enabling Ontology MCP, your application becomes an MCP server that AI agents can connect to as MCP clients.

## Ontology MCP vs. Palantir MCP

Ontology MCP and [Palantir MCP](/docs/foundry/palantir-mcp/overview/) serve different purposes:

* **Ontology MCP** is designed for ontology *consumers*, such as external AI agents that read production ontology data or execute predefined actions to write to the ontology.

* **Palantir MCP** is designed for ontology *builders*, such as developers working with OSDK applications, datasets, transforms, and ontology development. Palantir MCP provides 70+ tools for building and modifying ontology *types* (object types, link types, action types), but cannot write actual ontology data. Palantir MCP focuses on development workflows, not production data interaction.

In summary: Ontology MCP enables controlled writes to ontology data, while Palantir MCP enables modifications to ontology structure.

## LLM disclaimer

:::callout{theme="warning"}
By enabling Ontology MCP on your local device with LLMs hosted outside of Palantir AIP, you are making data in your Palantir environment available to an external MCP client. Ensure that this action is compliant with your organization's policies.
:::

When using Ontology MCP with external AI systems, consider the following:

* Review your organization's data governance and compliance policies before enabling Ontology MCP.
* Ensure that the ontology resources exposed through MCP comply with your data security requirements.
* Use [application restrictions](/docs/foundry/developer-console/application-restrictions/) and [permissions](/docs/foundry/developer-console/permissions/) to restrict access to sensitive resources.
