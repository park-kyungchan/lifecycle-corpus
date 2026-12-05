---
title: "Get Chatbot Studio Agent Version"
source_url: "https://www.palantir.com/docs/foundry/api/v2/aip-agents-v2-resources/agent-versions/get-agent-version/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Chatbot Studio Agent Version

`GET /api/v2/aipAgents/agents/{agentRid}/agentVersions/{agentVersionString}`

Operation: `v2.getAgentVersion`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Get version details for a Chatbot Studio Agent.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/aip-agents-v2-resources/agent-versions/get-agent-version.json
