---
title: "List Organizations Of Project"
source_url: "https://www.palantir.com/docs/foundry/api/v2/filesystem-v2-resources/projects/list-organizations-of-project/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Organizations Of Project

`GET /api/v2/filesystem/projects/{projectRid}/organizations`

Operation: `v2.listOrganizationsOfProject`

List of Organizations directly applied to a Project. The number of Organizations on a Project is 
typically small so the `pageSize` and `pageToken` parameters are not required.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/filesystem-v2-resources/projects/list-organizations-of-project.json
