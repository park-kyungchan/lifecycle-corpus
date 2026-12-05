---
title: "Create Virtual Table"
source_url: "https://www.palantir.com/docs/foundry/api/v2/connectivity-v2-resources/virtual-tables/create-virtual-table/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Virtual Table

`POST /api/v2/connectivity/connections/{connectionRid}/virtualTables`

Operation: `v2.createVirtualTable`

Creates a new [Virtual Table](/docs/foundry/data-integration/virtual-tables/) from an upstream table. The VirtualTable will be created
in the specified parent folder and can be queried through Foundry's data access APIs.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-virtual-table-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/connectivity-v2-resources/virtual-tables/create-virtual-table.json
