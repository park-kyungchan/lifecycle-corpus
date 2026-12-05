---
title: "Get Model Studio"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/model-studios/get-model-studio/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Model Studio

`GET /api/v2/models/modelStudios/{modelStudioRid}`

Operation: `v2.getModelStudio`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Gets details about a Model Studio by its RID.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getModelStudio",
    "path": "/api/v2/models/modelStudios/{modelStudioRid}",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nGets details about a Model Studio by its RID.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.\n",
    "scopes": [
      {
        "name": "api:models-read"
      }
    ],
    "pathParameters": [
      {
        "name": "modelStudioRid",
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
      }
    ],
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
    "request": null,
    "response": {
      "body": {
        "name": "ModelStudio",
        "description": null,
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
        "name": "ModelStudioNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given ModelStudio could not be found.",
        "parameters": [
          "modelStudioRid"
        ]
      }
    ]
  }
}
```
