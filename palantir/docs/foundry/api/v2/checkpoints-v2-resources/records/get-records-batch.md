---
title: "Get Records Batch"
source_url: "https://www.palantir.com/docs/foundry/api/v2/checkpoints-v2-resources/records/get-records-batch/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Records Batch

`POST /api/v2/checkpoints/records/getBatch`

Operation: `v2.getRecordsBatch`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Fetch multiple checkpoint records in a single request. Records not found
or inaccessible to the user will be omitted from the response.


The maximum batch size for this endpoint is 100.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:checkpoints-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/checkpoints-v2-resources/records/get-records-batch.json
