---
title: "List Marking Role Assignments"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/marking-role-assignments/list-marking-role-assignments/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Marking Role Assignments

`GET /api/v2/admin/markings/{markingId}/roleAssignments`

Operation: `v2.listMarkingRoleAssignments`

List all principals who are assigned a role for the given Marking. Ignores the `pageSize` parameter.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/admin-v2-resources/marking-role-assignments/list-marking-role-assignments.json
