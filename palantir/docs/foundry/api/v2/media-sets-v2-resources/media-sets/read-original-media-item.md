---
title: "Read Original Media Item"
source_url: "https://www.palantir.com/docs/foundry/api/v2/media-sets-v2-resources/media-sets/read-original-media-item/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Read Original Media Item

`GET /api/v2/mediasets/{mediaSetRid}/items/{mediaItemRid}/original`

Operation: `v2.readOriginalMediaItem`

Gets the content of an original file uploaded to the media item, even if it was transformed on upload due to being an additional input format.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/media-sets-v2-resources/media-sets/read-original-media-item.json
