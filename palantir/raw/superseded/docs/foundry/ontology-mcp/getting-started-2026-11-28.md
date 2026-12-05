---
title: "Documentation | Ontology MCP > Getting started"
source_url: "https://www.palantir.com/docs/foundry/ontology-mcp/getting-started/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-11-28"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Getting started

Ensure your application has the appropriate [application restrictions](/docs/foundry/developer-console/application-restrictions/) configured to control which ontology resources are accessible through MCP.

To enable Ontology MCP (OMCP) for your application:

1. Navigate to your application in Developer Console.
2. Select the **MCP** page on the left side menu.
3. Toggle the button on the top right to enable MCP server for your application.
4. Use the configuration details listed on the page based on your selected agent framework. Even if your framework of choice is not listed, the configuration is likely similar assuming your framework can act as an MCP client.

![The Ontology MCP toggle in Developer Console application settings.](/docs/resources/foundry/ontology-mcp/mcp-enabled.png)

Once enabled, your application will expose its ontology resources as MCP tools. External MCP clients can connect to your application using the connection details shown in the settings panel.

## Discover Ontology MCP servers in MCP Hub

Ontology MCP servers are discoverable through the MCP Hub application. Open **MCP Hub** and navigate to the **Ontology MCP** tab to see a list of all MCP servers configured on your enrollment. Select any row to view the full configuration details for that server. From there, you can also jump directly into the corresponding Developer Console application to add or modify resources without leaving your workflow.

![The Ontology MCP tab in MCP Hub, showing a list of MCP servers configured on the enrollment.](/docs/resources/foundry/ontology-mcp/mcp-in-mcp-hub.png)
