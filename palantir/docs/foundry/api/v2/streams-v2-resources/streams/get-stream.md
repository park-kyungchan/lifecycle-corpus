---
title: "Get Stream"
source_url: "https://www.palantir.com/docs/foundry/api/v2/streams-v2-resources/streams/get-stream/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Stream

`GET /api/v2/streams/datasets/{datasetRid}/streams/{streamBranchName}`

Operation: `v2.getStream`

Get a stream by its branch name. If the branch does not exist, there is no stream on that branch, or the
user does not have permission to access the stream, a 404 error will be returned.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:streams-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/streams-v2-resources/streams/get-stream.json
