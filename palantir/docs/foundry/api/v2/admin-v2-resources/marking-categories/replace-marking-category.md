---
title: "Replace Marking Category"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/marking-categories/replace-marking-category/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Replace Marking Category

`PUT /api/v2/admin/markingCategories/{markingCategoryId}`

Operation: `v2.replaceMarkingCategory`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Replace the MarkingCategory with the specified id.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/admin-v2-resources/marking-categories/replace-marking-category.json
