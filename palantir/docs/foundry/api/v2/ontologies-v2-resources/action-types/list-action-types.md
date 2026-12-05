---
title: "List Action Types"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/action-types/list-action-types/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Action Types

`GET /api/v2/ontologies/{ontology}/actionTypes`

Operation: `v2.listActionTypesV2`

Lists the action types for the given Ontology.

Each page may be smaller than the requested page size. However, it is guaranteed that if there are more
results available, at least one result will be present in the response.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/ontologies-v2-resources/action-types/list-action-types.json
