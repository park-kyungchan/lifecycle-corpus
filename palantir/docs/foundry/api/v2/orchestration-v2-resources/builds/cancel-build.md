---
title: "Cancel Build"
source_url: "https://www.palantir.com/docs/foundry/api/v2/orchestration-v2-resources/builds/cancel-build/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Cancel Build

`POST /api/v2/orchestration/builds/{buildRid}/cancel`

Operation: `v2.cancelBuild`

Request a cancellation for all unfinished jobs in a build. The build's status will not update immediately. This endpoint is asynchronous and a success response indicates that the cancellation request has been acknowledged and the build is expected to be canceled soon. If the build has already finished or finishes shortly after the request and before the cancellation, the build will not change.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:orchestration-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/orchestration-v2-resources/builds/cancel-build.json
