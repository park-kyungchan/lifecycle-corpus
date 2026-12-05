---
title: "List Table Imports"
source_url: "https://www.palantir.com/docs/foundry/api/v2/connectivity-v2-resources/table-imports/list-table-imports/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Table Imports

`GET /api/v2/connectivity/connections/{connectionRid}/tableImports`

Operation: `v2.listTableImports`

Lists all table imports defined for this connection.
Only table imports that the user has permissions to view will be returned.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-table-import-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/connectivity-v2-resources/table-imports/list-table-imports.json
