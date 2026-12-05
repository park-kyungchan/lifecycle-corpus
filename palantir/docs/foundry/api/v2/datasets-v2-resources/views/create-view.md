---
title: "Create View"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/views/create-view/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create View

`POST /api/v2/datasets/views`

Operation: `v2.createView`

Create a new View.

To read the View immediately, use
[Create Build](/docs/foundry/api/v2/orchestration-v2-resources/builds/create-build) with the returned
`datasetRid` as a manual target on the View's branch, then wait for `SUCCEEDED` using
[Get Build](/docs/foundry/api/v2/orchestration-v2-resources/builds/get-build).


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.createView",
    "path": "/api/v2/datasets/views",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Create a new View.\n\nTo read the View immediately, use\n[Create Build](/docs/foundry/api/v2/orchestration-v2-resources/builds/create-build) with the returned\n`datasetRid` as a manual target on the View's branch, then wait for `SUCCEEDED` using\n[Get Build](/docs/foundry/api/v2/orchestration-v2-resources/builds/get-build).\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-write`.\n",
    "scopes": [
      {
        "name": "api:datasets-write"
      }
    ],
    "pathParameters": [],
    "queryParameters": [],
    "request": {
      "body": {
        "name": "CreateViewRequest",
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
          },
          {
            "name": "viewName",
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
            "name": "backingDatasets",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "ViewBackingDataset",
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
                "name": "ViewBackingDataset",
                "description": "One of the Datasets backing a View.",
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
                    "name": "branch",
                    "description": "The branch of the backing dataset. If not specified, defaults to the branch of the View.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "master",
                    "children": []
                  },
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
                  },
                  {
                    "name": "stopPropagatingMarkingIds",
                    "description": "Markings listed here will not be inherited from this backing dataset. The caller must have the DECLASSIFY \npermission on each marking listed here. If multiple backing datasets have the same marking applied,\nthe marking must be listed for each backing dataset or it will still be inherited.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "MarkingId",
                        "listItemType": {
                          "type": "stringType",
                          "stringType": {}
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "MarkingId",
                        "description": "The ID of a security marking.",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": null,
                        "children": []
                      }
                    ]
                  }
                ]
              }
            ]
          },
          {
            "name": "branch",
            "description": "The branch name of the View. If not specified, defaults to `master` for most enrollments.",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": null,
            "example": "master",
            "children": []
          },
          {
            "name": "primaryKey",
            "description": "The primary key of the dataset. Primary keys are treated as guarantees provided by the creator of the\ndataset.\n",
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": false,
            "format": null,
            "example": "{\"columns\":[\"order_id\"],\"resolution\":{\"type\":\"unique\"}}",
            "children": [
              {
                "name": "columns",
                "description": "The columns that constitute the primary key. These columns must satisfy the following constraints:\n- The list of columns must be non-empty.\n- The list must not contain duplicate columns after applying column normalization.\n- Each referenced column must exist in the schema.\n- The type of each referenced column must be one of the following: `BYTE`, `SHORT`, `DECIMAL`, `INTEGER`,\n  `LONG`, `STRING`, `BOOLEAN`, `TIMESTAMP` or `DATE`.\n",
                "generalDescription": null,
                "type": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "string",
                    "listItemType": {
                      "type": "stringType",
                      "stringType": {}
                    }
                  }
                },
                "required": false,
                "format": null,
                "example": "[\"order_id\"]",
                "children": []
              },
              {
                "name": "resolution",
                "description": "The semantics of the primary key within the dataset. For example, the unique resolution means that every\nrow in the dataset has a distinct primary key. The value of this field represents a contract for writers\nof the dataset. Writers are responsible for maintaining any related invariants, and readers may make\noptimizations based on this. Violating the assumptions of the resolution can cause undefined behavior,\nfor example, having duplicate primary keys with the unique resolution.\n",
                "generalDescription": null,
                "type": {
                  "type": "unionType",
                  "unionType": {
                    "subTypes": {
                      "unique": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "duplicate": {
                        "type": "objectType",
                        "objectType": {}
                      }
                    }
                  }
                },
                "required": true,
                "format": null,
                "example": "{\"type\":\"unique\"}",
                "children": [
                  {
                    "name": "unique",
                    "description": "Primary key values are unique within the dataset – no conflicts.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": null,
                    "children": []
                  },
                  {
                    "name": "duplicate",
                    "description": "Duplicate primary key values may exist within the dataset – resolution required.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": null,
                    "children": [
                      {
                        "name": "deletionColumn",
                        "description": "The name of the boolean column that indicates whether a row should be considered deleted. Based on the\n`resolutionStrategy`, if the final row selected for a given primary key has `true` in this column, that\nrow will be excluded from the results. Otherwise, it will be included.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "my_column",
                        "children": []
                      },
                      {
                        "name": "resolutionStrategy",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "latestWins": {
                                "type": "objectType",
                                "objectType": {}
                              }
                            }
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "",
                        "children": [
                          {
                            "name": "latestWins",
                            "description": "Picks the row with the highest value of a list of columns, compared in order.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "columns",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "string",
                                    "listItemType": {
                                      "type": "stringType",
                                      "stringType": {}
                                    }
                                  }
                                },
                                "required": false,
                                "format": null,
                                "example": "[\"colB\",\"colC\"]",
                                "children": []
                              }
                            ]
                          }
                        ]
                      }
                    ]
                  }
                ]
              }
            ]
          }
        ]
      },
      "example": "{\"parentFolderRid\":\"ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791\",\"viewName\":\"My Dataset\",\"backingDatasets\":[{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"stopPropagatingMarkingIds\":[\"18212f9a-0e63-4b79-96a0-aae04df23336\"],\"branch\":\"master\"}],\"branch\":\"master\",\"primaryKey\":{\"columns\":[\"order_id\"],\"resolution\":{\"type\":\"unique\"}}}"
    },
    "response": {
      "body": {
        "name": "View",
        "description": "The created View",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"parentFolderRid\":\"ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791\",\"viewName\":\"My Dataset\",\"backingDatasets\":[{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"stopPropagatingMarkingIds\":[\"18212f9a-0e63-4b79-96a0-aae04df23336\"],\"branch\":\"master\"}],\"branch\":\"master\",\"primaryKey\":{\"columns\":[\"order_id\"],\"resolution\":{\"type\":\"unique\"}}}",
        "children": [
          {
            "name": "viewName",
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
            "name": "datasetRid",
            "description": "The rid of the View.",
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
          },
          {
            "name": "branch",
            "description": "The branch name of the View. If not specified, defaults to `master` for most enrollments.",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": null,
            "example": "master",
            "children": []
          },
          {
            "name": "backingDatasets",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "ViewBackingDataset",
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
                "name": "ViewBackingDataset",
                "description": "One of the Datasets backing a View.",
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
                    "name": "branch",
                    "description": "The branch of the backing dataset. If not specified, defaults to the branch of the View.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "master",
                    "children": []
                  },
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
                  },
                  {
                    "name": "stopPropagatingMarkingIds",
                    "description": "Markings listed here will not be inherited from this backing dataset. The caller must have the DECLASSIFY \npermission on each marking listed here. If multiple backing datasets have the same marking applied,\nthe marking must be listed for each backing dataset or it will still be inherited.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "MarkingId",
                        "listItemType": {
                          "type": "stringType",
                          "stringType": {}
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "MarkingId",
                        "description": "The ID of a security marking.",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": null,
                        "children": []
                      }
                    ]
                  }
                ]
              }
            ]
          },
          {
            "name": "primaryKey",
            "description": "The primary key of the dataset. Primary keys are treated as guarantees provided by the creator of the\ndataset.\n",
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": false,
            "format": null,
            "example": "{\"columns\":[\"order_id\"],\"resolution\":{\"type\":\"unique\"}}",
            "children": [
              {
                "name": "columns",
                "description": "The columns that constitute the primary key. These columns must satisfy the following constraints:\n- The list of columns must be non-empty.\n- The list must not contain duplicate columns after applying column normalization.\n- Each referenced column must exist in the schema.\n- The type of each referenced column must be one of the following: `BYTE`, `SHORT`, `DECIMAL`, `INTEGER`,\n  `LONG`, `STRING`, `BOOLEAN`, `TIMESTAMP` or `DATE`.\n",
                "generalDescription": null,
                "type": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "string",
                    "listItemType": {
                      "type": "stringType",
                      "stringType": {}
                    }
                  }
                },
                "required": false,
                "format": null,
                "example": "[\"order_id\"]",
                "children": []
              },
              {
                "name": "resolution",
                "description": "The semantics of the primary key within the dataset. For example, the unique resolution means that every\nrow in the dataset has a distinct primary key. The value of this field represents a contract for writers\nof the dataset. Writers are responsible for maintaining any related invariants, and readers may make\noptimizations based on this. Violating the assumptions of the resolution can cause undefined behavior,\nfor example, having duplicate primary keys with the unique resolution.\n",
                "generalDescription": null,
                "type": {
                  "type": "unionType",
                  "unionType": {
                    "subTypes": {
                      "unique": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "duplicate": {
                        "type": "objectType",
                        "objectType": {}
                      }
                    }
                  }
                },
                "required": true,
                "format": null,
                "example": "{\"type\":\"unique\"}",
                "children": [
                  {
                    "name": "unique",
                    "description": "Primary key values are unique within the dataset – no conflicts.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": null,
                    "children": []
                  },
                  {
                    "name": "duplicate",
                    "description": "Duplicate primary key values may exist within the dataset – resolution required.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": null,
                    "children": [
                      {
                        "name": "deletionColumn",
                        "description": "The name of the boolean column that indicates whether a row should be considered deleted. Based on the\n`resolutionStrategy`, if the final row selected for a given primary key has `true` in this column, that\nrow will be excluded from the results. Otherwise, it will be included.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "my_column",
                        "children": []
                      },
                      {
                        "name": "resolutionStrategy",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "latestWins": {
                                "type": "objectType",
                                "objectType": {}
                              }
                            }
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "",
                        "children": [
                          {
                            "name": "latestWins",
                            "description": "Picks the row with the highest value of a list of columns, compared in order.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "columns",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "string",
                                    "listItemType": {
                                      "type": "stringType",
                                      "stringType": {}
                                    }
                                  }
                                },
                                "required": false,
                                "format": null,
                                "example": "[\"colB\",\"colC\"]",
                                "children": []
                              }
                            ]
                          }
                        ]
                      }
                    ]
                  }
                ]
              }
            ]
          }
        ]
      },
      "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"parentFolderRid\":\"ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791\",\"viewName\":\"My Dataset\",\"backingDatasets\":[{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"stopPropagatingMarkingIds\":[\"18212f9a-0e63-4b79-96a0-aae04df23336\"],\"branch\":\"master\"}],\"branch\":\"master\",\"primaryKey\":{\"columns\":[\"order_id\"],\"resolution\":{\"type\":\"unique\"}}}"
    },
    "errorResponses": [
      {
        "name": "CreateDatasetPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The provided token does not have permission to create a dataset in this folder.\n",
        "parameters": [
          "parentFolderRid",
          "name"
        ]
      },
      {
        "name": "ViewNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested View could not be found. Either the view does not exist, the branch is not valid or the\nclient token does not have access to it.\n",
        "parameters": [
          "viewDatasetRid",
          "branch"
        ]
      },
      {
        "name": "InvalidViewBackingDataset",
        "errorCode": "INVALID_ARGUMENT",
        "description": "Either you do not have access to one or more of the backing datasets or it does not exist.",
        "parameters": []
      },
      {
        "name": "ViewPrimaryKeyMustContainAtLeastOneColumn",
        "errorCode": "INVALID_ARGUMENT",
        "description": "No columns were provided as part of the primary key",
        "parameters": []
      },
      {
        "name": "ViewPrimaryKeyRequiresBackingDatasets",
        "errorCode": "INVALID_ARGUMENT",
        "description": "Cannot add a primary key to a View that does not have any backing datasets.",
        "parameters": []
      },
      {
        "name": "ViewDatasetCleanupFailed",
        "errorCode": "INTERNAL",
        "description": "Failed to delete dataset following View creation failure.",
        "parameters": [
          "viewDatasetRid"
        ]
      },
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
        "name": "InputBackingDatasetNotInOutputViewProject",
        "errorCode": "INVALID_ARGUMENT",
        "description": "One or more backing datasets do not live in the same project as the view. Add the missing datasets as\nproject resource references to the view's project using the Filesystem API, or move them into the view's\nproject, and then retry.\n",
        "parameters": [
          "viewProjectRid",
          "invalidBackingDatasets"
        ]
      },
      {
        "name": "InvalidViewPrimaryKeyColumnType",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The type of each referenced column in the primary key must be one of the following: BYTE, SHORT, DECIMAL,\nINTEGER, LONG, STRING, BOOLEAN, TIMESTAMP or DATE.\n",
        "parameters": [
          "primaryKeyColumns",
          "invalidColumns"
        ]
      },
      {
        "name": "InvalidViewPrimaryKeyDeletionColumn",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The deletion column must be a boolean.",
        "parameters": [
          "deletionColumn",
          "deletionColumnType"
        ]
      },
      {
        "name": "ViewPrimaryKeyDeletionColumnNotInDatasetSchema",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The deletion column is not present in the dataset.",
        "parameters": [
          "deletionColumn"
        ]
      },
      {
        "name": "NotAllColumnsInPrimaryKeyArePresent",
        "errorCode": "INVALID_ARGUMENT",
        "description": "Not all columns in the View's primary key are present in the dataset(s).",
        "parameters": [
          "primaryKeyColumns",
          "missingColumns"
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
        "name": "NotAuthorizedToDeclassifyMarkings",
        "errorCode": "PERMISSION_DENIED",
        "description": "The caller does not have DECLASSIFY permission on these markings or the markings do not exist.\n",
        "parameters": [
          "markingIds"
        ]
      },
      {
        "name": "CreateViewPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not create the View.",
        "parameters": []
      },
      {
        "name": "FolderNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Folder could not be found.",
        "parameters": [
          "folderRid"
        ]
      }
    ]
  }
}
```
