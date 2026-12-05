---
title: "Get Build"
source_url: "https://www.palantir.com/docs/foundry/api/v2/orchestration-v2-resources/builds/get-build/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Build

`GET /api/v2/orchestration/builds/{buildRid}`

Operation: `v2.getBuild`

Get the Build with the specified rid.

Users are allowed to make a maximum of **4 requests per second** and **25 concurrent requests**.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:orchestration-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/orchestration-v2-resources/builds/get-build.json
