---
title: "Send Event"
source_url: "https://www.palantir.com/docs/foundry/api/v2/agents-v2-resources/agent-sessions/send-event/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Send Event

`POST /api/v2/agents/agentSessions/{agentSessionId}/sendEvent`

Operation: `v2.sendEvent`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Send an event to the specified Agent session. Handling an event runs Agent logic and may modify platform data. An
`accepted` result confirms that the event was accepted for handling. Retry a `sessionNotReady` result after a short delay.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:agents-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/agents-v2-resources/agent-sessions/send-event.json
