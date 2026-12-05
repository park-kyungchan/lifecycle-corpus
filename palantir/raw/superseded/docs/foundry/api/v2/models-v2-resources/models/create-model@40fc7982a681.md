---
title: "Create Model"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/models/create-model/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Model

`POST /api/v2/models`

Operation: `v2.createModel`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Creates a new Model with no versions.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.createModel",
    "path": "/api/v2/models",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nCreates a new Model with no versions.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-write`.\n",
    "scopes": [
      {
        "name": "api:models-write"
      }
    ],
    "pathParameters": [],
    "queryParameters": [
      {
        "name": "preview",
        "description": "Enables the use of preview functionality.",
        "generalDescription": null,
        "type": {
          "type": "booleanType",
          "booleanType": {}
        },
        "required": false,
        "format": null,
        "example": "true",
        "children": []
      }
    ],
    "request": {
      "body": {
        "name": "CreateModelRequest",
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
            "name": "name",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "House Pricing Model",
            "children": []
          },
          {
            "name": "parentFolderRid",
            "description": "The unique resource identifier (RID) of a Folder.",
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
            "example": "ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791",
            "children": []
          }
        ]
      },
      "example": "{\"parentFolderRid\":\"ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791\",\"name\":\"House Pricing Model\"}"
    },
    "response": {
      "body": {
        "name": "Model",
        "description": "The created Model",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"rid\":\"ri.models.main.model.f351c142-0e4c-4b12-adc2-6e1539737ae9\"}",
        "children": [
          {
            "name": "rid",
            "description": "The Resource Identifier (RID) of a Model.",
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
            "example": "ri.models.main.model.f351c142-0e4c-4b12-adc2-6e1539737ae9",
            "children": []
          }
        ]
      },
      "example": "{\"rid\":\"ri.models.main.model.f351c142-0e4c-4b12-adc2-6e1539737ae9\"}"
    },
    "errorResponses": [
      {
        "name": "ResourceNameAlreadyExists",
        "errorCode": "CONFLICT",
        "description": "The provided resource name is already in use by another resource in the same folder.\n",
        "parameters": [
          "parentFolderRid",
          "displayName"
        ]
      },
      {
        "name": "InvalidDisplayName",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The display name of a resource should not be exactly `.` or `..`, contain a forward slash `/` and must be\nless than or equal to 700 characters.\n",
        "parameters": [
          "displayName"
        ]
      },
      {
        "name": "CreateModelPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not create the Model.",
        "parameters": []
      }
    ]
  }
}
```
