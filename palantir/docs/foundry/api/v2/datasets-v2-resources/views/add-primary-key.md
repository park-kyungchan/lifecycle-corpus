---
title: "Add Primary Key"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/views/add-primary-key/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Add Primary Key

`POST /api/v2/datasets/views/{viewDatasetRid}/addPrimaryKey`

Operation: `v2.addPrimaryKey`

Adds a primary key to a View that does not already have one. Primary keys are treated as 
guarantees provided by the creator of the dataset.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/datasets-v2-resources/views/add-primary-key.json
