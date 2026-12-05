---
title: "Search Experiments"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/experiments/search-experiments/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Search Experiments

`POST /api/v2/models/{modelRid}/experiments/search`

Operation: `v2.searchExperiments`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Search experiments using complex nested queries on experiment metadata, parameters, series,
and summary metrics. Supports AND/OR/NOT combinations and various predicates.
Returns a maximum of 100 results per page.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/models-v2-resources/experiments/search-experiments.json
