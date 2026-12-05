---
title: "List Children Of Folder"
source_url: "https://www.palantir.com/docs/foundry/api/v2/filesystem-v2-resources/folders/list-children-of-folder/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Children Of Folder

`GET /api/v2/filesystem/folders/{folderRid}/children`

Operation: `v2.listChildrenOfFolder`

List all child resources of the Folder.

This is a paged endpoint. The page size will be limited to 2,000 results per page. If no page size is
provided, this page size will also be used as the default.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listChildrenOfFolder",
    "path": "/api/v2/filesystem/folders/{folderRid}/children",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "List all child resources of the Folder.\n\nThis is a paged endpoint. The page size will be limited to 2,000 results per page. If no page size is\nprovided, this page size will also be used as the default.\n",
    "scopes": [],
    "pathParameters": [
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
    ],
    "queryParameters": [
      {
        "name": "pageSize",
        "description": "The page size to use for the endpoint.",
        "generalDescription": null,
        "type": {
          "type": "integerType",
          "integerType": {}
        },
        "required": false,
        "format": null,
        "example": "",
        "children": []
      },
      {
        "name": "pageToken",
        "description": "The page token indicates where to start paging. This should be omitted from the first page's request.\nTo fetch the next page, clients should take the value from the `nextPageToken` field of the previous response\nand use it to populate the `pageToken` field of the next request.",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": false,
        "format": null,
        "example": "",
        "children": []
      }
    ],
    "request": null,
    "response": {
      "body": {
        "name": "ListChildrenOfFolderResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"projectRid\":\"ri.compass.main.folder.4cae7c13-b59f-48f6-9ef2-dbde603e4e33\",\"updatedTime\":\"2024-09-25T17:29:35.974Z\",\"updatedBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"displayName\":\"My Dataset\",\"description\":\"This dataset contains important data about Empyrean Airlines\",\"rid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"type\":\"FOUNDRY_DATASET\",\"spaceRid\":\"ri.compass.main.folder.a86ad5f5-3db5-48e4-9fdd-00aa3e5731ca\",\"trashStatus\":\"NOT_TRASHED\",\"parentFolderRid\":\"ri.compass.main.folder.4cae7c13-b59f-48f6-9ef2-dbde603e4e33\",\"path\":\"/Empyrean Airlines/My Important Project/My Dataset\",\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"createdTime\":\"2024-09-25T17:29:35.974Z\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "Resource",
                "listItemType": {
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
                "name": "Resource",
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
                    "description": "The unique resource identifier (RID) of a resource.",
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
                    "name": "displayName",
                    "description": "The display name of the resource",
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
                    "name": "description",
                    "description": "The description of the resource",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "This dataset contains important data about Empyrean Airlines",
                    "children": []
                  },
                  {
                    "name": "documentation",
                    "description": "The documentation associated with the resource",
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
                    "example": "/Empyrean Airlines/My Important Project/My Dataset",
                    "children": []
                  },
                  {
                    "name": "type",
                    "description": "The type of the resource derived from the Resource Identifier (RID).",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "AIP_PROFILE",
                          "AIP_AGENTS_AGENT",
                          "AIP_AGENTS_SESSION",
                          "AIP_ASSIST_FLOW_CAPTURE",
                          "AIP_ASSIST_WALKTHROUGH",
                          "ARTIFACTS_REPOSITORY",
                          "BELLASO_CIPHER_CHANNEL",
                          "BELLASO_CIPHER_LICENSE",
                          "BLACKSMITH_DOCUMENT",
                          "BLOBSTER_ARCHIVE",
                          "BLOBSTER_AUDIO",
                          "BLOBSTER_BLOB",
                          "BLOBSTER_CODE",
                          "BLOBSTER_CONFIGURATION",
                          "BLOBSTER_DOCUMENT",
                          "BLOBSTER_IMAGE",
                          "BLOBSTER_JUPYTERNOTEBOOK",
                          "BLOBSTER_PDF",
                          "BLOBSTER_PRESENTATION",
                          "BLOBSTER_SPREADSHEET",
                          "BLOBSTER_VIDEO",
                          "BLOBSTER_XML",
                          "CARBON_WORKSPACE",
                          "COMPASS_FOLDER",
                          "COMPASS_WEB_LINK",
                          "CONTOUR_ANALYSIS",
                          "DATA_HEALTH_MONITORING_VIEW",
                          "DECISIONS_EXPLORATION",
                          "DREDDIE_PIPELINE",
                          "EDDIE_LOGIC",
                          "EDDIE_PIPELINE",
                          "FFORMS_FORM",
                          "FLOW_WORKFLOW",
                          "FOUNDRY_DATASET",
                          "FOUNDRY_DEPLOYED_APP",
                          "FOUNDRY_ACADEMY_TUTORIAL",
                          "FOUNDRY_CONTAINER_SERVICE_CONTAINER",
                          "FOUNDRY_ML_OBJECTIVE",
                          "FOUNDRY_TEMPLATES_TEMPLATE",
                          "FUSION_DOCUMENT",
                          "GEOTIME_CATALOG_INTEGRATION",
                          "GPS_VIEW",
                          "HUBBLE_EXPLORATION_LAYOUT",
                          "HYPERAUTO_INTEGRATION",
                          "LOGIC_FLOWS_CONNECTED_FLOW",
                          "MACHINERY_DOCUMENT",
                          "MAGRITTE_AGENT",
                          "MAGRITTE_DRIVER",
                          "MAGRITTE_EXPORT",
                          "MAGRITTE_SOURCE",
                          "MARKETPLACE_BLOCK_SET_INSTALLATION",
                          "MARKETPLACE_BLOCK_SET_REPO",
                          "MARKETPLACE_LOCAL",
                          "MARKETPLACE_REMOTE_STORE",
                          "MIO_MEDIA_SET",
                          "MODELS_MODEL",
                          "MODELS_MODEL_VERSION",
                          "MONOCLE_GRAPH",
                          "NOTEPAD_NOTEPAD",
                          "NOTEPAD_NOTEPAD_TEMPLATE",
                          "OBJECT_SENTINEL_MONITOR",
                          "OBJECT_SET_VERSIONED_OBJECT_SET",
                          "OPUS_GRAPH",
                          "OPUS_GRAPH_TEMPLATE",
                          "OPUS_MAP",
                          "OPUS_MAP_LAYER",
                          "OPUS_MAP_TEMPLATE",
                          "OPUS_SEARCH_AROUND",
                          "QUIVER_ANALYSIS",
                          "QUIVER_ARTIFACT",
                          "QUIVER_DASHBOARD",
                          "QUIVER_FUNCTION",
                          "QUIVER_OBJECT_SET_PATH",
                          "REPORT_REPORT",
                          "SLATE_DOCUMENT",
                          "SOLUTION_DESIGN_DIAGRAM",
                          "STEMMA_REPOSITORY",
                          "TABLES_TABLE",
                          "TAURUS_WORKFLOW",
                          "THIRD_PARTY_APPLICATIONS_APPLICATION",
                          "TIME_SERIES_CATALOG_SYNC",
                          "VECTOR_TEMPLATE",
                          "VECTOR_WORKBOOK",
                          "WORKSHOP_MODULE",
                          "WORKSHOP_STATE"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "FOUNDRY_DATASET",
                    "children": []
                  },
                  {
                    "name": "createdBy",
                    "description": "The user that created the resource",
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
                    "description": "The user that last updated the resource.",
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
                    "description": "The timestamp that the resource was last created.",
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
                    "description": "The timestamp that the resource was last modified. For folders, this includes any of its descendants. For\ntop level folders (spaces and projects), this is not updated by child updates for performance reasons.\n",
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
                    "description": "The trash status of the resource. If trashed, this could either be because the resource itself has been\ntrashed or because one of its ancestors has been trashed.\n",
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
                    "description": "The parent folder Resource Identifier (RID). For projects, this will be the Space RID.",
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
                    "description": "The Project Resource Identifier (RID) that the resource lives in. If the resource itself is a\nProject, this value will still be populated with the Project RID.\n",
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
                    "name": "spaceRid",
                    "description": "The Space Resource Identifier (RID) that the resource lives in.\n",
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
          },
          {
            "name": "nextPageToken",
            "description": "The page token indicates where to start paging. This should be omitted from the first page's request.\nTo fetch the next page, clients should take the value from the `nextPageToken` field of the previous response\nand use it to populate the `pageToken` field of the next request.\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": null,
            "example": "",
            "children": []
          }
        ]
      },
      "example": "{\"data\":[{\"projectRid\":\"ri.compass.main.folder.4cae7c13-b59f-48f6-9ef2-dbde603e4e33\",\"updatedTime\":\"2024-09-25T17:29:35.974Z\",\"updatedBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"displayName\":\"My Dataset\",\"description\":\"This dataset contains important data about Empyrean Airlines\",\"rid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"type\":\"FOUNDRY_DATASET\",\"spaceRid\":\"ri.compass.main.folder.a86ad5f5-3db5-48e4-9fdd-00aa3e5731ca\",\"trashStatus\":\"NOT_TRASHED\",\"parentFolderRid\":\"ri.compass.main.folder.4cae7c13-b59f-48f6-9ef2-dbde603e4e33\",\"path\":\"/Empyrean Airlines/My Important Project/My Dataset\",\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"createdTime\":\"2024-09-25T17:29:35.974Z\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}"
    },
    "errorResponses": [
      {
        "name": "InvalidFolder",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The given resource is not a Folder.",
        "parameters": [
          "resourceRid"
        ]
      },
      {
        "name": "GetRootFolderNotSupported",
        "errorCode": "INVALID_ARGUMENT",
        "description": "Getting the root folder as a resource is not supported.",
        "parameters": []
      },
      {
        "name": "GetSpaceResourceNotSupported",
        "errorCode": "INVALID_ARGUMENT",
        "description": "Getting a space as a resource is not supported.",
        "parameters": [
          "spaceRid"
        ]
      },
      {
        "name": "FolderNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Folder could not be found.",
        "parameters": [
          "folderRid"
        ]
      },
      {
        "name": "ResourceNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Resource could not be found.",
        "parameters": [
          "resourceRid"
        ]
      }
    ]
  }
}
```
