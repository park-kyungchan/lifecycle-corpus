---
title: "List Marking Members"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/marking-members/list-marking-members/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Marking Members

`GET /api/v2/admin/markings/{markingId}/markingMembers`

Operation: `v2.listMarkingMembers`

Lists all principals who can view resources protected by the given Marking. Ignores the `pageSize` parameter.
Requires `api:admin-write` because only marking administrators can view marking members.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/admin-v2-resources/marking-members/list-marking-members.json
