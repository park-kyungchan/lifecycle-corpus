---
title: "Replace Table Import"
source_url: "https://www.palantir.com/docs/foundry/api/v2/connectivity-v2-resources/table-imports/replace-table-import/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Replace Table Import

`PUT /api/v2/connectivity/connections/{connectionRid}/tableImports/{tableImportRid}`

Operation: `v2.replaceTableImport`

Replace the TableImport with the specified rid.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-table-import-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/connectivity-v2-resources/table-imports/replace-table-import.json
