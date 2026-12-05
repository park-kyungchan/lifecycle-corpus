---
title: "Read Table Dataset"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/datasets/read-table-dataset/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Read Table Dataset

`GET /api/v2/datasets/{datasetRid}/readTable`

Operation: `v2.readTableDataset`

Gets the content of a dataset as a table in the specified format.

This endpoint currently does not support views (virtual datasets composed of other datasets).


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/datasets-v2-resources/datasets/read-table-dataset.json
