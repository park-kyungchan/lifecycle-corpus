---
title: "Get Rag Context For Session"
source_url: "https://www.palantir.com/docs/foundry/api/v2/aip-agents-v2-resources/sessions/get-rag-context-for-session/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Rag Context For Session

`PUT /api/v2/aipAgents/agents/{agentRid}/sessions/{sessionRid}/ragContext`

Operation: `v2.getRagContextForSession`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Retrieve relevant [context](/docs/foundry/chatbot-studio/core-concepts/#retrieval-context) for a user message from the data sources configured for the session.
This allows clients to pre-retrieve context for a user message before sending it to the Chatbot Studio Agent with the `contextsOverride` option when continuing a session, to allow any pre-processing of the context before sending it to the Chatbot Studio Agent.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/aip-agents-v2-resources/sessions/get-rag-context-for-session.json
