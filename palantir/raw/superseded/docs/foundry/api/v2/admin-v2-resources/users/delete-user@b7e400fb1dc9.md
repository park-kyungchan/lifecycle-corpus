---
title: "Delete User"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/users/delete-user/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Delete User

`DELETE /api/v2/admin/users/{userId}`

Operation: `v2.deleteUser`

Delete the User with the specified id.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.deleteUser",
    "path": "/api/v2/admin/users/{userId}",
    "operationType": {
      "type": "delete",
      "delete": {}
    },
    "description": "Delete the User with the specified id.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.\n",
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
        "name": "DeleteUserPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not delete the User.",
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
