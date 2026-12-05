---
title: "Get Record"
source_url: "https://www.palantir.com/docs/foundry/api/v2/checkpoints-v2-resources/records/get-record/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Record

`GET /api/v2/checkpoints/records/{recordRid}`

Operation: `v2.getRecord`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Retrieve a single checkpoint record by id.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:checkpoints-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/checkpoints-v2-resources/records/get-record.json
