---
title: "Add Backing Datasets"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/views/add-backing-datasets/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Add Backing Datasets

`POST /api/v2/datasets/views/{viewDatasetRid}/addBackingDatasets`

Operation: `v2.addBackingDatasets`

Adds one or more backing datasets to a View. Any duplicates with the same dataset RID and branch name are 
ignored.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/datasets-v2-resources/views/add-backing-datasets.json
