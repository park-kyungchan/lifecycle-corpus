---
title: "Create Model Studio Config Version"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/model-studio-config-versions/create-model-studio-config-version/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Model Studio Config Version

`POST /api/v2/models/modelStudios/{modelStudioRid}/configVersions`

Operation: `v2.createModelStudioConfigVersion`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Creates a new Model Studio configuration version.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/models-v2-resources/model-studio-config-versions/create-model-studio-config-version.json
