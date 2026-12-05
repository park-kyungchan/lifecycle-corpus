---
title: "Cancel Sql Query"
source_url: "https://www.palantir.com/docs/foundry/api/v2/sql-queries-v2-resources/sql-queries/cancel-sql-query/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Cancel Sql Query

`POST /api/v2/sqlQueries/{sqlQueryId}/cancel`

Operation: `v2.cancelSqlQuery`

Cancels a query. If the query is no longer running this is effectively a no-op.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:sql-queries-execute`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/sql-queries-v2-resources/sql-queries/cancel-sql-query.json
