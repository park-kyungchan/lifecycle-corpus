---
title: "Remove Marking Role Assignments"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/marking-role-assignments/remove-marking-role-assignments/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Remove Marking Role Assignments

`POST /api/v2/admin/markings/{markingId}/roleAssignments/remove`

Operation: `v2.removeMarkingRoleAssignments`

Removes role assignments for the given Marking. For Organization markings, only the USE and DECLASSIFY
roles are supported; the ADMINISTER role must be managed via the Organization Role Assignment endpoints.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/admin-v2-resources/marking-role-assignments/remove-marking-role-assignments.json
