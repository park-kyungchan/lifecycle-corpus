---
title: "Get Media Item Metadata"
source_url: "https://www.palantir.com/docs/foundry/api/v2/media-sets-v2-resources/media-sets/get-media-item-metadata/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Media Item Metadata

`GET /api/v2/mediasets/{mediaSetRid}/items/{mediaItemRid}/metadata`

Operation: `v2.getMediaItemMetadata`

Gets detailed metadata about the media item, including type-specific information
such as dimensions for images, duration for audio/video, page count for documents, etc.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/media-sets-v2-resources/media-sets/get-media-item-metadata.json
