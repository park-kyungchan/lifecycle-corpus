---
title: "Create Model Function"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/model-functions/create-model-function/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Model Function

`POST /api/v2/models/{modelRid}/function`

Operation: `v2.createModelFunction`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Creates a function for the model. If a function already exists for the model, the existing function is updated.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/models-v2-resources/model-functions/create-model-function.json
