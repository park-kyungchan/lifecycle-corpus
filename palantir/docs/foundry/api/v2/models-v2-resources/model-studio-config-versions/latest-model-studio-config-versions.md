---
title: "Latest Model Studio Config Versions"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/model-studio-config-versions/latest-model-studio-config-versions/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Latest Model Studio Config Versions

`GET /api/v2/models/modelStudios/{modelStudioRid}/configVersions/latest`

Operation: `v2.latestModelStudioConfigVersions`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Gets the latest configuration version for a Model Studio.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/models-v2-resources/model-studio-config-versions/latest-model-studio-config-versions.json
