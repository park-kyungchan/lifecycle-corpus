---
title: "Parquet Experiment Series"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/experiment-series-list/parquet-experiment-series/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Parquet Experiment Series

`GET /api/v2/models/{modelRid}/experiments/{experimentRid}/series/{experimentSeriesName}/parquet`

Operation: `v2.parquetExperimentSeries`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Retrieve raw time-series data for a single series as a streamed binary response in Apache Parquet format.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/models-v2-resources/experiment-series-list/parquet-experiment-series.json
