---
title: "List Model Studio Checkpoints"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/model-studio-checkpoints/list-model-studio-checkpoints/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Model Studio Checkpoints

`GET /api/v2/models/modelStudioCheckpoints`

Operation: `v2.listModelStudioCheckpoints`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Lists the checkpoints you can view for the specified run, ordered by descending training progress. Omit `pageSize` or set it to `0` to request up to 100 checkpoints. Values above 100 are capped at 100. Negative values return `InvalidPageSize`.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/models-v2-resources/model-studio-checkpoints/list-model-studio-checkpoints.json
