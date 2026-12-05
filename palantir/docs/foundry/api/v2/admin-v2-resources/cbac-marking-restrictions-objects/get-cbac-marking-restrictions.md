---
title: "Get Cbac Marking Restrictions"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/cbac-marking-restrictions-objects/get-cbac-marking-restrictions/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Cbac Marking Restrictions

`GET /api/v2/admin/cbacMarkingRestrictions`

Operation: `v2.getCbacMarkingRestrictions`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Returns disallowed, implied, and required markings for the given set of marking IDs.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/admin-v2-resources/cbac-marking-restrictions-objects/get-cbac-marking-restrictions.json
