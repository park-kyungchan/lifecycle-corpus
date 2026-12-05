---
title: "Get End Offsets For Stream"
source_url: "https://www.palantir.com/docs/foundry/api/v2/streams-v2-resources/streams/get-end-offsets-for-stream/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get End Offsets For Stream

`GET /api/v2/highScale/streams/datasets/{datasetRid}/streams/{streamBranchName}/getEndOffsets`

Operation: `v2.getEndOffsetsForStream`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Get the end offsets for all partitions of a stream. The end offset is the offset of the next record that will be written to the partition.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:streams-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/streams-v2-resources/streams/get-end-offsets-for-stream.json
