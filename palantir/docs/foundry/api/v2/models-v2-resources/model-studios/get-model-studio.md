---
title: "Get Model Studio"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/model-studios/get-model-studio/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Model Studio

`GET /api/v2/models/modelStudios/{modelStudioRid}`

Operation: `v2.getModelStudio`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Gets details about a Model Studio by its RID.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/models-v2-resources/model-studios/get-model-studio.json
