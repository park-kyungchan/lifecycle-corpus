---
title: "Get By Path Resources Batch"
source_url: "https://www.palantir.com/docs/foundry/api/v2/filesystem-v2-resources/resources/get-by-path-resources-batch/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get By Path Resources Batch

`POST /api/v2/filesystem/resources/getByPathBatch`

Operation: `v2.getByPathResourcesBatch`

Gets multiple resources by their absolute paths.
Returns a list of resources. If a path does not exist, is inaccessible, or refers to 
a root folder or space, it will not be included in the response.
At most 1,000 paths should be requested at once.


The maximum batch size for this endpoint is 1000.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getByPathResourcesBatch",
    "path": "/api/v2/filesystem/resources/getByPathBatch",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Gets multiple resources by their absolute paths.\nReturns a list of resources. If a path does not exist, is inaccessible, or refers to \na root folder or space, it will not be included in the response.\nAt most 1,000 paths should be requested at once.\n\n\nThe maximum batch size for this endpoint is 1000.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-read`.\n",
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
            "listItemAlias": "GetByPathResourcesBatchRequestElement",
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
            "name": "GetByPathResourcesBatchRequestElement",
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
                "name": "path",
                "description": "The path to the resource. The leading slash is optional.",
                "generalDescription": null,
                "type": {
                  "type": "stringType",
                  "stringType": {}
                },
                "required": true,
                "format": null,
                "example": "/My Organization-abcd/My Important Project/My Dataset",
                "children": []
              }
            ]
          }
        ]
      },
      "example": "[{\"path\":\"/My Organization-abcd/My Important Project/My Dataset\"}]"
    },
    "response": {
      "body": {
        "name": "GetByPathResourcesBatchResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"projectRid\":\"ri.compass.main.folder.4cae7c13-b59f-48f6-9ef2-dbde603e4e33\",\"updatedTime\":\"2024-09-25T17:29:35.974Z\",\"updatedBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"displayName\":\"My Dataset\",\"description\":\"This dataset contains important data about Empyrean Airlines\",\"rid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"type\":\"FOUNDRY_DATASET\",\"spaceRid\":\"ri.compass.main.folder.a86ad5f5-3db5-48e4-9fdd-00aa3e5731ca\",\"trashStatus\":\"NOT_TRASHED\",\"parentFolderRid\":\"ri.compass.main.folder.4cae7c13-b59f-48f6-9ef2-dbde603e4e33\",\"path\":\"/Empyrean Airlines/My Important Project/My Dataset\",\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"createdTime\":\"2024-09-25T17:29:35.974Z\"}]}",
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
          }
        ]
      },
      "example": "{\"data\":[{\"projectRid\":\"ri.compass.main.folder.4cae7c13-b59f-48f6-9ef2-dbde603e4e33\",\"updatedTime\":\"2024-09-25T17:29:35.974Z\",\"updatedBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"displayName\":\"My Dataset\",\"description\":\"This dataset contains important data about Empyrean Airlines\",\"rid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"type\":\"FOUNDRY_DATASET\",\"spaceRid\":\"ri.compass.main.folder.a86ad5f5-3db5-48e4-9fdd-00aa3e5731ca\",\"trashStatus\":\"NOT_TRASHED\",\"parentFolderRid\":\"ri.compass.main.folder.4cae7c13-b59f-48f6-9ef2-dbde603e4e33\",\"path\":\"/Empyrean Airlines/My Important Project/My Dataset\",\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"createdTime\":\"2024-09-25T17:29:35.974Z\"}]}"
    },
    "errorResponses": []
  }
}
```
