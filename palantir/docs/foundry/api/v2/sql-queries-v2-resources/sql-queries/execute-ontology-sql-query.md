---
title: "Execute Ontology Sql Query"
source_url: "https://www.palantir.com/docs/foundry/api/v2/sql-queries-v2-resources/sql-queries/execute-ontology-sql-query/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Execute Ontology Sql Query

`POST /api/v2/sqlQueries/executeOntology`

Operation: `v2.executeOntologySqlQuery`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Executes a SQL query against the Ontology. Results are returned synchronously in
[Apache Arrow](https://arrow.apache.org/) format.


Third-party applications using this endpoint via OAuth2 must request the following operation scopes: `api:sql-queries-execute api:ontologies-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/sql-queries-v2-resources/sql-queries/execute-ontology-sql-query.json
