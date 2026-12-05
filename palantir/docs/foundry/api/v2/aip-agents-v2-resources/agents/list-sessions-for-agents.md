---
title: "List Sessions For Chatbot Studio Agents"
source_url: "https://www.palantir.com/docs/foundry/api/v2/aip-agents-v2-resources/agents/list-sessions-for-agents/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Sessions For Chatbot Studio Agents

`GET /api/v2/aipAgents/agents/allSessions`

Operation: `v2.listSessionsForAgents`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

List all conversation sessions between the calling user and all accessible Chatbot Studio Agents that were created by this client.
Sessions are returned in order of most recently updated first.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/aip-agents-v2-resources/agents/list-sessions-for-agents.json
