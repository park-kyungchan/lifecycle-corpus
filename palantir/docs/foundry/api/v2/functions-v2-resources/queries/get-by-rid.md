---
title: "Get By Rid"
source_url: "https://www.palantir.com/docs/foundry/api/v2/functions-v2-resources/queries/get-by-rid/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get By Rid

`GET /api/v2/functions/queries/getByRid`

Operation: `v2.getByRid`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Gets a specific query type with the given RID. By default, this gets the latest version of the query.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:functions-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/functions-v2-resources/queries/get-by-rid.json
