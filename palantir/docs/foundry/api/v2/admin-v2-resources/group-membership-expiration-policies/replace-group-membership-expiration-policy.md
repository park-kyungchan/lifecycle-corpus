---
title: "Replace Group Membership Expiration Policy"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/group-membership-expiration-policies/replace-group-membership-expiration-policy/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Replace Group Membership Expiration Policy

`PUT /api/v2/admin/groups/{groupId}/membershipExpirationPolicy`

Operation: `v2.replaceGroupMembershipExpirationPolicy`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Replace the GroupMembershipExpirationPolicy.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/admin-v2-resources/group-membership-expiration-policies/replace-group-membership-expiration-policy.json
