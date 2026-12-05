---
title: "Replace Backing Datasets"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/views/replace-backing-datasets/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Replace Backing Datasets

`PUT /api/v2/datasets/views/{viewDatasetRid}/replaceBackingDatasets`

Operation: `v2.replaceBackingDatasets`

Replaces the backing datasets for a View. Removing any backing dataset triggers a
[SNAPSHOT](/docs/foundry/data-integration/datasets#snapshot) transaction the next time the View is updated.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/datasets-v2-resources/views/replace-backing-datasets.json
