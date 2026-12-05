---
title: "List Object Types"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/object-types/list-object-types/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Object Types

`GET /api/v2/ontologies/{ontology}/objectTypes`

Operation: `v2.listObjectTypesV2`

Lists the object types for the given Ontology.

Each page may be smaller or larger than the requested page size. However, it is guaranteed that if there are
more results available, at least one result will be present in the
response.

Note: the `aliases` field is not populated on this endpoint and will always be empty. To retrieve object type
aliases, use the get-by-RID read paths (e.g. `getObjectTypeV2`).


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/ontologies-v2-resources/object-types/list-object-types.json
