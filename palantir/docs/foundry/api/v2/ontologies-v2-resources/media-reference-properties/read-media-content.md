---
title: "Read Media Content"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/media-reference-properties/read-media-content/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Read Media Content

`GET /api/v2/ontologies/{ontology}/objects/{objectType}/{primaryKey}/media/{property}/content`

Operation: `v2.readMediaContent`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Gets the content of a media item referenced by this property.

Supports a single byte range specified by the `Range` header as `bytes=start-end` or `bytes=start-`.
A satisfiable range returns `206 Partial Content` with `Content-Range`, `Accept-Ranges`, and the
content length of the returned range. An unsatisfiable range returns `416 Range Not Satisfiable`
with `Content-Range: bytes */<total length>` and an empty body. Unsupported or malformed ranges
are ignored, returning the full content with `200 OK`.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/ontologies-v2-resources/media-reference-properties/read-media-content.json
