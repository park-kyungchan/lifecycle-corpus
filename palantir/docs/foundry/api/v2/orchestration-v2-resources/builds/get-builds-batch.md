---
title: "Get Builds Batch"
source_url: "https://www.palantir.com/docs/foundry/api/v2/orchestration-v2-resources/builds/get-builds-batch/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Builds Batch

`POST /api/v2/orchestration/builds/getBatch`

Operation: `v2.getBuildsBatch`

Execute multiple get requests on Build.

Users are allowed to make a maximum of **4 requests per second** and **25 concurrent requests**.


The maximum batch size for this endpoint is 100.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:orchestration-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/orchestration-v2-resources/builds/get-builds-batch.json
