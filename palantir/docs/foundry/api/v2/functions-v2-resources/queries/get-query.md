---
title: "Get Query"
source_url: "https://www.palantir.com/docs/foundry/api/v2/functions-v2-resources/queries/get-query/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Query

`GET /api/v2/functions/queries/{queryApiName}`

Operation: `v2.getQuery`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Gets a specific query type with the given API name. By default, this returns the highest semantic
version of the query, excluding pre-release versions. To resolve the most recently published version
instead, including pre-release versions, set `latestVersionResolution` to `PUBLISH_TIME`.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:functions-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/functions-v2-resources/queries/get-query.json
