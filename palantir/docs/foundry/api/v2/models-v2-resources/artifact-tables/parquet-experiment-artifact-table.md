---
title: "Parquet Experiment Artifact Table"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/artifact-tables/parquet-experiment-artifact-table/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Parquet Experiment Artifact Table

`GET /api/v2/models/{modelRid}/experiments/{experimentRid}/artifactTables/{experimentArtifactTableName}/parquet`

Operation: `v2.parquetExperimentArtifactTable`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Read raw table data from experiment artifacts in Parquet format.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/models-v2-resources/artifact-tables/parquet-experiment-artifact-table.json
