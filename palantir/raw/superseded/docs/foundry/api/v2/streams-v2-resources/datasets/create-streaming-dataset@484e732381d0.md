---
title: "Create Streaming Dataset"
source_url: "https://www.palantir.com/docs/foundry/api/v2/streams-v2-resources/datasets/create-streaming-dataset/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Streaming Dataset

`POST /api/v2/streams/datasets/create`

Operation: `v2.createStreamingDataset`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Creates a streaming dataset with a stream on the specified branch, or if no branch is specified, on the
default branch ('master' for most enrollments). For more information on streaming datasets, refer to the
[streams](/docs/foundry/data-integration/streams/) user documentation.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:streams-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.createStreamingDataset",
    "path": "/api/v2/streams/datasets/create",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nCreates a streaming dataset with a stream on the specified branch, or if no branch is specified, on the\ndefault branch ('master' for most enrollments). For more information on streaming datasets, refer to the\n[streams](/docs/foundry/data-integration/streams/) user documentation.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:streams-write`.\n",
    "scopes": [
      {
        "name": "api:streams-write"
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
        "name": "CreateStreamingDatasetRequest",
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
          },
          {
            "name": "schema",
            "description": "The Foundry schema to apply to the new stream.\n",
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": true,
            "format": null,
            "example": "{\"fields\":[{\"name\":\"timestamp\",\"schema\":{\"nullable\":false,\"dataType\":{\"type\":\"timestamp\"}}},{\"name\":\"value\",\"schema\":{\"nullable\":false,\"dataType\":{\"type\":\"string\"}}}],\"keyFieldNames\":[\"timestamp\"]}",
            "children": [
              {
                "name": "fields",
                "description": null,
                "generalDescription": null,
                "type": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "Field",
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
                    "name": "Field",
                    "description": "A field in a Foundry schema. For more information on supported data types, see the\n[supported field types](/docs/foundry/data-integration/datasets/#supported-field-types) user documentation.\n",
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
                        "description": null,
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
                        "name": "schema",
                        "description": "The specification of the type of a Foundry schema field.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "",
                        "children": [
                          {
                            "name": "nullable",
                            "description": null,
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
                            "name": "customMetadata",
                            "description": null,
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
                            "name": "dataType",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "struct": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "date": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "string": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "byte": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "double": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "integer": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "float": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "long": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "boolean": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "array": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "binary": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "short": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "decimal": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "map": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "timestamp": {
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
                                "name": "struct",
                                "description": null,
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
                                    "name": "subFields",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "Field",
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
                                        "name": "Field",
                                        "description": "A field in a Foundry schema. For more information on supported data types, see the\n[supported field types](/docs/foundry/data-integration/datasets/#supported-field-types) user documentation.\n",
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
                              },
                              {
                                "name": "date",
                                "description": null,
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
                                "name": "string",
                                "description": null,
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
                                "name": "byte",
                                "description": null,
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
                                "name": "double",
                                "description": null,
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
                                "name": "integer",
                                "description": null,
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
                                "name": "float",
                                "description": null,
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
                                "name": "long",
                                "description": null,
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
                                "name": "boolean",
                                "description": null,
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
                                "name": "array",
                                "description": null,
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
                                    "name": "itemsSchema",
                                    "description": "The specification of the type of a Foundry schema field.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "binary",
                                "description": "Binary data represented as a base64-encoded string.",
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
                                "name": "short",
                                "description": null,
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
                                "name": "decimal",
                                "description": null,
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
                                    "name": "precision",
                                    "description": "The total number of digits of the Decimal type. The maximum value is 38.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "integerType",
                                      "integerType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "38",
                                    "children": []
                                  },
                                  {
                                    "name": "scale",
                                    "description": "The number of digits to the right of the decimal point. The maximum value is 38.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "integerType",
                                      "integerType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "18",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "map",
                                "description": null,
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
                                    "name": "keySchema",
                                    "description": "The specification of the type of a Foundry schema field.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "valueSchema",
                                    "description": "The specification of the type of a Foundry schema field.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "timestamp",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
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
                "name": "keyFieldNames",
                "description": "The names of the fields to be used as keys for partitioning records. These key fields are used to group\nall records with the same key into the same partition, to guarantee processing order of grouped records. These\nkeys are not meant to uniquely identify records, and do not by themselves deduplicate records. To deduplicate\nrecords, provide a change data capture configuration for the schema.\n\nKey fields can only be of the following types:\n- Boolean\n- Byte\n- Date\n- Decimal\n- Integer\n- Long\n- Short\n- String\n- Timestamp\n\nFor additional information on keys for Foundry streams, see the\n[streaming keys](/docs/foundry/building-pipelines/streaming-keys/) user documentation.\n",
                "generalDescription": null,
                "type": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "FieldName",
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
                    "name": "FieldName",
                    "description": null,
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
              },
              {
                "name": "changeDataCapture",
                "description": "Configuration for utilizing the stream as a change data capture (CDC) dataset. To configure CDC on a stream, at\nleast one key needs to be provided.\n\nFor more information on CDC in\nFoundry, see the [Change Data Capture](/docs/foundry/data-integration/change-data-capture/) user documentation.\n",
                "generalDescription": null,
                "type": {
                  "type": "unionType",
                  "unionType": {
                    "subTypes": {
                      "fullRow": {
                        "type": "objectType",
                        "objectType": {}
                      }
                    }
                  }
                },
                "required": false,
                "format": null,
                "example": "",
                "children": [
                  {
                    "name": "fullRow",
                    "description": "Configuration for change data capture which resolves the latest state of the dataset based on new full rows\nbeing pushed to the stream. For example, if a value for a row is updated, it is only sufficient to publish\nthe entire new state of that row to the stream.\n",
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
                        "name": "deletionFieldName",
                        "description": "The name of a boolean field in the schema that indicates whether or not a row has been deleted.\n",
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
                        "name": "orderingFieldName",
                        "description": "The name of an ordering field that determines the newest state for a row in the dataset. \n\nThe ordering field can only be of the following types:\n- Byte\n- Date\n- Decimal\n- Integer\n- Long\n- Short\n- String\n- Timestamp\n",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "",
                        "children": []
                      }
                    ]
                  }
                ]
              }
            ]
          },
          {
            "name": "branchName",
            "description": "The branch to create the initial stream on. If not specified, the default branch will be used\n('master' for most enrollments).\n",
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
            "name": "partitionsCount",
            "description": "The number of partitions for the Foundry stream.\n\nGenerally, each partition can handle about 5 mb/s of data, so for higher volume streams, more partitions\nare recommended.\n\nIf not specified, 1 partition is used.\n\nThis value cannot be changed later.\n",
            "generalDescription": null,
            "type": {
              "type": "integerType",
              "integerType": {}
            },
            "required": false,
            "format": null,
            "example": "1",
            "children": []
          },
          {
            "name": "streamType",
            "description": "A conceptual representation of the expected shape of the data for a stream. HIGH_THROUGHPUT and\nLOW_LATENCY are not compatible with each other. Defaults to LOW_LATENCY.\n",
            "generalDescription": null,
            "type": {
              "type": "enumType",
              "enumType": {
                "items": [
                  "LOW_LATENCY",
                  "HIGH_THROUGHPUT"
                ]
              }
            },
            "required": false,
            "format": null,
            "example": "LOW_LATENCY",
            "children": []
          },
          {
            "name": "compressed",
            "description": "Whether or not compression is enabled for the stream. Defaults to false.\n",
            "generalDescription": null,
            "type": {
              "type": "booleanType",
              "booleanType": {}
            },
            "required": false,
            "format": null,
            "example": "false",
            "children": []
          }
        ]
      },
      "example": "{\"parentFolderRid\":\"ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791\",\"schema\":{\"fields\":[{\"name\":\"timestamp\",\"schema\":{\"nullable\":false,\"dataType\":{\"type\":\"timestamp\"}}},{\"name\":\"value\",\"schema\":{\"nullable\":false,\"dataType\":{\"type\":\"string\"}}}],\"keyFieldNames\":[\"timestamp\"]},\"partitionsCount\":1,\"streamType\":\"LOW_LATENCY\",\"name\":\"My Dataset\",\"branchName\":\"master\",\"compressed\":false}"
    },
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
        "name": "InvalidSchema",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The schema failed validations",
        "parameters": [
          "errorType",
          "message"
        ]
      },
      {
        "name": "InvalidFieldSchema",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The field schema failed validations",
        "parameters": [
          "fieldName",
          "message"
        ]
      },
      {
        "name": "CannotCreateStreamingDatasetInUserFolder",
        "errorCode": "INVALID_ARGUMENT",
        "description": "Cannot create a streaming dataset in a user folder.",
        "parameters": [
          "parentFolderRid"
        ]
      },
      {
        "name": "InvalidStreamType",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The stream type is invalid.",
        "parameters": [
          "streamType"
        ]
      },
      {
        "name": "CreateStreamingDatasetPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not create the Dataset.",
        "parameters": []
      }
    ]
  }
}
```
