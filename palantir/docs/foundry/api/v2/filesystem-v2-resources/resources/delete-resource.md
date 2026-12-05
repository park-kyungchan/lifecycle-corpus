---
title: "Delete Resource"
source_url: "https://www.palantir.com/docs/foundry/api/v2/filesystem-v2-resources/resources/delete-resource/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Delete Resource

`DELETE /api/v2/filesystem/resources/{resourceRid}`

Operation: `v2.deleteResource`

Move the given resource to the trash. Following this operation, the resource can be restored, using the
`restore` operation, or permanently deleted using the `permanentlyDelete` operation.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/filesystem-v2-resources/resources/delete-resource.json
