---
title: "Get Session Trace"
source_url: "https://www.palantir.com/docs/foundry/api/v2/aip-agents-v2-resources/session-traces/get-session-trace/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Session Trace

`GET /api/v2/aipAgents/agents/{agentRid}/sessions/{sessionRid}/sessionTraces/{sessionTraceId}`

Operation: `v2.getSessionTrace`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Get the trace of a Chatbot Studio Agent response. The trace lists the sequence of steps that a Chatbot Studio Agent took to arrive at
an answer. For example, a trace may include steps such as context retrieval and tool calls. Clients should
poll this endpoint to check the realtime progress of a response until the trace is completed.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/aip-agents-v2-resources/session-traces/get-session-trace.json
