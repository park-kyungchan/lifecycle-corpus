---
title: "Get Folders Batch"
source_url: "https://www.palantir.com/docs/foundry/api/v2/filesystem-v2-resources/folders/get-folders-batch/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Folders Batch

`POST /api/v2/filesystem/folders/getBatch`

Operation: `v2.getFoldersBatch`

Fetches multiple folders in a single request.


The maximum batch size for this endpoint is 1000.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getFoldersBatch",
    "path": "/api/v2/filesystem/folders/getBatch",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Fetches multiple folders in a single request.\n\n\nThe maximum batch size for this endpoint is 1000.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-read`.\n",
    "scopes": [
      {
        "name": "api:filesystem-read"
      }
    ],
    "pathParameters": [],
    "queryParameters": [],
    "request": {
      "body": {
        "name": "body",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "listType",
          "listType": {
            "listItemAlias": "GetFoldersBatchRequestElement",
            "listItemType": {
              "type": "objectType",
              "objectType": {}
            }
          }
        },
        "required": true,
        "format": null,
        "example": null,
        "children": [
          {
            "name": "GetFoldersBatchRequestElement",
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
                "name": "folderRid",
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
                "example": "ri.compass.main.folder.01a79a9d-e293-48db-a585-9ffe221536e8",
                "children": []
              }
            ]
          }
        ]
      },
      "example": "[{\"folderRid\":\"ri.compass.main.folder.01a79a9d-e293-48db-a585-9ffe221536e8\"}]"
    },
    "response": {
      "body": {
        "name": "GetFoldersBatchResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":{\"ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791\":{\"projectRid\":\"ri.compass.main.folder.4cae7c13-b59f-48f6-9ef2-dbde603e4e33\",\"updatedTime\":\"2024-09-25T17:29:35.974Z\",\"updatedBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"displayName\":\"My Folder\",\"description\":\"This dataset contains important data about Empyrean Airlines\",\"rid\":\"ri.compass.main.folder.01a79a9d-e293-48db-a585-9ffe221536e8\",\"type\":\"FOLDER\",\"spaceRid\":\"ri.compass.main.folder.a86ad5f5-3db5-48e4-9fdd-00aa3e5731ca\",\"trashStatus\":\"NOT_TRASHED\",\"parentFolderRid\":\"ri.compass.main.folder.4cae7c13-b59f-48f6-9ef2-dbde603e4e33\",\"path\":\"/Empyrean Airlines/My Important Project/My Folder\",\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"createdTime\":\"2024-09-25T17:29:35.974Z\"}}}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "FolderRid",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "Folder",
                "mapValueType": {
                  "type": "objectType",
                  "objectType": {}
                }
              }
            },
            "required": false,
            "format": null,
            "example": "",
            "children": [
              {
                "name": "FolderRid",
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
                "example": null,
                "children": []
              },
              {
                "name": "Folder",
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
                    "name": "rid",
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
                    "example": "ri.compass.main.folder.01a79a9d-e293-48db-a585-9ffe221536e8",
                    "children": []
                  },
                  {
                    "name": "displayName",
                    "description": "The display name of the resource",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "My Folder",
                    "children": []
                  },
                  {
                    "name": "description",
                    "description": "The description associated with the Folder.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": []
                  },
                  {
                    "name": "documentation",
                    "description": "The documentation associated with the Folder.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": []
                  },
                  {
                    "name": "path",
                    "description": "The full path to the resource, including the resource name itself",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "/Empyrean Airlines/My Important Project/My Folder",
                    "children": []
                  },
                  {
                    "name": "type",
                    "description": "A folder can be a regular Folder, a\n[Project](/docs/foundry/getting-started/projects-and-resources/#projects) or a\n[Space](/docs/foundry/security/orgs-and-spaces/#spaces).\n",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "FOLDER",
                          "SPACE",
                          "PROJECT"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "FOLDER",
                    "children": []
                  },
                  {
                    "name": "createdBy",
                    "description": "The Foundry user who created this resource",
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
                    "example": "f05f8da4-b84c-4fca-9c77-8af0b13d11de",
                    "children": []
                  },
                  {
                    "name": "updatedBy",
                    "description": "The Foundry user who last updated this resource",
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
                    "example": "f05f8da4-b84c-4fca-9c77-8af0b13d11de",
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
                    "example": "2024-09-25T17:29:35.974Z",
                    "children": []
                  },
                  {
                    "name": "updatedTime",
                    "description": "The time at which the resource was most recently updated.\n",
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
                    "example": "2024-09-25T17:29:35.974Z",
                    "children": []
                  },
                  {
                    "name": "trashStatus",
                    "description": "The trash status of the Folder. If trashed, this could either be because the Folder itself has been\ntrashed or because one of its ancestors has been trashed.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "DIRECTLY_TRASHED",
                          "ANCESTOR_TRASHED",
                          "NOT_TRASHED"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "NOT_TRASHED",
                    "children": []
                  },
                  {
                    "name": "parentFolderRid",
                    "description": "The parent folder Resource Identifier (RID). For Projects, this will be the Space RID and for Spaces,\nthis value will be the root folder (`ri.compass.main.folder.0`).\n",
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
                    "example": "ri.compass.main.folder.4cae7c13-b59f-48f6-9ef2-dbde603e4e33",
                    "children": []
                  },
                  {
                    "name": "projectRid",
                    "description": "The Project Resource Identifier (RID) that the Folder lives in. If the Folder is a Space, this value will\nnot be defined.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": {
                      "type": "stringFormat",
                      "stringFormat": {}
                    },
                    "example": "ri.compass.main.folder.4cae7c13-b59f-48f6-9ef2-dbde603e4e33",
                    "children": []
                  },
                  {
                    "name": "spaceRid",
                    "description": "The Space Resource Identifier (RID) that the Folder lives in. If the Folder is a Space, this value will\nbe the same as the Folder RID.\n",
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
                    "example": "ri.compass.main.folder.a86ad5f5-3db5-48e4-9fdd-00aa3e5731ca",
                    "children": []
                  }
                ]
              }
            ]
          }
        ]
      },
      "example": "{\"data\":{\"ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791\":{\"projectRid\":\"ri.compass.main.folder.4cae7c13-b59f-48f6-9ef2-dbde603e4e33\",\"updatedTime\":\"2024-09-25T17:29:35.974Z\",\"updatedBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"displayName\":\"My Folder\",\"description\":\"This dataset contains important data about Empyrean Airlines\",\"rid\":\"ri.compass.main.folder.01a79a9d-e293-48db-a585-9ffe221536e8\",\"type\":\"FOLDER\",\"spaceRid\":\"ri.compass.main.folder.a86ad5f5-3db5-48e4-9fdd-00aa3e5731ca\",\"trashStatus\":\"NOT_TRASHED\",\"parentFolderRid\":\"ri.compass.main.folder.4cae7c13-b59f-48f6-9ef2-dbde603e4e33\",\"path\":\"/Empyrean Airlines/My Important Project/My Folder\",\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"createdTime\":\"2024-09-25T17:29:35.974Z\"}}}"
    },
    "errorResponses": []
  }
}
```
