---
title: "List Scan Records"
source_url: "https://www.palantir.com/docs/foundry/api/v2/sds-v2-resources/scan-records/list-scan-records/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Scan Records

`GET /api/v2/sds/scanConfigurations/{scanConfigurationId}/records`

Operation: `v2.listScanRecords`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Retrieve a page of scan records for a specific ScanConfigurationId.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:sds-records-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/sds-v2-resources/scan-records/list-scan-records.json
