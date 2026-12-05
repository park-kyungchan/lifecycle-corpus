---
title: "Upload Custom Jdbc Drivers Connection"
source_url: "https://www.palantir.com/docs/foundry/api/v2/connectivity-v2-resources/connections/upload-custom-jdbc-drivers-connection/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Upload Custom Jdbc Drivers Connection

`POST /api/v2/connectivity/connections/{connectionRid}/uploadCustomJdbcDrivers`

Operation: `v2.uploadCustomJdbcDriversConnection`

Upload custom jdbc drivers to an existing JDBC connection.
The body of the request must contain the binary content of the file and the `Content-Type` header must be `application/octet-stream`.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-connection-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/connectivity-v2-resources/connections/upload-custom-jdbc-drivers-connection.json
