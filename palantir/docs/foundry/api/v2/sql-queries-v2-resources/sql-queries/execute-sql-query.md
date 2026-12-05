---
title: "Execute Sql Query"
source_url: "https://www.palantir.com/docs/foundry/api/v2/sql-queries-v2-resources/sql-queries/execute-sql-query/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Execute Sql Query

`POST /api/v2/sqlQueries/execute`

Operation: `v2.executeSqlQuery`

Executes a new query. Only the user that invoked the query can operate on the query. The size of query
results are limited by default to 1 million rows. Contact your Palantir representative to discuss limit
increases.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:sql-queries-execute`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/sql-queries-v2-resources/sql-queries/execute-sql-query.json
