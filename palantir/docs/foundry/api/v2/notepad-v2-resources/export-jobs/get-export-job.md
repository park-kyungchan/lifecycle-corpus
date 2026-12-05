---
title: "Get Export Job"
source_url: "https://www.palantir.com/docs/foundry/api/v2/notepad-v2-resources/export-jobs/get-export-job/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Export Job

`GET /api/v2/notepad/exportJobs/{exportJobRid}`

Operation: `v2.getExportJob`

Loads an ExportJob. This endpoint is used to monitor job progress.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:notepad-export`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/notepad-v2-resources/export-jobs/get-export-job.json
