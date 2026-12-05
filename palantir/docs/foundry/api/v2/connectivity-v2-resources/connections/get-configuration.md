---
title: "Get Configuration"
source_url: "https://www.palantir.com/docs/foundry/api/v2/connectivity-v2-resources/connections/get-configuration/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Configuration

`GET /api/v2/connectivity/connections/{connectionRid}/getConfiguration`

Operation: `v2.getConfiguration`

Retrieves the ConnectionConfiguration of the [Connection](/docs/foundry/data-connection/set-up-source/) itself.
This operation is intended for use when other Connection data is not required, providing a lighter-weight alternative to `getConnection` operation.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-connection-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/connectivity-v2-resources/connections/get-configuration.json
