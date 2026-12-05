---
title: "Create View"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/views/create-view/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create View

`POST /api/v2/datasets/views`

Operation: `v2.createView`

Create a new View.

To read the View immediately, use
[Create Build](/docs/foundry/api/v2/orchestration-v2-resources/builds/create-build) with the returned
`datasetRid` as a manual target on the View's branch, then wait for `SUCCEEDED` using
[Get Build](/docs/foundry/api/v2/orchestration-v2-resources/builds/get-build).


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/datasets-v2-resources/views/create-view.json
