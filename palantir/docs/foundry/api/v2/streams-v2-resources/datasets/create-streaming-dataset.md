---
title: "Create Streaming Dataset"
source_url: "https://www.palantir.com/docs/foundry/api/v2/streams-v2-resources/datasets/create-streaming-dataset/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Streaming Dataset

`POST /api/v2/streams/datasets/create`

Operation: `v2.createStreamingDataset`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Creates a streaming dataset with a stream on the specified branch, or if no branch is specified, on the
default branch ('master' for most enrollments). For more information on streaming datasets, refer to the
[streams](/docs/foundry/data-integration/streams/) user documentation.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:streams-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/streams-v2-resources/datasets/create-streaming-dataset.json
