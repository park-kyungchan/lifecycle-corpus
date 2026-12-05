---
title: "Clear Media Item At Path"
source_url: "https://www.palantir.com/docs/foundry/api/v2/media-sets-v2-resources/media-sets/clear-media-item-at-path/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Clear Media Item At Path

`DELETE /api/v2/mediasets/{mediaSetRid}/items/clearAtPath`

Operation: `v2.clearMediaItemAtPath`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Clears (soft-deletes) the media item at the specified path within a media set, making it and all older
media items at that path un-retrievable.

A branch name, branch RID, or view RID may optionally be specified. If none is specified,
the item will be cleared from the default branch. If more than one is specified, an error is thrown.

For transactional media sets, a transaction ID must be provided. The deletion will not be
visible until the transaction is committed.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/media-sets-v2-resources/media-sets/clear-media-item-at-path.json
