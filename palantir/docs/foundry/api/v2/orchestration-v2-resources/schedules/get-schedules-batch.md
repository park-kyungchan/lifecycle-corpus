---
title: "Get Schedules Batch"
source_url: "https://www.palantir.com/docs/foundry/api/v2/orchestration-v2-resources/schedules/get-schedules-batch/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Schedules Batch

`POST /api/v2/orchestration/schedules/getBatch`

Operation: `v2.getSchedulesBatch`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Fetch multiple schedules in a single request. Schedules not found or inaccessible to the user will be 
omitted from the response.


The maximum batch size for this endpoint is 1000.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:orchestration-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/orchestration-v2-resources/schedules/get-schedules-batch.json
