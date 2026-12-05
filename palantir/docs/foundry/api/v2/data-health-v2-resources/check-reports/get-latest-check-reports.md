---
title: "Get Latest Check Reports"
source_url: "https://www.palantir.com/docs/foundry/api/v2/data-health-v2-resources/check-reports/get-latest-check-reports/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Latest Check Reports

`GET /api/v2/dataHealth/checks/{checkRid}/checkReports/getLatest`

Operation: `v2.getLatestCheckReports`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Get the most recent check reports for this Check. Reports are returned
in reverse chronological order (most recent first).


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:data-health-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/data-health-v2-resources/check-reports/get-latest-check-reports.json
