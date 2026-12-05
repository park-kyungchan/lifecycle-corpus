---
title: "Get Groups Batch"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/groups/get-groups-batch/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Groups Batch

`POST /api/v2/admin/groups/getBatch`

Operation: `v2.getGroupsBatch`

Execute multiple get requests on Group.

The maximum batch size for this endpoint is 500.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/admin-v2-resources/groups/get-groups-batch.json
