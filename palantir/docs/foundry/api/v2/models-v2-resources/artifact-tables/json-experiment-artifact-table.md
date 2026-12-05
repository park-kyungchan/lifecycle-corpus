---
title: "Json Experiment Artifact Table"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/artifact-tables/json-experiment-artifact-table/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Json Experiment Artifact Table

`GET /api/v2/models/{modelRid}/experiments/{experimentRid}/artifactTables/{experimentArtifactTableName}/json`

Operation: `v2.jsonExperimentArtifactTable`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Read table data from an experiment artifact as a streamed binary response containing JSON.
The response body is a JSON array of row objects, where each object maps column names to values.
Results are paginated by row count with a default page size of 10 and a maximum of 100.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/models-v2-resources/artifact-tables/json-experiment-artifact-table.json
