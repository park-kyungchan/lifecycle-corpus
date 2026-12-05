---
title: "Create Agent Session"
source_url: "https://www.palantir.com/docs/foundry/api/v2/agents-v2-resources/agent-sessions/create-agent-session/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Agent Session

`POST /api/v2/agents/agentSessions`

Operation: `v2.createAgentSession`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Create a session for the specified Agent version. Creating a session runs Agent logic and may modify
platform data.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:agents-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/agents-v2-resources/agent-sessions/create-agent-session.json
