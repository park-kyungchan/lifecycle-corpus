---
title: "Get Experiment"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/experiments/get-experiment/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Experiment

`GET /api/v2/models/{modelRid}/experiments/{experimentRid}`

Operation: `v2.getExperiment`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Retrieve a single experiment with all metadata, parameters, series metadata, and summary metrics.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/models-v2-resources/experiments/get-experiment.json
