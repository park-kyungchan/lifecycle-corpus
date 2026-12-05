---
title: "Get Jobs Batch"
source_url: "https://www.palantir.com/docs/foundry/api/v2/orchestration-v2-resources/jobs/get-jobs-batch/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Jobs Batch

`POST /api/v2/orchestration/jobs/getBatch`

Operation: `v2.getJobsBatch`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Execute multiple get requests on Job.

Users are allowed to make a maximum of **4 requests per second** and **25 concurrent requests**.


The maximum batch size for this endpoint is 500.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:orchestration-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/orchestration-v2-resources/jobs/get-jobs-batch.json
