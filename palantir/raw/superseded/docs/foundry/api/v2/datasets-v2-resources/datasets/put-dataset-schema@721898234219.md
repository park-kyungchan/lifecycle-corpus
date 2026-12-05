---
title: "Put Dataset Schema"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/datasets/put-dataset-schema/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Put Dataset Schema

`PUT /api/v2/datasets/{datasetRid}/putSchema`

Operation: `v2.putDatasetSchema`

Adds a schema on an existing dataset using a PUT request.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.putDatasetSchema",
    "path": "/api/v2/datasets/{datasetRid}/putSchema",
    "operationType": {
      "type": "put",
      "put": {}
    },
    "description": "Adds a schema on an existing dataset using a PUT request.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-write`.\n",
    "scopes": [
      {
        "name": "api:datasets-write"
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
    "request": {
      "body": {
        "name": "PutDatasetSchemaRequest",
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
            "name": "branchName",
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
            "name": "dataframeReader",
            "description": "The dataframe reader used for reading the dataset schema. Defaults to PARQUET.",
            "generalDescription": null,
            "type": {
              "type": "enumType",
              "enumType": {
                "items": [
                  "AVRO",
                  "CSV",
                  "PARQUET",
                  "DATASOURCE"
                ]
              }
            },
            "required": false,
            "format": null,
            "example": "PARQUET",
            "children": []
          },
          {
            "name": "endTransactionRid",
            "description": "The Resource Identifier (RID) of the end Transaction.\n",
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
            "example": "ri.foundry.main.transaction.0a0207cb-26b7-415b-bc80-66a3aa3933f4",
            "children": []
          },
          {
            "name": "schema",
            "description": "The schema that will be added.\n",
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": true,
            "format": null,
            "example": "{\"fieldSchemaList\":[{\"name\":\"id\",\"type\":\"LONG\",\"nullable\":false,\"customMetadata\":{\"description\":\"Primary key\"}},{\"name\":\"event_time\",\"type\":\"TIMESTAMP\",\"nullable\":false},{\"name\":\"price\",\"type\":\"DECIMAL\",\"precision\":10,\"scale\":2,\"nullable\":true},{\"name\":\"tags\",\"type\":\"ARRAY\",\"nullable\":true,\"arraySubtype\":{\"type\":\"STRING\",\"nullable\":false}},{\"name\":\"metrics\",\"type\":\"STRUCT\",\"nullable\":true,\"subSchemas\":[{\"name\":\"temperature\",\"type\":\"DOUBLE\",\"nullable\":true},{\"name\":\"humidity\",\"type\":\"DOUBLE\",\"nullable\":true}]}]}",
            "children": [
              {
                "name": "fieldSchemaList",
                "description": null,
                "generalDescription": null,
                "type": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "DatasetFieldSchema",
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
                    "name": "DatasetFieldSchema",
                    "description": "A field in a Foundry dataset.\n",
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
                        "name": "type",
                        "description": "The data type of a column in a dataset schema.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "ARRAY",
                              "BINARY",
                              "BOOLEAN",
                              "BYTE",
                              "DATE",
                              "DECIMAL",
                              "DOUBLE",
                              "FLOAT",
                              "INTEGER",
                              "LONG",
                              "MAP",
                              "SHORT",
                              "STRING",
                              "STRUCT",
                              "TIMESTAMP"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "ARRAY",
                        "children": []
                      },
                      {
                        "name": "name",
                        "description": "The name of a column. May be absent in nested schema objects.\n",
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
                        "name": "nullable",
                        "description": "Indicates whether values of this field may be null.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "booleanType",
                          "booleanType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "userDefinedTypeClass",
                        "description": "Canonical classname of the user-defined type for this field. This should be a subclass of Spark's `UserDefinedType`.\n",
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
                        "name": "customMetadata",
                        "description": "User-supplied custom metadata about the column, such as Foundry web archetypes, descriptions, etc.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "mapType",
                          "mapType": {
                            "mapKeyAlias": "string",
                            "mapKeyType": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "mapValueAlias": "any",
                            "mapValueType": {
                              "type": "anyType",
                              "anyType": {}
                            }
                          }
                        },
                        "required": false,
                        "format": null,
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "arraySubtype",
                        "description": "Only used when field type is array.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"type\":\"ARRAY\"}",
                        "children": []
                      },
                      {
                        "name": "precision",
                        "description": "Only used when field type is decimal.\n",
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
                        "name": "scale",
                        "description": "Only used when field type is decimal.\n",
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
                        "name": "mapKeyType",
                        "description": "Only used when field type is map.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"type\":\"ARRAY\"}",
                        "children": []
                      },
                      {
                        "name": "mapValueType",
                        "description": "Only used when field type is map.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"type\":\"ARRAY\"}",
                        "children": []
                      },
                      {
                        "name": "subSchemas",
                        "description": "Only used when field type is struct.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "DatasetFieldSchema",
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
                            "name": "DatasetFieldSchema",
                            "description": "A field in a Foundry dataset.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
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
              }
            ]
          }
        ]
      },
      "example": "{\"endTransactionRid\":\"ri.foundry.main.transaction.0a0207cb-26b7-415b-bc80-66a3aa3933f4\",\"schema\":{\"fieldSchemaList\":[{\"name\":\"id\",\"type\":\"LONG\",\"nullable\":false,\"customMetadata\":{\"description\":\"Primary key\"}},{\"name\":\"event_time\",\"type\":\"TIMESTAMP\",\"nullable\":false},{\"name\":\"price\",\"type\":\"DECIMAL\",\"precision\":10,\"scale\":2,\"nullable\":true},{\"name\":\"tags\",\"type\":\"ARRAY\",\"nullable\":true,\"arraySubtype\":{\"type\":\"STRING\",\"nullable\":false}},{\"name\":\"metrics\",\"type\":\"STRUCT\",\"nullable\":true,\"subSchemas\":[{\"name\":\"temperature\",\"type\":\"DOUBLE\",\"nullable\":true},{\"name\":\"humidity\",\"type\":\"DOUBLE\",\"nullable\":true}]}]},\"dataframeReader\":\"PARQUET\",\"branchName\":\"master\"}"
    },
    "response": {
      "body": {
        "name": "GetDatasetSchemaResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"endTransactionRid\":\"ri.foundry.main.transaction.0a0207cb-26b7-415b-bc80-66a3aa3933f4\",\"schema\":{\"fieldSchemaList\":[{\"name\":\"id\",\"type\":\"LONG\",\"nullable\":false,\"customMetadata\":{\"description\":\"Primary key\"}},{\"name\":\"event_time\",\"type\":\"TIMESTAMP\",\"nullable\":false},{\"name\":\"price\",\"type\":\"DECIMAL\",\"precision\":10,\"scale\":2,\"nullable\":true},{\"name\":\"tags\",\"type\":\"ARRAY\",\"nullable\":true,\"arraySubtype\":{\"type\":\"STRING\",\"nullable\":false}},{\"name\":\"metrics\",\"type\":\"STRUCT\",\"nullable\":true,\"subSchemas\":[{\"name\":\"temperature\",\"type\":\"DOUBLE\",\"nullable\":true},{\"name\":\"humidity\",\"type\":\"DOUBLE\",\"nullable\":true}]}]},\"versionId\":\"0000000d-2acf-537c-a228-3a9fe3cdc523\",\"branchName\":\"master\"}",
        "children": [
          {
            "name": "branchName",
            "description": "The name of a Branch.\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "master",
            "children": []
          },
          {
            "name": "endTransactionRid",
            "description": "The Resource Identifier (RID) of a Transaction.\n",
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
            "example": "ri.foundry.main.transaction.0a0207cb-26b7-415b-bc80-66a3aa3933f4",
            "children": []
          },
          {
            "name": "schema",
            "description": "The schema for a Foundry dataset. Files uploaded to this dataset must match this schema.\n",
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": true,
            "format": null,
            "example": "{\"fieldSchemaList\":[{\"name\":\"id\",\"type\":\"LONG\",\"nullable\":false,\"customMetadata\":{\"description\":\"Primary key\"}},{\"name\":\"event_time\",\"type\":\"TIMESTAMP\",\"nullable\":false},{\"name\":\"price\",\"type\":\"DECIMAL\",\"precision\":10,\"scale\":2,\"nullable\":true},{\"name\":\"tags\",\"type\":\"ARRAY\",\"nullable\":true,\"arraySubtype\":{\"type\":\"STRING\",\"nullable\":false}},{\"name\":\"metrics\",\"type\":\"STRUCT\",\"nullable\":true,\"subSchemas\":[{\"name\":\"temperature\",\"type\":\"DOUBLE\",\"nullable\":true},{\"name\":\"humidity\",\"type\":\"DOUBLE\",\"nullable\":true}]}]}",
            "children": [
              {
                "name": "fieldSchemaList",
                "description": null,
                "generalDescription": null,
                "type": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "DatasetFieldSchema",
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
                    "name": "DatasetFieldSchema",
                    "description": "A field in a Foundry dataset.\n",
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
                        "name": "type",
                        "description": "The data type of a column in a dataset schema.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "ARRAY",
                              "BINARY",
                              "BOOLEAN",
                              "BYTE",
                              "DATE",
                              "DECIMAL",
                              "DOUBLE",
                              "FLOAT",
                              "INTEGER",
                              "LONG",
                              "MAP",
                              "SHORT",
                              "STRING",
                              "STRUCT",
                              "TIMESTAMP"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "ARRAY",
                        "children": []
                      },
                      {
                        "name": "name",
                        "description": "The name of a column. May be absent in nested schema objects.\n",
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
                        "name": "nullable",
                        "description": "Indicates whether values of this field may be null.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "booleanType",
                          "booleanType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "userDefinedTypeClass",
                        "description": "Canonical classname of the user-defined type for this field. This should be a subclass of Spark's `UserDefinedType`.\n",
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
                        "name": "customMetadata",
                        "description": "User-supplied custom metadata about the column, such as Foundry web archetypes, descriptions, etc.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "mapType",
                          "mapType": {
                            "mapKeyAlias": "string",
                            "mapKeyType": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "mapValueAlias": "any",
                            "mapValueType": {
                              "type": "anyType",
                              "anyType": {}
                            }
                          }
                        },
                        "required": false,
                        "format": null,
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "arraySubtype",
                        "description": "Only used when field type is array.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"type\":\"ARRAY\"}",
                        "children": []
                      },
                      {
                        "name": "precision",
                        "description": "Only used when field type is decimal.\n",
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
                        "name": "scale",
                        "description": "Only used when field type is decimal.\n",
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
                        "name": "mapKeyType",
                        "description": "Only used when field type is map.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"type\":\"ARRAY\"}",
                        "children": []
                      },
                      {
                        "name": "mapValueType",
                        "description": "Only used when field type is map.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"type\":\"ARRAY\"}",
                        "children": []
                      },
                      {
                        "name": "subSchemas",
                        "description": "Only used when field type is struct.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "DatasetFieldSchema",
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
                            "name": "DatasetFieldSchema",
                            "description": "A field in a Foundry dataset.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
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
              }
            ]
          },
          {
            "name": "versionId",
            "description": "The version identifier of a dataset schema.\n",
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
            "example": "0000000d-2acf-537c-a228-3a9fe3cdc523",
            "children": []
          }
        ]
      },
      "example": "{\"endTransactionRid\":\"ri.foundry.main.transaction.0a0207cb-26b7-415b-bc80-66a3aa3933f4\",\"schema\":{\"fieldSchemaList\":[{\"name\":\"id\",\"type\":\"LONG\",\"nullable\":false,\"customMetadata\":{\"description\":\"Primary key\"}},{\"name\":\"event_time\",\"type\":\"TIMESTAMP\",\"nullable\":false},{\"name\":\"price\",\"type\":\"DECIMAL\",\"precision\":10,\"scale\":2,\"nullable\":true},{\"name\":\"tags\",\"type\":\"ARRAY\",\"nullable\":true,\"arraySubtype\":{\"type\":\"STRING\",\"nullable\":false}},{\"name\":\"metrics\",\"type\":\"STRUCT\",\"nullable\":true,\"subSchemas\":[{\"name\":\"temperature\",\"type\":\"DOUBLE\",\"nullable\":true},{\"name\":\"humidity\",\"type\":\"DOUBLE\",\"nullable\":true}]}]},\"versionId\":\"0000000d-2acf-537c-a228-3a9fe3cdc523\",\"branchName\":\"master\"}"
    },
    "errorResponses": [
      {
        "name": "BranchNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested branch could not be found, or the client token does not have access to it.\n",
        "parameters": [
          "datasetRid",
          "branchName"
        ]
      },
      {
        "name": "DatasetNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested dataset could not be found, or the client token does not have access to it.\n",
        "parameters": [
          "datasetRid"
        ]
      },
      {
        "name": "InvalidSchema",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The schema failed validations",
        "parameters": [
          "errorType",
          "message"
        ]
      },
      {
        "name": "DatasetViewNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested dataset view could not be found. A dataset view represents the effective file contents of a dataset\nfor a branch at a point in time, calculated from transactions (SNAPSHOT, APPEND, UPDATE, DELETE). The view may not\nexist if the dataset has no transactions, contains no files, the branch is not valid, or the client token does not have access to it.\n",
        "parameters": [
          "datasetRid",
          "branch"
        ]
      },
      {
        "name": "PutDatasetSchemaPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not putSchema the Dataset.",
        "parameters": [
          "datasetRid"
        ]
      }
    ]
  }
}
```
