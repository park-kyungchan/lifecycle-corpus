---
title: "Remove Backing Datasets"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/views/remove-backing-datasets/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Remove Backing Datasets

`POST /api/v2/datasets/views/{viewDatasetRid}/removeBackingDatasets`

Operation: `v2.removeBackingDatasets`

Removes specified backing datasets from a View. Removing a dataset triggers a 
[SNAPSHOT](/docs/foundry/data-integration/datasets#snapshot) transaction on the next update. If a 
specified dataset does not exist, no error is thrown.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/datasets-v2-resources/views/remove-backing-datasets.json
