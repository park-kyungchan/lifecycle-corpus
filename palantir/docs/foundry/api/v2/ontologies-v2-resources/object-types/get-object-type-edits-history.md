---
title: "Get Object Type Edits History"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/object-types/get-object-type-edits-history/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Object Type Edits History

`POST /api/v2/ontologies/{ontology}/objectTypes/{objectType}/editsHistory`

Operation: `v2.getObjectTypeEditsHistory`

Returns the history of edits (additions, modifications, deletions) for objects of a
specific object type. This endpoint provides visibility into all actions that have
modified objects of this type.

The edits are returned in reverse chronological order (most recent first) by default. 

Note that filters are ignored for OSv1 object types.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/ontologies-v2-resources/object-types/get-object-type-edits-history.json
