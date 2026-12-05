---
title: "Get Content"
source_url: "https://www.palantir.com/docs/foundry/api/v2/aip-agents-v2-resources/contents/get-content/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Content

`GET /api/v2/aipAgents/agents/{agentRid}/sessions/{sessionRid}/content`

Operation: `v2.getContent`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Get the conversation content for a session between the calling user and a Chatbot Studio Agent.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/aip-agents-v2-resources/contents/get-content.json
