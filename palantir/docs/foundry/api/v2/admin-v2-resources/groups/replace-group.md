---
title: "Replace Group"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/groups/replace-group/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Replace Group

`PUT /api/v2/admin/groups/{groupId}`

Operation: `v2.replaceGroup`

When replacing groups, you must send all attributes that begin with `multipass:` exactly as they appear when calling the Get Group endpoint.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/admin-v2-resources/groups/replace-group.json
