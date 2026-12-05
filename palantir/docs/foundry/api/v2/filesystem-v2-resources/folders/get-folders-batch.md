---
title: "Get Folders Batch"
source_url: "https://www.palantir.com/docs/foundry/api/v2/filesystem-v2-resources/folders/get-folders-batch/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Folders Batch

`POST /api/v2/filesystem/folders/getBatch`

Operation: `v2.getFoldersBatch`

Fetches multiple folders in a single request.


The maximum batch size for this endpoint is 1000.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/filesystem-v2-resources/folders/get-folders-batch.json
