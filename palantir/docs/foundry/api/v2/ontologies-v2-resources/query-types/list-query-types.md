---
title: "List Query Types"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/query-types/list-query-types/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Query Types

`GET /api/v2/ontologies/{ontology}/queryTypes`

Operation: `v2.listQueryTypesV2`

Lists the query types for the given Ontology.

Each query type is returned at its latest version. The latest version is the one that was most recently
published, which may be a pre-release version.

Each page may be smaller than the requested page size. However, it is guaranteed that if there are more
results available, at least one result will be present in the response.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/ontologies-v2-resources/query-types/list-query-types.json
