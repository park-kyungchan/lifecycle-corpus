---
title: "Blocking Continue Session"
source_url: "https://www.palantir.com/docs/foundry/api/v2/aip-agents-v2-resources/sessions/blocking-continue-session/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Blocking Continue Session

`POST /api/v2/aipAgents/agents/{agentRid}/sessions/{sessionRid}/blockingContinue`

Operation: `v2.blockingContinueSession`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Continue a conversation session with a Chatbot Studio Agent, or add the first exchange to a session after creation.
Adds a new exchange to the session with the provided inputs, and generates a response from the Chatbot Studio Agent.
Blocks on returning the result of the added exchange until the response is fully generated.
Streamed responses are also supported; see `streamingContinue` for details.
Concurrent requests to continue the same session are not supported.
Clients should wait to receive a response before sending the next message.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/aip-agents-v2-resources/sessions/blocking-continue-session.json
