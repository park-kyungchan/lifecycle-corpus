---
title: "Update Secrets For Connection"
source_url: "https://www.palantir.com/docs/foundry/api/v2/connectivity-v2-resources/connections/update-secrets-for-connection/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Update Secrets For Connection

`POST /api/v2/connectivity/connections/{connectionRid}/updateSecrets`

Operation: `v2.updateSecretsForConnection`

Updates the secrets on the connection to the specified secret values.
Secrets that are currently configured on the connection but are omitted in the request will remain unchanged.

Secrets are transmitted over the network encrypted using TLS. Once the secrets reach Foundry's servers, 
they will be temporarily decrypted and remain in plaintext in memory to be processed as needed. 
They will stay in plaintext in memory until the garbage collection process cleans up the memory. 
The secrets are always stored encrypted on our servers.

By using this endpoint, you acknowledge and accept any potential risks associated with the temporary 
in-memory handling of secrets. If you do not want your secrets to be temporarily decrypted, you should 
use the Foundry UI instead.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-connection-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/connectivity-v2-resources/connections/update-secrets-for-connection.json
