---
title: "Execute File Import"
source_url: "https://www.palantir.com/docs/foundry/api/v2/connectivity-v2-resources/file-imports/execute-file-import/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Execute File Import

`POST /api/v2/connectivity/connections/{connectionRid}/fileImports/{fileImportRid}/execute`

Operation: `v2.executeFileImport`

Executes the FileImport, which runs asynchronously as a [Foundry Build](/docs/foundry/data-integration/builds/).
The returned BuildRid can be used to check the status via the Orchestration API.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-file-import-execute`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/connectivity-v2-resources/file-imports/execute-file-import.json
