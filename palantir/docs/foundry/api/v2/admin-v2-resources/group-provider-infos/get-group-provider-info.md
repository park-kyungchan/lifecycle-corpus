---
title: "Get Group Provider Info"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/group-provider-infos/get-group-provider-info/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Group Provider Info

`GET /api/v2/admin/groups/{groupId}/providerInfo`

Operation: `v2.getGroupProviderInfo`

Get the GroupProviderInfo.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getGroupProviderInfo",
    "path": "/api/v2/admin/groups/{groupId}/providerInfo",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Get the GroupProviderInfo.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.\n",
    "scopes": [
      {
        "name": "api:admin-read"
      }
    ],
    "pathParameters": [
      {
        "name": "groupId",
        "description": "A Foundry Group ID.",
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
        "example": "0d1fe74e-2b70-4a93-9b1a-80070637788b",
        "children": []
      }
    ],
    "queryParameters": [],
    "request": null,
    "response": {
      "body": {
        "name": "GroupProviderInfo",
        "description": null,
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
            "description": "The ID of the Group in the external authentication provider. This value is determined by the authentication provider.\nAt most one Group can have a given provider ID in a given Realm.\n",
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
        "name": "GetGroupProviderInfoPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The provided token does not have permission to view the provider information for the given group.",
        "parameters": [
          "groupId"
        ]
      },
      {
        "name": "GroupProviderInfoNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given GroupProviderInfo could not be found.",
        "parameters": [
          "groupId"
        ]
      },
      {
        "name": "GroupNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Group could not be found.",
        "parameters": [
          "groupId"
        ]
      }
    ]
  }
}
```
