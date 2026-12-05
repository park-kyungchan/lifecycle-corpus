---
title: "Create Check"
source_url: "https://www.palantir.com/docs/foundry/api/v2/data-health-v2-resources/checks/create-check/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Check

`POST /api/v2/dataHealth/checks`

Operation: `v2.createCheck`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Creates a new Check.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:data-health-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/data-health-v2-resources/checks/create-check.json
