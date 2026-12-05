---
title: "Get Dataset"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/datasets/get-dataset/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Dataset

`GET /api/v2/datasets/{datasetRid}`

Operation: `v2.getDataset`

Get the Dataset with the specified rid.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getDataset",
    "path": "/api/v2/datasets/{datasetRid}",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Get the Dataset with the specified rid.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-read`.\n",
    "scopes": [
      {
        "name": "api:datasets-read"
      }
    ],
    "pathParameters": [
      {
        "name": "datasetRid",
        "description": "The Resource Identifier (RID) of a Dataset.\n",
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
        "example": "ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da",
        "children": []
      }
    ],
    "queryParameters": [],
    "request": null,
    "response": {
      "body": {
        "name": "Dataset",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"parentFolderRid\":\"ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791\",\"name\":\"My Dataset\",\"rid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\"}",
        "children": [
          {
            "name": "rid",
            "description": "The Resource Identifier (RID) of a Dataset.\n",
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
            "example": "ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da",
            "children": []
          },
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
            "example": "My Dataset",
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
      "example": "{\"parentFolderRid\":\"ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791\",\"name\":\"My Dataset\",\"rid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\"}"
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
        "name": "DatasetNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested dataset could not be found, or the client token does not have access to it.\n",
        "parameters": [
          "datasetRid"
        ]
      }
    ]
  }
}
```
