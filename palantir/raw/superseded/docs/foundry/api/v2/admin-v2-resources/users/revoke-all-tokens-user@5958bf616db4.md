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

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.revokeAllTokensUser",
    "path": "/api/v2/admin/users/{userId}/revokeAllTokens",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Invalidate all previously issued authentication tokens for the user including active browser sessions and long-lived\ndevelopment tokens. If the user has active sessions in a browser, this will force re-authentication.\n\nPreviously issued authentication tokens may not appear as explicitly revoked but they will not be considered valid when\nused to authenticate requests. The invalidation may not take effect immediately, but will take effect within a couple of minutes.\n\nThe caller must have permission to manage users for the target user's organization.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.\n",
    "scopes": [
      {
        "name": "api:admin-write"
      }
    ],
    "pathParameters": [
      {
        "name": "userId",
        "description": "A Foundry User ID.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": {
          "type": "stringFormat",
          "stringFormat": {}
        },
        "example": "dd05feb8-662a-445d-8f4c-ce92d46bedeb",
        "children": []
      }
    ],
    "queryParameters": [],
    "request": null,
    "response": null,
    "errorResponses": [
      {
        "name": "UserDeleted",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The user is deleted.",
        "parameters": [
          "principalId"
        ]
      },
      {
        "name": "RevokeAllTokensUserPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not revokeAllTokens the User.",
        "parameters": [
          "userId"
        ]
      },
      {
        "name": "UserNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given User could not be found.",
        "parameters": [
          "userId"
        ]
      }
    ]
  }
}
```
