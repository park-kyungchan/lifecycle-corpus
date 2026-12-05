---
title: "Update Session Title"
source_url: "https://www.palantir.com/docs/foundry/api/v2/aip-agents-v2-resources/sessions/update-session-title/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Update Session Title

`PUT /api/v2/aipAgents/agents/{agentRid}/sessions/{sessionRid}/updateTitle`

Operation: `v2.updateSessionTitle`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Update the title for a session.
Use this to set a custom title for a session to help identify it in the list of sessions with a Chatbot Studio Agent.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/aip-agents-v2-resources/sessions/update-session-title.json
