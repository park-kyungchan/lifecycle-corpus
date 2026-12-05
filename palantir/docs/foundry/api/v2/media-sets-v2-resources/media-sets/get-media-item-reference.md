---
title: "Get Media Item Reference"
source_url: "https://www.palantir.com/docs/foundry/api/v2/media-sets-v2-resources/media-sets/get-media-item-reference/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Media Item Reference

`GET /api/v2/mediasets/{mediaSetRid}/items/{mediaItemRid}/reference`

Operation: `v2.getMediaItemReference`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Gets the [media reference](/docs/foundry/data-integration/media-sets/#media-references) for this media item.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/media-sets-v2-resources/media-sets/get-media-item-reference.json
