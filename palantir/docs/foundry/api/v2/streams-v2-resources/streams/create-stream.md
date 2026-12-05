---
title: "Create Stream"
source_url: "https://www.palantir.com/docs/foundry/api/v2/streams-v2-resources/streams/create-stream/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Stream

`POST /api/v2/streams/datasets/{datasetRid}/streams`

Operation: `v2.createStream`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Creates a new branch on the backing streaming dataset, and creates a new stream on that branch.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:streams-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/streams-v2-resources/streams/create-stream.json
