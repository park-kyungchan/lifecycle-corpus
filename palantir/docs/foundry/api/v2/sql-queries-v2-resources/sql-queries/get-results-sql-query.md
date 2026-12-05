---
title: "Get Results Sql Query"
source_url: "https://www.palantir.com/docs/foundry/api/v2/sql-queries-v2-resources/sql-queries/get-results-sql-query/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Results Sql Query

`GET /api/v2/sqlQueries/{sqlQueryId}/getResults`

Operation: `v2.getResultsSqlQuery`

Gets the results of a query. Results are returned in the `serializationFormat` specified at execute time
(defaulting to [Apache Arrow](https://arrow.apache.org/) if no format is provided).

This endpoint implements long polling and requests will time out after one minute. They can be safely
retried while the query is still running.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:sql-queries-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/sql-queries-v2-resources/sql-queries/get-results-sql-query.json
