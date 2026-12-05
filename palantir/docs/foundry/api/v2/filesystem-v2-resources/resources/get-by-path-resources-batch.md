---
title: "Get By Path Resources Batch"
source_url: "https://www.palantir.com/docs/foundry/api/v2/filesystem-v2-resources/resources/get-by-path-resources-batch/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get By Path Resources Batch

`POST /api/v2/filesystem/resources/getByPathBatch`

Operation: `v2.getByPathResourcesBatch`

Gets multiple resources by their absolute paths.
Returns a list of resources. If a path does not exist, is inaccessible, or refers to 
a root folder or space, it will not be included in the response.
At most 1,000 paths should be requested at once.


The maximum batch size for this endpoint is 1000.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/filesystem-v2-resources/resources/get-by-path-resources-batch.json
