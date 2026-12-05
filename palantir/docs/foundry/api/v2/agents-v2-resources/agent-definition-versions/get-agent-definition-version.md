---
title: "Get Agent Definition Version"
source_url: "https://www.palantir.com/docs/foundry/api/v2/agents-v2-resources/agent-definition-versions/get-agent-definition-version/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Agent Definition Version

`GET /api/v2/agents/agentDefinitions/{agentDefinitionApiName}/versions/{agentDefinitionVersionVersion}`

Operation: `v2.getAgentDefinitionVersion`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Get the AgentDefinitionVersion with the specified version.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:agents-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/agents-v2-resources/agent-definition-versions/get-agent-definition-version.json
