---
title: "Create Dataset"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/datasets/create-dataset/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Dataset

`POST /api/v2/datasets`

Operation: `v2.createDataset`

Creates a new Dataset. A default branch - `master` for most enrollments - will be created on the Dataset.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/datasets-v2-resources/datasets/create-dataset.json
