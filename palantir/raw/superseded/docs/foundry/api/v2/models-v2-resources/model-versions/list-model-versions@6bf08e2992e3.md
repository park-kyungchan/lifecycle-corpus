---
title: "List Model Versions"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/model-versions/list-model-versions/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Model Versions

`GET /api/v2/models/{modelRid}/versions`

Operation: `v2.listModelVersions`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Lists all Model Versions for a given Model.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listModelVersions",
    "path": "/api/v2/models/{modelRid}/versions",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nLists all Model Versions for a given Model.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.\n",
    "scopes": [
      {
        "name": "api:models-read"
      }
    ],
    "pathParameters": [
      {
        "name": "modelRid",
        "description": "The Resource Identifier (RID) of a Model.",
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
        "example": "ri.models.main.model.f351c142-0e4c-4b12-adc2-6e1539737ae9",
        "children": []
      }
    ],
    "queryParameters": [
      {
        "name": "branch",
        "description": "The branch to list versions from. Defaults to master on most enrollments.\n",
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
      },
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
    "request": null,
    "response": {
      "body": {
        "name": "ListModelVersionsResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"backingRepositories\":[\"ri.stemma.main.repository.a1b2c3d4-e5f6-7890-abcd-ef1234567890\"],\"condaRequirements\":[\"numpy==1.24.0\",\"pandas==2.0.0\"],\"linkedExperiment\":\"ri.models.main.experiment.abc123\",\"modelApi\":{\"inputs\":[{\"name\":\"input_df\",\"required\":true,\"type\":\"tabular\",\"columns\":[{\"name\":\"feature_1\",\"required\":true,\"dataType\":{\"type\":\"double\"}},{\"name\":\"feature_2\",\"required\":true,\"dataType\":{\"type\":\"integer\"}}],\"format\":\"PANDAS\"}],\"outputs\":[{\"name\":\"output_df\",\"required\":true,\"type\":\"tabular\",\"columns\":[{\"name\":\"prediction\",\"required\":true,\"dataType\":{\"type\":\"double\"}}],\"format\":\"SPARK\"}]},\"createdTime\":\"2003-05-06T12:34:56.789Z\",\"rid\":\"ri.models.main.model-version.adf94926-c3ac-41ea-beb2-4946699d08ee\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "ModelVersion",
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
                "name": "ModelVersion",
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
                    "description": "The Resource Identifier (RID) of a Model Version.",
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
                    "example": "ri.models.main.model-version.adf94926-c3ac-41ea-beb2-4946699d08ee",
                    "children": []
                  },
                  {
                    "name": "modelApi",
                    "description": "The Model API is a specification that describes the inputs and outputs of a machine learning model. It is used to define the interface for the model, including the types of data that can be passed to it and the types of data that it will return.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"inputs\":[{\"name\":\"input_df\",\"required\":true,\"type\":\"tabular\",\"columns\":[{\"name\":\"feature_1\",\"required\":true,\"dataType\":{\"type\":\"double\"}},{\"name\":\"feature_2\",\"required\":true,\"dataType\":{\"type\":\"integer\"}}],\"format\":\"PANDAS\"}],\"outputs\":[{\"name\":\"output_df\",\"required\":true,\"type\":\"tabular\",\"columns\":[{\"name\":\"prediction\",\"required\":true,\"dataType\":{\"type\":\"double\"}}],\"format\":\"SPARK\"}]}",
                    "children": [
                      {
                        "name": "inputs",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "ModelApiInput",
                            "listItemType": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "unsupported": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "parameter": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "tabular": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            }
                          }
                        },
                        "required": false,
                        "format": null,
                        "example": "",
                        "children": [
                          {
                            "name": "ModelApiInput",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "unsupported": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "parameter": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "tabular": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "unsupported",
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
                                    "name": "unsupportedType",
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
                                    "name": "params",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "mapType",
                                      "mapType": {
                                        "mapKeyAlias": "UnsupportedTypeParamKey",
                                        "mapKeyType": {
                                          "type": "stringType",
                                          "stringType": {}
                                        },
                                        "mapValueAlias": "UnsupportedTypeParamValue",
                                        "mapValueType": {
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
                                        "name": "UnsupportedTypeParamKey",
                                        "description": null,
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
                                        "name": "UnsupportedTypeParamValue",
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
                                  }
                                ]
                              },
                              {
                                "name": "parameter",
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
                                    "name": "description",
                                    "description": "Explains the purpose of this parameter input or output. Absent when no description is provided. Descriptions longer than 500 Unicode code points are dropped when the model version is created.\n",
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
                                    "name": "required",
                                    "description": "true by default; false if the input or output can be null or omitted",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "booleanType",
                                      "booleanType": {}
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
                                          "date": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "boolean": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "unsupported": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "string": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "array": {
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
                                          "any": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "map": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "long": {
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
                                        "name": "unsupported",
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
                                            "name": "unsupportedType",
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
                                            "name": "params",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "mapType",
                                              "mapType": {
                                                "mapKeyAlias": "UnsupportedTypeParamKey",
                                                "mapKeyType": {
                                                  "type": "stringType",
                                                  "stringType": {}
                                                },
                                                "mapValueAlias": "UnsupportedTypeParamValue",
                                                "mapValueType": {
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
                                                "name": "UnsupportedTypeParamKey",
                                                "description": null,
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
                                                "name": "UnsupportedTypeParamValue",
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
                                          }
                                        ]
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
                                            "name": "itemType",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "date": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "boolean": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "unsupported": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "string": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "array": {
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
                                                  "any": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "map": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "long": {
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
                                            "children": []
                                          }
                                        ]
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
                                        "name": "any",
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
                                            "name": "keyType",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "date": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "boolean": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "unsupported": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "string": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "array": {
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
                                                  "any": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "map": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "long": {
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
                                            "children": []
                                          },
                                          {
                                            "name": "valueType",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "date": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "boolean": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "unsupported": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "string": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "array": {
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
                                                  "any": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "map": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "long": {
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
                                            "children": []
                                          }
                                        ]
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
                              },
                              {
                                "name": "tabular",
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
                                    "name": "description",
                                    "description": "Explains the purpose of this tabular input or output. Absent when no description is provided. Descriptions longer than 500 Unicode code points are dropped when the model version is created.\n",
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
                                    "name": "required",
                                    "description": "true by default; false if the input or output can be null or omitted",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "booleanType",
                                      "booleanType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "columns",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "ModelApiColumn",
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
                                        "name": "ModelApiColumn",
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
                                            "example": "",
                                            "children": []
                                          },
                                          {
                                            "name": "description",
                                            "description": "Explains the meaning of the values in this column. Absent when no description is provided. Descriptions longer than 500 Unicode code points are dropped when the model version is created.\n",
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
                                            "name": "required",
                                            "description": "true by default; false if the column can be null or omitted",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "booleanType",
                                              "booleanType": {}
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
                                                  "date": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "boolean": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "unsupported": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "string": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "array": {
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
                                                  "any": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "map": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "long": {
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
                                                "name": "unsupported",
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
                                                    "name": "unsupportedType",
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
                                                    "name": "params",
                                                    "description": null,
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "mapType",
                                                      "mapType": {
                                                        "mapKeyAlias": "UnsupportedTypeParamKey",
                                                        "mapKeyType": {
                                                          "type": "stringType",
                                                          "stringType": {}
                                                        },
                                                        "mapValueAlias": "UnsupportedTypeParamValue",
                                                        "mapValueType": {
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
                                                        "name": "UnsupportedTypeParamKey",
                                                        "description": null,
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
                                                        "name": "UnsupportedTypeParamValue",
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
                                                  }
                                                ]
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
                                                    "name": "itemType",
                                                    "description": null,
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "unionType",
                                                      "unionType": {
                                                        "subTypes": {
                                                          "date": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "boolean": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "unsupported": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "string": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "array": {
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
                                                          "any": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "map": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "long": {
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
                                                    "children": []
                                                  }
                                                ]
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
                                                "name": "any",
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
                                                    "name": "keyType",
                                                    "description": null,
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "unionType",
                                                      "unionType": {
                                                        "subTypes": {
                                                          "date": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "boolean": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "unsupported": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "string": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "array": {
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
                                                          "any": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "map": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "long": {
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
                                                    "children": []
                                                  },
                                                  {
                                                    "name": "valueType",
                                                    "description": null,
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "unionType",
                                                      "unionType": {
                                                        "subTypes": {
                                                          "date": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "boolean": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "unsupported": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "string": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "array": {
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
                                                          "any": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "map": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "long": {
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
                                                    "children": []
                                                  }
                                                ]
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
                                  },
                                  {
                                    "name": "format",
                                    "description": "Dataframe format the model will receive or is expected to return for this input or output. PANDAS is the default.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "PANDAS",
                                          "SPARK"
                                        ]
                                      }
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "PANDAS",
                                    "children": []
                                  }
                                ]
                              }
                            ]
                          }
                        ]
                      },
                      {
                        "name": "outputs",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "ModelApiOutput",
                            "listItemType": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "unsupported": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "parameter": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "tabular": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            }
                          }
                        },
                        "required": false,
                        "format": null,
                        "example": "",
                        "children": [
                          {
                            "name": "ModelApiOutput",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "unsupported": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "parameter": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "tabular": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "unsupported",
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
                                    "name": "unsupportedType",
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
                                    "name": "params",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "mapType",
                                      "mapType": {
                                        "mapKeyAlias": "UnsupportedTypeParamKey",
                                        "mapKeyType": {
                                          "type": "stringType",
                                          "stringType": {}
                                        },
                                        "mapValueAlias": "UnsupportedTypeParamValue",
                                        "mapValueType": {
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
                                        "name": "UnsupportedTypeParamKey",
                                        "description": null,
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
                                        "name": "UnsupportedTypeParamValue",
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
                                  }
                                ]
                              },
                              {
                                "name": "parameter",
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
                                    "name": "description",
                                    "description": "Explains the purpose of this parameter input or output. Absent when no description is provided. Descriptions longer than 500 Unicode code points are dropped when the model version is created.\n",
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
                                    "name": "required",
                                    "description": "true by default; false if the input or output can be null or omitted",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "booleanType",
                                      "booleanType": {}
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
                                          "date": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "boolean": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "unsupported": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "string": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "array": {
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
                                          "any": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "map": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "long": {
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
                                        "name": "unsupported",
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
                                            "name": "unsupportedType",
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
                                            "name": "params",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "mapType",
                                              "mapType": {
                                                "mapKeyAlias": "UnsupportedTypeParamKey",
                                                "mapKeyType": {
                                                  "type": "stringType",
                                                  "stringType": {}
                                                },
                                                "mapValueAlias": "UnsupportedTypeParamValue",
                                                "mapValueType": {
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
                                                "name": "UnsupportedTypeParamKey",
                                                "description": null,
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
                                                "name": "UnsupportedTypeParamValue",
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
                                          }
                                        ]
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
                                            "name": "itemType",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "date": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "boolean": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "unsupported": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "string": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "array": {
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
                                                  "any": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "map": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "long": {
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
                                            "children": []
                                          }
                                        ]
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
                                        "name": "any",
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
                                            "name": "keyType",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "date": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "boolean": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "unsupported": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "string": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "array": {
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
                                                  "any": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "map": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "long": {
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
                                            "children": []
                                          },
                                          {
                                            "name": "valueType",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "date": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "boolean": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "unsupported": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "string": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "array": {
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
                                                  "any": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "map": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "long": {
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
                                            "children": []
                                          }
                                        ]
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
                              },
                              {
                                "name": "tabular",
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
                                    "name": "description",
                                    "description": "Explains the purpose of this tabular input or output. Absent when no description is provided. Descriptions longer than 500 Unicode code points are dropped when the model version is created.\n",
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
                                    "name": "required",
                                    "description": "true by default; false if the input or output can be null or omitted",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "booleanType",
                                      "booleanType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "columns",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "ModelApiColumn",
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
                                        "name": "ModelApiColumn",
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
                                            "example": "",
                                            "children": []
                                          },
                                          {
                                            "name": "description",
                                            "description": "Explains the meaning of the values in this column. Absent when no description is provided. Descriptions longer than 500 Unicode code points are dropped when the model version is created.\n",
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
                                            "name": "required",
                                            "description": "true by default; false if the column can be null or omitted",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "booleanType",
                                              "booleanType": {}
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
                                                  "date": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "boolean": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "unsupported": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "string": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "array": {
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
                                                  "any": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "map": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "long": {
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
                                                "name": "unsupported",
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
                                                    "name": "unsupportedType",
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
                                                    "name": "params",
                                                    "description": null,
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "mapType",
                                                      "mapType": {
                                                        "mapKeyAlias": "UnsupportedTypeParamKey",
                                                        "mapKeyType": {
                                                          "type": "stringType",
                                                          "stringType": {}
                                                        },
                                                        "mapValueAlias": "UnsupportedTypeParamValue",
                                                        "mapValueType": {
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
                                                        "name": "UnsupportedTypeParamKey",
                                                        "description": null,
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
                                                        "name": "UnsupportedTypeParamValue",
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
                                                  }
                                                ]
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
                                                    "name": "itemType",
                                                    "description": null,
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "unionType",
                                                      "unionType": {
                                                        "subTypes": {
                                                          "date": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "boolean": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "unsupported": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "string": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "array": {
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
                                                          "any": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "map": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "long": {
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
                                                    "children": []
                                                  }
                                                ]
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
                                                "name": "any",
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
                                                    "name": "keyType",
                                                    "description": null,
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "unionType",
                                                      "unionType": {
                                                        "subTypes": {
                                                          "date": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "boolean": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "unsupported": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "string": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "array": {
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
                                                          "any": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "map": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "long": {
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
                                                    "children": []
                                                  },
                                                  {
                                                    "name": "valueType",
                                                    "description": null,
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "unionType",
                                                      "unionType": {
                                                        "subTypes": {
                                                          "date": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "boolean": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "unsupported": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "string": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "array": {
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
                                                          "any": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "map": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "long": {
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
                                                    "children": []
                                                  }
                                                ]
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
                                  },
                                  {
                                    "name": "format",
                                    "description": "Dataframe format the model will receive or is expected to return for this input or output. PANDAS is the default.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "PANDAS",
                                          "SPARK"
                                        ]
                                      }
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "PANDAS",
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
                    "name": "condaRequirements",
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
                    "example": "[\"numpy==1.24.0\",\"pandas==2.0.0\"]",
                    "children": []
                  },
                  {
                    "name": "backingRepositories",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "rid",
                        "listItemType": {
                          "type": "stringType",
                          "stringType": {}
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "[\"ri.stemma.main.repository.a1b2c3d4-e5f6-7890-abcd-ef1234567890\"]",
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
                    "example": "2003-05-06T12:34:56.789Z",
                    "children": []
                  },
                  {
                    "name": "source",
                    "description": "The source from which this model version was created.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "importedContainerizedModel": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "external": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "codeWorkspace": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "modelStudio": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "codeRepository": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "sdk": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "promoted": {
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
                        "name": "importedContainerizedModel",
                        "description": "Model version imported from a containerized model.",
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
                        "name": "external",
                        "description": "Model version backed by an external model.",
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
                        "name": "codeWorkspace",
                        "description": "Model version created from a code workspace.",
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
                            "name": "codeWorkspaceRid",
                            "description": null,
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
                            "example": "",
                            "children": []
                          },
                          {
                            "name": "branch",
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
                          }
                        ]
                      },
                      {
                        "name": "modelStudio",
                        "description": "Model version created from Model Studio.",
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
                            "name": "modelStudioRid",
                            "description": null,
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
                            "example": "",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "codeRepository",
                        "description": "Model version created from a code repository.",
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
                            "name": "repositoryRid",
                            "description": null,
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
                            "example": "",
                            "children": []
                          },
                          {
                            "name": "branch",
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
                          }
                        ]
                      },
                      {
                        "name": "sdk",
                        "description": "Model version created via the SDK.",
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
                        "name": "promoted",
                        "description": "Model version promoted from another model version.",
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
                            "name": "previousModelRid",
                            "description": "The Resource Identifier (RID) of a Model.",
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
                            "example": "ri.models.main.model.f351c142-0e4c-4b12-adc2-6e1539737ae9",
                            "children": []
                          },
                          {
                            "name": "previousModelVersionRid",
                            "description": "The Resource Identifier (RID) of a Model Version.",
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
                            "example": "ri.models.main.model-version.adf94926-c3ac-41ea-beb2-4946699d08ee",
                            "children": []
                          }
                        ]
                      }
                    ]
                  },
                  {
                    "name": "linkedExperiment",
                    "description": "The Experiment linked to this Model Version, if one exists.",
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
                    "example": "ri.models.main.experiment.abc123",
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
      "example": "{\"data\":[{\"backingRepositories\":[\"ri.stemma.main.repository.a1b2c3d4-e5f6-7890-abcd-ef1234567890\"],\"condaRequirements\":[\"numpy==1.24.0\",\"pandas==2.0.0\"],\"linkedExperiment\":\"ri.models.main.experiment.abc123\",\"modelApi\":{\"inputs\":[{\"name\":\"input_df\",\"required\":true,\"type\":\"tabular\",\"columns\":[{\"name\":\"feature_1\",\"required\":true,\"dataType\":{\"type\":\"double\"}},{\"name\":\"feature_2\",\"required\":true,\"dataType\":{\"type\":\"integer\"}}],\"format\":\"PANDAS\"}],\"outputs\":[{\"name\":\"output_df\",\"required\":true,\"type\":\"tabular\",\"columns\":[{\"name\":\"prediction\",\"required\":true,\"dataType\":{\"type\":\"double\"}}],\"format\":\"SPARK\"}]},\"createdTime\":\"2003-05-06T12:34:56.789Z\",\"rid\":\"ri.models.main.model-version.adf94926-c3ac-41ea-beb2-4946699d08ee\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}"
    },
    "errorResponses": [
      {
        "name": "UnsupportedModelSource",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The Model Version has a source type that is not supported by the API. This can occur when the model was created through a legacy or internal workflow that is not exposed through the public API.\n",
        "parameters": []
      },
      {
        "name": "ModelNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Model could not be found.",
        "parameters": [
          "modelRid"
        ]
      }
    ]
  }
}
```
