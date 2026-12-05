---
title: "Get Model Version"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/model-versions/get-model-version/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Model Version

`GET /api/v2/models/{modelRid}/versions/{modelVersionRid}`

Operation: `v2.getModelVersion`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Retrieves a Model Version by its Resource Identifier (RID).

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/models-v2-resources/model-versions/get-model-version.json
