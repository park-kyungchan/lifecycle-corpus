---
title: "Create Model Studio"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/model-studios/create-model-studio/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Model Studio

`POST /api/v2/models/modelStudios`

Operation: `v2.createModelStudio`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Creates a new Model Studio.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.createModelStudio",
    "path": "/api/v2/models/modelStudios",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nCreates a new Model Studio.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-write`.\n",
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
        "name": "CreateModelStudioRequest",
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
            "description": "The name of the Model Studio.",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "",
            "children": []
          },
          {
            "name": "parentFolderRid",
            "description": "The RID of the parent folder where the studio will be created.",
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
      "example": "{\"parentFolderRid\":\"ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791\"}"
    },
    "response": {
      "body": {
        "name": "ModelStudio",
        "description": "The created ModelStudio",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"createdTime\":\"2003-05-06T12:34:56.789Z\",\"rid\":\"ri.models.main.model-studio.a1b2c3d4-e5f6-7890-abcd-ef1234567890\",\"folderRid\":\"ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791\"}",
        "children": [
          {
            "name": "rid",
            "description": "The Resource Identifier (RID) of a Model Studio.",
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
            "example": "ri.models.main.model-studio.a1b2c3d4-e5f6-7890-abcd-ef1234567890",
            "children": []
          },
          {
            "name": "folderRid",
            "description": "The parent folder containing this Model Studio.",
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
          },
          {
            "name": "createdTime",
            "description": "The time at which the resource was created.\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": {
              "type": "dateTimeFormat",
              "dateTimeFormat": {}
            },
            "example": "2003-05-06T12:34:56.789Z",
            "children": []
          }
        ]
      },
      "example": "{\"createdTime\":\"2003-05-06T12:34:56.789Z\",\"rid\":\"ri.models.main.model-studio.a1b2c3d4-e5f6-7890-abcd-ef1234567890\",\"folderRid\":\"ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791\"}"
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
        "name": "InvalidModelStudioCreateRequest",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The request to create a Model Studio contains invalid arguments.",
        "parameters": []
      },
      {
        "name": "CreateModelStudioPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not create the ModelStudio.",
        "parameters": []
      }
    ]
  }
}
```
