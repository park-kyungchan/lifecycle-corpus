---
title: "Remove Resource Tags"
source_url: "https://www.palantir.com/docs/foundry/api/v2/filesystem-v2-resources/resource-tags/remove-resource-tags/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Remove Resource Tags

`POST /api/v2/filesystem/resources/{resourceRid}/tags/remove`

Operation: `v2.removeResourceTags`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Remove tags from a resource.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/filesystem-v2-resources/resource-tags/remove-resource-tags.json
