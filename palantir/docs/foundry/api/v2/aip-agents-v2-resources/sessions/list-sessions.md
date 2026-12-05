---
title: "List Sessions"
source_url: "https://www.palantir.com/docs/foundry/api/v2/aip-agents-v2-resources/sessions/list-sessions/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Sessions

`GET /api/v2/aipAgents/agents/{agentRid}/sessions`

Operation: `v2.listSessions`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

List all conversation sessions between the calling user and a Chatbot Studio Agent that was created by this client.
This does not list sessions for the user created by other clients.
For example, any sessions created by the user in AIP Chatbot Studio will not be listed here.
Sessions are returned in order of most recently updated first.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/aip-agents-v2-resources/sessions/list-sessions.json
