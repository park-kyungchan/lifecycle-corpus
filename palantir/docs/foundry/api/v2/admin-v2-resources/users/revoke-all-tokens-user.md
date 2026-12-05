---
title: "Revoke All Tokens User"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/users/revoke-all-tokens-user/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Revoke All Tokens User

`POST /api/v2/admin/users/{userId}/revokeAllTokens`

Operation: `v2.revokeAllTokensUser`

Invalidate all previously issued authentication tokens for the user including active browser sessions and long-lived
development tokens. If the user has active sessions in a browser, this will force re-authentication.

Previously issued authentication tokens may not appear as explicitly revoked but they will not be considered valid when
used to authenticate requests. The invalidation may not take effect immediately, but will take effect within a couple of minutes.

The caller must have permission to manage users for the target user's organization.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/admin-v2-resources/users/revoke-all-tokens-user.json
