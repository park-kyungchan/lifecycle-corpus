---
title: "Streaming Execute Query"
source_url: "https://www.palantir.com/docs/foundry/api/v2/functions-v2-resources/queries/streaming-execute-query/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Streaming Execute Query

`POST /api/v2/functions/queries/{queryApiName}/streamingExecute`

Operation: `v2.streamingExecuteQuery`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Executes a Query and returns results as a Server-Sent Events (`text/event-stream`) stream.
By default, this executes the highest semantic version of the query, excluding pre-release
versions. To resolve the most recently published version instead, including pre-release
versions, set `latestVersionResolution` to `PUBLISH_TIME`.

This endpoint supports all Query functions. Each SSE event's `data` field is a JSON-encoded
`StreamingExecuteQueryResponse` – either a data batch (`type: data`) carrying one or more
result values, or an error (`type: error`) emitted before stream termination if execution
fails. Non-streaming functions emit a single data event containing the entire result;
streaming functions emit a data event per batch as results become available.

Per the Server-Sent Events specification, each event is terminated by a blank line:

```
data: {"type":"data","value":[{"productId":"SKU-001","price":29.99}]}

data: {"type":"error","errorCode":"INVALID_ARGUMENT","errorName":"QueryRuntimeError","errorInstanceId":"3f8a9c7b-2e4d-4a1f-9b8c-7d6e5f4a3b2c","errorDescription":"Division by zero","parameters":{}}

```


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:functions-execute`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/functions-v2-resources/queries/streaming-execute-query.json
