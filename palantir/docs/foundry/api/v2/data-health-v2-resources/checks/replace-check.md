---
title: "Replace Check"
source_url: "https://www.palantir.com/docs/foundry/api/v2/data-health-v2-resources/checks/replace-check/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Replace Check

`PUT /api/v2/dataHealth/checks/{checkRid}`

Operation: `v2.replaceCheck`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Replace the Check with the specified rid. Changing the type of a check after it has been created is not supported.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:data-health-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/data-health-v2-resources/checks/replace-check.json
