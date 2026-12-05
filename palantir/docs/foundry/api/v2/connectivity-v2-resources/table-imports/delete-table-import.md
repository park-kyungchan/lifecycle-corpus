---
title: "Delete Table Import"
source_url: "https://www.palantir.com/docs/foundry/api/v2/connectivity-v2-resources/table-imports/delete-table-import/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Delete Table Import

`DELETE /api/v2/connectivity/connections/{connectionRid}/tableImports/{tableImportRid}`

Operation: `v2.deleteTableImport`

Delete the TableImport with the specified RID.
Deleting the table import does not delete the destination dataset but the dataset will no longer
be updated by this import.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-table-import-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/connectivity-v2-resources/table-imports/delete-table-import.json
