---
title: "List Executions Resource"
source_url: "https://www.palantir.com/docs/foundry/api/v2/observability-v2-resources/resources/list-executions-resource/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Executions Resource

`POST /api/v2/observability/resources/{resourceRid}/listExecutions`

Operation: `v2.listExecutionsResource`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

List recent executions (function runs, automation runs, etc.) for a given resource.
Returns execution summaries ordered by most recent first.
Only completed executions are included in the results.

If neither `startTime` nor `endTime` is specified, executions from the last 24 hours
are returned.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:observability-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/observability-v2-resources/resources/list-executions-resource.json
