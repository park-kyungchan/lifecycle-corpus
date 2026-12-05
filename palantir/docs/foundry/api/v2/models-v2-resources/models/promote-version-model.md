---
title: "Promote Version Model"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/models/promote-version-model/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Promote Version Model

`POST /api/v2/models/{modelRid}/promoteVersion`

Operation: `v2.promoteVersionModel`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Promotes an existing Model Version to the target Model. The promoted Model Version will be copied to the target Model as the latest version on the specified branch, but will have a new Model Version RID.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/models-v2-resources/models/promote-version-model.json
