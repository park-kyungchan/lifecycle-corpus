---
title: "Get Records From Stream"
source_url: "https://www.palantir.com/docs/foundry/api/v2/streams-v2-resources/streams/get-records-from-stream/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Records From Stream

`GET /api/v2/highScale/streams/datasets/{datasetRid}/streams/{streamBranchName}/getRecords`

Operation: `v2.getRecordsFromStream`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Get a batch of records from a stream for a given partition. Offsets are ordered from [0, inf) but may be sparse (e.g.: 0, 2, 3, 5).
Binary field values are returned as base64-encoded strings. Decode them to retrieve the original bytes.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:streams-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/streams-v2-resources/streams/get-records-from-stream.json
