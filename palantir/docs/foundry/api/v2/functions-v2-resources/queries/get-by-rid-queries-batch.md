---
title: "Get By Rid Queries Batch"
source_url: "https://www.palantir.com/docs/foundry/api/v2/functions-v2-resources/queries/get-by-rid-queries-batch/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get By Rid Queries Batch

`POST /api/v2/functions/queries/getByRidBatch`

Operation: `v2.getByRidQueriesBatch`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Gets a list of query types by RID in bulk. By default, this gets the latest version of each query.

Queries are filtered from the response if they don't exist or the requesting token lacks the required 
permissions.

The maximum batch size for this endpoint is 100.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:functions-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/functions-v2-resources/queries/get-by-rid-queries-batch.json
