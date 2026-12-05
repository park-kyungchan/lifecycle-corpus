---
title: "Transform Media Item"
source_url: "https://www.palantir.com/docs/foundry/api/v2/media-sets-v2-resources/media-sets/transform-media-item/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Transform Media Item

`POST /api/v2/mediasets/{mediaSetRid}/items/{mediaItemRid}/transform`

Operation: `v2.transformMediaItem`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Initiates a transformation on a media item. Returns a job ID that can be used to check the status and retrieve 
the result of the transformation.

Transforming a media item requires that you are able to read the media item, either via `api:mediasets-read` or
via a `MediaItemReadToken`


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-transform`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/media-sets-v2-resources/media-sets/transform-media-item.json
