---
title: "Abort Media Transaction"
source_url: "https://www.palantir.com/docs/foundry/api/v2/media-sets-v2-resources/media-sets/abort-media-transaction/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Abort Media Transaction

`POST /api/v2/mediasets/{mediaSetRid}/transactions/{transactionId}/abort`

Operation: `v2.abortMediaTransaction`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Aborts an open transaction. Items uploaded to the media set during this transaction will be deleted.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/media-sets-v2-resources/media-sets/abort-media-transaction.json
