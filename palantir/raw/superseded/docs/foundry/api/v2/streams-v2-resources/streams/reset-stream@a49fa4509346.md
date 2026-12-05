---
title: "Reset Stream"
source_url: "https://www.palantir.com/docs/foundry/api/v2/streams-v2-resources/streams/reset-stream/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Reset Stream

`POST /api/v2/streams/datasets/{datasetRid}/streams/{streamBranchName}/reset`

Operation: `v2.resetStream`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Reset the stream on the given dataset branch, clearing the existing records and allowing new configurations
to be applied.

To change the stream settings without clearing the records, update the stream settings in-platform.

This will create a new stream view (as seen by the change of the `viewRid` on the branch),
which will be the new stream view that will be written to for the branch.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:streams-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.resetStream",
    "path": "/api/v2/streams/datasets/{datasetRid}/streams/{streamBranchName}/reset",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nReset the stream on the given dataset branch, clearing the existing records and allowing new configurations\nto be applied.\n\nTo change the stream settings without clearing the records, update the stream settings in-platform.\n\nThis will create a new stream view (as seen by the change of the `viewRid` on the branch),\nwhich will be the new stream view that will be written to for the branch.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:streams-write`.\n",
    "scopes": [
      {
        "name": "api:streams-write"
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
      },
      {
        "name": "streamBranchName",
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
    "request": {
      "body": {
        "name": "ResetStreamRequest",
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
            "name": "schema",
            "description": "The Foundry schema to apply to the new stream. \n\nIf omitted, the schema of the existing stream on the branch will be used.\n",
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": false,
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
            "name": "partitionsCount",
            "description": "The number of partitions for the Foundry stream.\nGenerally, each partition can handle about 5 mb/s of data, so for higher volume streams, more partitions\nare recommended.\n\nIf omitted, the partitions count of the existing stream on the branch will be used.\n",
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
            "description": "A conceptual representation of the expected shape of the data for a stream. HIGH_THROUGHPUT and\nLOW_LATENCY are not compatible with each other. Defaults to LOW_LATENCY.\n\nIf omitted, the stream type of the existing stream on the branch will be used.\n",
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
            "description": "Whether or not compression is enabled for the stream.\n\nIf omitted, the compression setting of the existing stream on the branch will be used.\n",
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
      "example": "{\"schema\":{\"fields\":[{\"name\":\"timestamp\",\"schema\":{\"nullable\":false,\"dataType\":{\"type\":\"timestamp\"}}},{\"name\":\"value\",\"schema\":{\"nullable\":false,\"dataType\":{\"type\":\"string\"}}}],\"keyFieldNames\":[\"timestamp\"]},\"partitionsCount\":1,\"streamType\":\"LOW_LATENCY\",\"compressed\":false}"
    },
    "response": {
      "body": {
        "name": "Stream",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"schema\":{\"fields\":[{\"name\":\"timestamp\",\"schema\":{\"nullable\":false,\"dataType\":{\"type\":\"timestamp\"}}},{\"name\":\"value\",\"schema\":{\"nullable\":false,\"dataType\":{\"type\":\"string\"}}}],\"keyFieldNames\":[\"timestamp\"]},\"partitionsCount\":1,\"streamType\":\"LOW_LATENCY\",\"branchName\":\"master\",\"viewRid\":\"ri.foundry-streaming.main.view.ecd4f0f6-8526-4468-9eda-14939449ad79\",\"compressed\":false}",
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
            "name": "schema",
            "description": "The Foundry schema for this stream.",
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
            "name": "viewRid",
            "description": "The view that this stream corresponds to.\n",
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
            "example": "ri.foundry-streaming.main.view.ecd4f0f6-8526-4468-9eda-14939449ad79",
            "children": []
          },
          {
            "name": "partitionsCount",
            "description": "The number of partitions for the Foundry stream. Defaults to 1.\n\nGenerally, each partition can handle about 5 mb/s of data, so for higher volume streams, more partitions\nare recommended.\n",
            "generalDescription": null,
            "type": {
              "type": "integerType",
              "integerType": {}
            },
            "required": true,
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
            "required": true,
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
            "required": true,
            "format": null,
            "example": "false",
            "children": []
          }
        ]
      },
      "example": "{\"schema\":{\"fields\":[{\"name\":\"timestamp\",\"schema\":{\"nullable\":false,\"dataType\":{\"type\":\"timestamp\"}}},{\"name\":\"value\",\"schema\":{\"nullable\":false,\"dataType\":{\"type\":\"string\"}}}],\"keyFieldNames\":[\"timestamp\"]},\"partitionsCount\":1,\"streamType\":\"LOW_LATENCY\",\"branchName\":\"master\",\"viewRid\":\"ri.foundry-streaming.main.view.ecd4f0f6-8526-4468-9eda-14939449ad79\",\"compressed\":false}"
    },
    "errorResponses": [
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
        "name": "InvalidStreamNoSchema",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The requested stream exists but is invalid, as it does not have a schema.",
        "parameters": [
          "datasetRid",
          "branchName",
          "viewRid"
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
        "name": "ResetStreamPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not reset the Stream.",
        "parameters": [
          "datasetRid",
          "streamBranchName"
        ]
      },
      {
        "name": "StreamNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Stream could not be found.",
        "parameters": [
          "datasetRid",
          "streamBranchName"
        ]
      }
    ]
  }
}
```
