---
title: "Replace User Provider Info"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/user-provider-infos/replace-user-provider-info/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Replace User Provider Info

`PUT /api/v2/admin/users/{userId}/providerInfo`

Operation: `v2.replaceUserProviderInfo`

Replace the UserProviderInfo.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.replaceUserProviderInfo",
    "path": "/api/v2/admin/users/{userId}/providerInfo",
    "operationType": {
      "type": "put",
      "put": {}
    },
    "description": "Replace the UserProviderInfo.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.\n",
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
    "request": {
      "body": {
        "name": "ReplaceUserProviderInfoRequest",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": null,
        "children": [
          {
            "name": "providerId",
            "description": "The ID of the User in the external authentication provider. This value is determined by the authentication provider.\nAt most one User can have a given provider ID in a given Realm.\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "2838c8f3-d76a-4e99-acf1-1dee537e4c48",
            "children": []
          }
        ]
      },
      "example": "{\"providerId\":\"2838c8f3-d76a-4e99-acf1-1dee537e4c48\"}"
    },
    "response": {
      "body": {
        "name": "UserProviderInfo",
        "description": "The replaced UserProviderInfo",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"providerId\":\"2838c8f3-d76a-4e99-acf1-1dee537e4c48\"}",
        "children": [
          {
            "name": "providerId",
            "description": "The ID of the User in the external authentication provider. This value is determined by the authentication provider.\nAt most one User can have a given provider ID in a given Realm.\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "2838c8f3-d76a-4e99-acf1-1dee537e4c48",
            "children": []
          }
        ]
      },
      "example": "{\"providerId\":\"2838c8f3-d76a-4e99-acf1-1dee537e4c48\"}"
    },
    "errorResponses": [
      {
        "name": "GetUserProviderInfoPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The provided token does not have permission to view the provider information for the given user.",
        "parameters": [
          "userId"
        ]
      },
      {
        "name": "CannotReplaceProviderInfoForPrincipalInProtectedRealm",
        "errorCode": "INVALID_ARGUMENT",
        "description": "Provider information for Principals in this Realm cannot be replaced.",
        "parameters": [
          "principalId",
          "realm"
        ]
      },
      {
        "name": "UserDeleted",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The user is deleted.",
        "parameters": [
          "principalId"
        ]
      },
      {
        "name": "ReplaceUserProviderInfoPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not replace the UserProviderInfo.",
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
      },
      {
        "name": "UserProviderInfoNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given UserProviderInfo could not be found.",
        "parameters": [
          "userId"
        ]
      }
    ]
  }
}
```
