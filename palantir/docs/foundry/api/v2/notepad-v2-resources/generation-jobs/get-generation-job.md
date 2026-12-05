---
title: "Get Generation Job"
source_url: "https://www.palantir.com/docs/foundry/api/v2/notepad-v2-resources/generation-jobs/get-generation-job/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Generation Job

`GET /api/v2/notepad/templates/{templateRid}/generationJobs/{generationJobRid}`

Operation: `v2.getGenerationJob`

Load an existing GenerationJob. This is used to monitor job progress.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:notepad-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/notepad-v2-resources/generation-jobs/get-generation-job.json
