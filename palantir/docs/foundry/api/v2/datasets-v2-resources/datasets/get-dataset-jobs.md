---
title: "Get Dataset Jobs"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/datasets/get-dataset-jobs/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Dataset Jobs

`POST /api/v2/datasets/{datasetRid}/jobs`

Operation: `v2.getDatasetJobs`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Get the RIDs of the Jobs for the given dataset. By default, returned Jobs are sorted in descending order by the Job start time.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/datasets-v2-resources/datasets/get-dataset-jobs.json
