---
title: "Get Dataset Schema"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/datasets/get-dataset-schema/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Dataset Schema

`GET /api/v2/datasets/{datasetRid}/getSchema`

Operation: `v2.getDatasetSchema`

Gets a dataset's schema. If no `endTransactionRid` is provided, the latest committed version will be used.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/datasets-v2-resources/datasets/get-dataset-schema.json
