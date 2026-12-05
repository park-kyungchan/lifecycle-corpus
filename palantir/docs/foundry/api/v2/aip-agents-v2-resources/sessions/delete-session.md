---
title: "Delete Session"
source_url: "https://www.palantir.com/docs/foundry/api/v2/aip-agents-v2-resources/sessions/delete-session/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Delete Session

`DELETE /api/v2/aipAgents/agents/{agentRid}/sessions/{sessionRid}`

Operation: `v2.deleteSession`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Delete a conversation session between the calling user and a Chatbot Studio Agent.
Once deleted, the session can no longer be accessed and will not appear in session lists.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/aip-agents-v2-resources/sessions/delete-session.json
