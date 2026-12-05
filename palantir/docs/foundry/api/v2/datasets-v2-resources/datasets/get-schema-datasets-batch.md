---
title: "Get Schema Datasets Batch"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/datasets/get-schema-datasets-batch/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Schema Datasets Batch

`POST /api/v2/datasets/getSchemaBatch`

Operation: `v2.getSchemaDatasetsBatch`

Fetch schemas for multiple datasets in a single request. Datasets not found 
or inaccessible to the user will be omitted from the response.


The maximum batch size for this endpoint is 1000.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getSchemaDatasetsBatch",
    "path": "/api/v2/datasets/getSchemaBatch",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Fetch schemas for multiple datasets in a single request. Datasets not found \nor inaccessible to the user will be omitted from the response.\n\n\nThe maximum batch size for this endpoint is 1000.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-read`.\n",
    "scopes": [
      {
        "name": "api:datasets-read"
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
            "listItemAlias": "GetSchemaDatasetsBatchRequestElement",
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
            "name": "GetSchemaDatasetsBatchRequestElement",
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
                "name": "endTransactionRid",
                "description": "The Resource Identifier (RID) of the end Transaction. If a user does not provide a value, the RID of the latest committed transaction will be used.\n",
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
                "name": "versionId",
                "description": "The schema version that should be used. If none is provided, the latest version will be used.\n",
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
                "example": "0000000d-2acf-537c-a228-3a9fe3cdc523",
                "children": []
              },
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
              }
            ]
          }
        ]
      },
      "example": "[{\"endTransactionRid\":\"ri.foundry.main.transaction.0a0207cb-26b7-415b-bc80-66a3aa3933f4\",\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"versionId\":\"0000000d-2acf-537c-a228-3a9fe3cdc523\",\"branchName\":\"master\"}]"
    },
    "response": {
      "body": {
        "name": "GetSchemaDatasetsBatchResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":{\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\":{\"endTransactionRid\":\"ri.foundry.main.transaction.0a0207cb-26b7-415b-bc80-66a3aa3933f4\",\"schema\":{\"fieldSchemaList\":[{\"name\":\"id\",\"type\":\"LONG\",\"nullable\":false,\"customMetadata\":{\"description\":\"Primary key\"}},{\"name\":\"event_time\",\"type\":\"TIMESTAMP\",\"nullable\":false},{\"name\":\"price\",\"type\":\"DECIMAL\",\"precision\":10,\"scale\":2,\"nullable\":true},{\"name\":\"tags\",\"type\":\"ARRAY\",\"nullable\":true,\"arraySubtype\":{\"type\":\"STRING\",\"nullable\":false}},{\"name\":\"metrics\",\"type\":\"STRUCT\",\"nullable\":true,\"subSchemas\":[{\"name\":\"temperature\",\"type\":\"DOUBLE\",\"nullable\":true},{\"name\":\"humidity\",\"type\":\"DOUBLE\",\"nullable\":true}]}]},\"versionId\":\"0000000d-2acf-537c-a228-3a9fe3cdc523\",\"branchName\":\"master\"}}}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "DatasetRid",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "GetDatasetSchemaResponse",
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
                "name": "DatasetRid",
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
                "example": null,
                "children": []
              },
              {
                "name": "GetDatasetSchemaResponse",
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
              }
            ]
          }
        ]
      },
      "example": "{\"data\":{\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\":{\"endTransactionRid\":\"ri.foundry.main.transaction.0a0207cb-26b7-415b-bc80-66a3aa3933f4\",\"schema\":{\"fieldSchemaList\":[{\"name\":\"id\",\"type\":\"LONG\",\"nullable\":false,\"customMetadata\":{\"description\":\"Primary key\"}},{\"name\":\"event_time\",\"type\":\"TIMESTAMP\",\"nullable\":false},{\"name\":\"price\",\"type\":\"DECIMAL\",\"precision\":10,\"scale\":2,\"nullable\":true},{\"name\":\"tags\",\"type\":\"ARRAY\",\"nullable\":true,\"arraySubtype\":{\"type\":\"STRING\",\"nullable\":false}},{\"name\":\"metrics\",\"type\":\"STRUCT\",\"nullable\":true,\"subSchemas\":[{\"name\":\"temperature\",\"type\":\"DOUBLE\",\"nullable\":true},{\"name\":\"humidity\",\"type\":\"DOUBLE\",\"nullable\":true}]}]},\"versionId\":\"0000000d-2acf-537c-a228-3a9fe3cdc523\",\"branchName\":\"master\"}}}"
    },
    "errorResponses": []
  }
}
```
