---
title: "List Property Attachments"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/attachment-properties/list-property-attachments/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Property Attachments

`GET /api/v2/ontologies/{ontology}/objects/{objectType}/{primaryKey}/attachments/{property}`

Operation: `v2.listPropertyAttachments`

Get the metadata of attachments parented to the given object.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/ontologies-v2-resources/attachment-properties/list-property-attachments.json
