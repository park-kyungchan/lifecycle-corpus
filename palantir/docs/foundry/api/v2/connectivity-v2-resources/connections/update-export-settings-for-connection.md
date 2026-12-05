---
title: "Update Export Settings For Connection"
source_url: "https://www.palantir.com/docs/foundry/api/v2/connectivity-v2-resources/connections/update-export-settings-for-connection/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Update Export Settings For Connection

`POST /api/v2/connectivity/connections/{connectionRid}/updateExportSettings`

Operation: `v2.updateExportSettingsForConnection`

Updates the [export settings on the Connection.](/docs/foundry/data-connection/export-overview/#enable-exports-for-source)
Only users with Information Security Officer role can modify the export settings.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-connection-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/connectivity-v2-resources/connections/update-export-settings-for-connection.json
