---
title: "Add Primary Key"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/views/add-primary-key/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Add Primary Key

`POST /api/v2/datasets/views/{viewDatasetRid}/addPrimaryKey`

Operation: `v2.addPrimaryKey`

Adds a primary key to a View that does not already have one. Primary keys are treated as 
guarantees provided by the creator of the dataset.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.addPrimaryKey",
    "path": "/api/v2/datasets/views/{viewDatasetRid}/addPrimaryKey",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Adds a primary key to a View that does not already have one. Primary keys are treated as \nguarantees provided by the creator of the dataset.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-write`.\n",
    "scopes": [
      {
        "name": "api:datasets-write"
      }
    ],
    "pathParameters": [
      {
        "name": "viewDatasetRid",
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
      }
    ],
    "queryParameters": [],
    "request": {
      "body": {
        "name": "AddPrimaryKeyRequest",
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
            "name": "branch",
            "description": "The name of a Branch.\n",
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
            "required": true,
            "format": null,
            "example": "{\"columns\":[\"colA\"],\"resolution\":{\"type\":\"duplicate\",\"deletionColumn\":\"deletionCol\",\"resolutionStrategy\":{\"type\":\"latestWins\",\"columns\":[\"colB\",\"colC\"]}}}",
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
      "example": "{\"branch\":\"master\",\"primaryKey\":{\"columns\":[\"colA\"],\"resolution\":{\"type\":\"duplicate\",\"deletionColumn\":\"deletionCol\",\"resolutionStrategy\":{\"type\":\"latestWins\",\"columns\":[\"colB\",\"colC\"]}}}}"
    },
    "response": {
      "body": {
        "name": "View",
        "description": null,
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
        "name": "ViewPrimaryKeyCannotBeModified",
        "errorCode": "CONFLICT",
        "description": "A primary key already exits.",
        "parameters": []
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
        "name": "InvalidViewPrimaryKeyColumnType",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The type of each referenced column in the primary key must be one of the following: BYTE, SHORT, DECIMAL,\nINTEGER, LONG, STRING, BOOLEAN, TIMESTAMP or DATE.\n",
        "parameters": [
          "primaryKeyColumns",
          "invalidColumns"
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
        "name": "ViewPrimaryKeyDeletionColumnNotInDatasetSchema",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The deletion column is not present in the dataset.",
        "parameters": [
          "deletionColumn"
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
        "name": "AddPrimaryKeyPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not addPrimaryKey the View.",
        "parameters": [
          "viewDatasetRid"
        ]
      }
    ]
  }
}
```
