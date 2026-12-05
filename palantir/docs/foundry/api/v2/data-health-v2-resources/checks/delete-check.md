---
title: "Delete Check"
source_url: "https://www.palantir.com/docs/foundry/api/v2/data-health-v2-resources/checks/delete-check/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Delete Check

`DELETE /api/v2/dataHealth/checks/{checkRid}`

Operation: `v2.deleteCheck`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Delete the Check with the specified rid.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:data-health-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/data-health-v2-resources/checks/delete-check.json
