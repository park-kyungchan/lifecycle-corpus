---
title: "Get Configuration Connections Batch"
source_url: "https://www.palantir.com/docs/foundry/api/v2/connectivity-v2-resources/connections/get-configuration-connections-batch/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Configuration Connections Batch

`POST /api/v2/connectivity/connections/getConfigurationBatch`

Operation: `v2.getConfigurationConnectionsBatch`

Returns a map of Connection RIDs to their corresponding configurations.
Connections are filtered from the response if they don't exist or the requesting token lacks the required permissions.


The maximum batch size for this endpoint is 200.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-connection-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/connectivity-v2-resources/connections/get-configuration-connections-batch.json
