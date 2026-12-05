---
title: "Restore Resource"
source_url: "https://www.palantir.com/docs/foundry/api/v2/filesystem-v2-resources/resources/restore-resource/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Restore Resource

`POST /api/v2/filesystem/resources/{resourceRid}/restore`

Operation: `v2.restoreResource`

Restore the given resource and any directly trashed ancestors from the trash. If the resource is not
trashed, this operation will be ignored.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/filesystem-v2-resources/resources/restore-resource.json
