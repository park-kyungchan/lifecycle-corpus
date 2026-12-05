---
title: "Remove Organization Role Assignments"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/organization-role-assignments/remove-organization-role-assignments/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Remove Organization Role Assignments

`POST /api/v2/admin/organizations/{organizationRid}/roleAssignments/remove`

Operation: `v2.removeOrganizationRoleAssignments`

Remove roles from principals for the given Organization. At most 100 role assignments can be removed in a single request.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/admin-v2-resources/organization-role-assignments/remove-organization-role-assignments.json
