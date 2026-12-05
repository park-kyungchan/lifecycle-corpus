---
title: "Execute Table Import"
source_url: "https://www.palantir.com/docs/foundry/api/v2/connectivity-v2-resources/table-imports/execute-table-import/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Execute Table Import

`POST /api/v2/connectivity/connections/{connectionRid}/tableImports/{tableImportRid}/execute`

Operation: `v2.executeTableImport`

Executes the TableImport, which runs asynchronously as a [Foundry Build](/docs/foundry/data-integration/builds/).
The returned BuildRid can be used to check the status via the Orchestration API.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-table-import-execute`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/connectivity-v2-resources/table-imports/execute-table-import.json
