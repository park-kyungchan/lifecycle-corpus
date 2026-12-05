---
title: "Get Interface Type"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/ontology-interfaces/get-interface-type/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Interface Type

`GET /api/v2/ontologies/{ontology}/interfaceTypes/{interfaceType}`

Operation: `v2.getInterfaceType`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Gets a specific interface type with the given API name.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/ontologies-v2-resources/ontology-interfaces/get-interface-type.json
