---
title: "Remove Enrollment Role Assignments"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/enrollment-role-assignments/remove-enrollment-role-assignments/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Remove Enrollment Role Assignments

`POST /api/v2/admin/enrollments/{enrollmentRid}/roleAssignments/remove`

Operation: `v2.removeEnrollmentRoleAssignments`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Remove roles from principals for the given Enrollment. At most 100 role assignments can be removed in a single request.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/admin-v2-resources/enrollment-role-assignments/remove-enrollment-role-assignments.json
