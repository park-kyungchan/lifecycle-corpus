---
title: "Create Model Studio Config Version"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/model-studio-config-versions/create-model-studio-config-version/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Model Studio Config Version

`POST /api/v2/models/modelStudios/{modelStudioRid}/configVersions`

Operation: `v2.createModelStudioConfigVersion`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Creates a new Model Studio configuration version.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.createModelStudioConfigVersion",
    "path": "/api/v2/models/modelStudios/{modelStudioRid}/configVersions",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nCreates a new Model Studio configuration version.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-write`.\n",
    "scopes": [
      {
        "name": "api:models-write"
      }
    ],
    "pathParameters": [
      {
        "name": "modelStudioRid",
        "description": "The Resource Identifier (RID) of a Model Studio.",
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
        "example": "ri.models.main.model-studio.a1b2c3d4-e5f6-7890-abcd-ef1234567890",
        "children": []
      }
    ],
    "queryParameters": [
      {
        "name": "branch",
        "description": "The Foundry branch to create the configuration version on, specified as either its RID or dataset branch identifier.\nThe value must identify a global branch. Non-global branch names, including `main` and `master`,\nare rejected with `FoundryBranchNotFound`.\nIf omitted, creates the configuration version on the default branch.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": false,
        "format": null,
        "example": "ri.branch..branch.d827184f-ee0e-4351-8b70-efbe51e07252",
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
    "request": {
      "body": {
        "name": "CreateModelStudioConfigVersionRequest",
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
            "description": "Human readable name of the configuration version and experiment.",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "Initial configuration",
            "children": []
          },
          {
            "name": "resources",
            "description": "The compute resources allocated for training runs.",
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": true,
            "format": null,
            "example": "{\"memory\":\"4G\",\"cpu\":\"2\"}",
            "children": [
              {
                "name": "memory",
                "description": "Memory allocation (e.g., \"4G\").",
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
                "name": "cpu",
                "description": "CPU allocation (e.g., \"2\").",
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
                "name": "gpu",
                "description": "GPU allocation (must be available in the project's resource queue).",
                "generalDescription": null,
                "type": {
                  "type": "enumType",
                  "enumType": {
                    "items": [
                      "A100",
                      "A10G",
                      "A16",
                      "B200",
                      "B300",
                      "H100",
                      "H200",
                      "L4",
                      "L40S",
                      "T4",
                      "V100"
                    ]
                  }
                },
                "required": false,
                "format": null,
                "example": "A100",
                "children": []
              },
              {
                "name": "gpuCount",
                "description": "Number of GPUs to allocate. Requires gpu. Defaults to 1 when gpu is provided.\n",
                "generalDescription": null,
                "type": {
                  "type": "integerType",
                  "integerType": {}
                },
                "required": false,
                "format": null,
                "example": "",
                "children": []
              }
            ]
          },
          {
            "name": "changelog",
            "description": "Changelog describing changes in this version.",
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
            "name": "workerConfig",
            "description": "The worker configuration including inputs, outputs, and custom settings.",
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": true,
            "format": null,
            "example": "{\"outputs\":{\"model\":{\"type\":\"model\",\"modelRid\":\"ri.models.main.model.a1b2c3d4-e5f6-7890-abcd-ef1234567890\"}},\"inputs\":{\"input_df\":{\"type\":\"dataset\",\"rid\":\"ri.foundry.main.dataset.a1b2c3d4-e5f6-7890-abcd-ef1234567890\",\"columnMapping\":{\"target_column\":[\"target\"]},\"ignoreColumns\":[],\"selectColumns\":[]}}}",
            "children": [
              {
                "name": "customConfig",
                "description": "Custom configuration matching the trainer's JSON schema.",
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
                "name": "inputs",
                "description": "Input configurations keyed by alias.",
                "generalDescription": null,
                "type": {
                  "type": "mapType",
                  "mapType": {
                    "mapKeyAlias": "InputAlias",
                    "mapKeyType": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "mapValueAlias": "ModelStudioInput",
                    "mapValueType": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "dataset": {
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
                    "name": "InputAlias",
                    "description": "A string alias used to identify inputs in a Model Studio configuration.",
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
                    "name": "ModelStudioInput",
                    "description": "Input specification for a Model Studio configuration.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "dataset": {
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
                        "name": "dataset",
                        "description": "Dataset input configuration.",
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
                            "name": "rid",
                            "description": "The RID of the input dataset.",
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
                            "name": "columnMapping",
                            "description": "Mapping of column type spec IDs to column names.",
                            "generalDescription": null,
                            "type": {
                              "type": "mapType",
                              "mapType": {
                                "mapKeyAlias": "ColumnTypeSpecId",
                                "mapKeyType": {
                                  "type": "stringType",
                                  "stringType": {}
                                },
                                "mapValueAlias": "array",
                                "mapValueType": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "ColumnName",
                                    "listItemType": {
                                      "type": "stringType",
                                      "stringType": {}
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
                                "name": "ColumnTypeSpecId",
                                "description": "An identifier for a column type specification.",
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
                                "name": "array",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "ColumnName",
                                    "listItemType": {
                                      "type": "stringType",
                                      "stringType": {}
                                    }
                                  }
                                },
                                "required": true,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "ColumnName",
                                    "description": "The name of a column in a dataset.",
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
                            "name": "ignoreColumns",
                            "description": "Columns to ignore from the dataset.",
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "ColumnName",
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
                                "name": "ColumnName",
                                "description": "The name of a column in a dataset.",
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
                            "name": "selectColumns",
                            "description": "Columns to select from the dataset. If empty, all columns not in ignoreColumns will be used.",
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "ColumnName",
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
                                "name": "ColumnName",
                                "description": "The name of a column in a dataset.",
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
                  }
                ]
              },
              {
                "name": "outputs",
                "description": "Output configurations keyed by alias.",
                "generalDescription": null,
                "type": {
                  "type": "mapType",
                  "mapType": {
                    "mapKeyAlias": "OutputAlias",
                    "mapKeyType": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "mapValueAlias": "ModelStudioOutput",
                    "mapValueType": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "model": {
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
                    "name": "OutputAlias",
                    "description": "A string alias used to identify outputs in a Model Studio configuration.",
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
                    "name": "ModelStudioOutput",
                    "description": "Output specification for a Model Studio configuration.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "model": {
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
                        "name": "model",
                        "description": "Model output configuration.",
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
                            "name": "modelRid",
                            "description": "The RID of the output model.",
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
                        ]
                      }
                    ]
                  }
                ]
              }
            ]
          },
          {
            "name": "trainerId",
            "description": "The identifier of the trainer to use for this configuration.",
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
            "example": "ri.models..trainer.autogluon_tabular_regression",
            "children": []
          }
        ]
      },
      "example": "{\"name\":\"Initial configuration\",\"resources\":{\"memory\":\"4G\",\"cpu\":\"2\"},\"workerConfig\":{\"outputs\":{\"model\":{\"type\":\"model\",\"modelRid\":\"ri.models.main.model.a1b2c3d4-e5f6-7890-abcd-ef1234567890\"}},\"inputs\":{\"input_df\":{\"type\":\"dataset\",\"rid\":\"ri.foundry.main.dataset.a1b2c3d4-e5f6-7890-abcd-ef1234567890\",\"columnMapping\":{\"target_column\":[\"target\"]},\"ignoreColumns\":[],\"selectColumns\":[]}}},\"trainerId\":\"ri.models..trainer.autogluon_tabular_regression\"}"
    },
    "response": {
      "body": {
        "name": "ModelStudioConfigVersion",
        "description": "The created ModelStudioConfigVersion",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"trainer\":{\"trainerId\":\"ri.models..trainer.autogluon_tabular_regression\",\"version\":\"0.388.0\"},\"name\":\"Initial configuration\",\"resources\":{\"memory\":\"4G\",\"cpu\":\"2\"},\"createdTime\":\"2003-05-06T12:34:56.789Z\",\"version\":1,\"workerConfig\":{\"outputs\":{\"model\":{\"type\":\"model\",\"modelRid\":\"ri.models.main.model.a1b2c3d4-e5f6-7890-abcd-ef1234567890\"}},\"inputs\":{\"input_df\":{\"type\":\"dataset\",\"rid\":\"ri.foundry.main.dataset.a1b2c3d4-e5f6-7890-abcd-ef1234567890\",\"columnMapping\":{\"target_column\":[\"target\"]},\"ignoreColumns\":[],\"selectColumns\":[]}}},\"trainerId\":\"ri.models..trainer.autogluon_tabular_regression\"}",
        "children": [
          {
            "name": "name",
            "description": "Human readable name of the configuration version and experiment.",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "Initial configuration",
            "children": []
          },
          {
            "name": "version",
            "description": "The version number of this configuration.",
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
            "name": "trainerId",
            "description": "The identifier of the trainer to use for this configuration.",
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
            "example": "ri.models..trainer.autogluon_tabular_regression",
            "children": []
          },
          {
            "name": "trainer",
            "description": "The trainer and version used for this configuration.",
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": true,
            "format": null,
            "example": "{\"trainerId\":\"ri.models..trainer.autogluon_tabular_regression\",\"version\":\"0.388.0\"}",
            "children": [
              {
                "name": "trainerId",
                "description": "The Resource Identifier (RID) of a trainer.",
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
                "example": "ri.models..trainer.autogluon_tabular_regression",
                "children": []
              },
              {
                "name": "version",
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
            "name": "workerConfig",
            "description": "The worker configuration including inputs, outputs, and custom settings.",
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": true,
            "format": null,
            "example": "{\"outputs\":{\"model\":{\"type\":\"model\",\"modelRid\":\"ri.models.main.model.a1b2c3d4-e5f6-7890-abcd-ef1234567890\"}},\"inputs\":{\"input_df\":{\"type\":\"dataset\",\"rid\":\"ri.foundry.main.dataset.a1b2c3d4-e5f6-7890-abcd-ef1234567890\",\"columnMapping\":{\"target_column\":[\"target\"]},\"ignoreColumns\":[],\"selectColumns\":[]}}}",
            "children": [
              {
                "name": "customConfig",
                "description": "Custom configuration matching the trainer's JSON schema.",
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
                "name": "inputs",
                "description": "Input configurations keyed by alias.",
                "generalDescription": null,
                "type": {
                  "type": "mapType",
                  "mapType": {
                    "mapKeyAlias": "InputAlias",
                    "mapKeyType": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "mapValueAlias": "ModelStudioInput",
                    "mapValueType": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "dataset": {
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
                    "name": "InputAlias",
                    "description": "A string alias used to identify inputs in a Model Studio configuration.",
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
                    "name": "ModelStudioInput",
                    "description": "Input specification for a Model Studio configuration.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "dataset": {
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
                        "name": "dataset",
                        "description": "Dataset input configuration.",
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
                            "name": "rid",
                            "description": "The RID of the input dataset.",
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
                            "name": "columnMapping",
                            "description": "Mapping of column type spec IDs to column names.",
                            "generalDescription": null,
                            "type": {
                              "type": "mapType",
                              "mapType": {
                                "mapKeyAlias": "ColumnTypeSpecId",
                                "mapKeyType": {
                                  "type": "stringType",
                                  "stringType": {}
                                },
                                "mapValueAlias": "array",
                                "mapValueType": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "ColumnName",
                                    "listItemType": {
                                      "type": "stringType",
                                      "stringType": {}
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
                                "name": "ColumnTypeSpecId",
                                "description": "An identifier for a column type specification.",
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
                                "name": "array",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "ColumnName",
                                    "listItemType": {
                                      "type": "stringType",
                                      "stringType": {}
                                    }
                                  }
                                },
                                "required": true,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "ColumnName",
                                    "description": "The name of a column in a dataset.",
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
                            "name": "ignoreColumns",
                            "description": "Columns to ignore from the dataset.",
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "ColumnName",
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
                                "name": "ColumnName",
                                "description": "The name of a column in a dataset.",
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
                            "name": "selectColumns",
                            "description": "Columns to select from the dataset. If empty, all columns not in ignoreColumns will be used.",
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "ColumnName",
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
                                "name": "ColumnName",
                                "description": "The name of a column in a dataset.",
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
                  }
                ]
              },
              {
                "name": "outputs",
                "description": "Output configurations keyed by alias.",
                "generalDescription": null,
                "type": {
                  "type": "mapType",
                  "mapType": {
                    "mapKeyAlias": "OutputAlias",
                    "mapKeyType": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "mapValueAlias": "ModelStudioOutput",
                    "mapValueType": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "model": {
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
                    "name": "OutputAlias",
                    "description": "A string alias used to identify outputs in a Model Studio configuration.",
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
                    "name": "ModelStudioOutput",
                    "description": "Output specification for a Model Studio configuration.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "model": {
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
                        "name": "model",
                        "description": "Model output configuration.",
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
                            "name": "modelRid",
                            "description": "The RID of the output model.",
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
                        ]
                      }
                    ]
                  }
                ]
              }
            ]
          },
          {
            "name": "resources",
            "description": "The compute resources allocated for training runs.",
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": true,
            "format": null,
            "example": "{\"memory\":\"4G\",\"cpu\":\"2\"}",
            "children": [
              {
                "name": "memory",
                "description": "Memory allocation (e.g., \"4G\").",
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
                "name": "cpu",
                "description": "CPU allocation (e.g., \"2\").",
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
                "name": "gpu",
                "description": "GPU allocation (must be available in the project's resource queue).",
                "generalDescription": null,
                "type": {
                  "type": "enumType",
                  "enumType": {
                    "items": [
                      "A100",
                      "A10G",
                      "A16",
                      "B200",
                      "B300",
                      "H100",
                      "H200",
                      "L4",
                      "L40S",
                      "T4",
                      "V100"
                    ]
                  }
                },
                "required": false,
                "format": null,
                "example": "A100",
                "children": []
              },
              {
                "name": "gpuCount",
                "description": "Number of GPUs to allocate. Requires gpu. Defaults to 1 when gpu is provided.\n",
                "generalDescription": null,
                "type": {
                  "type": "integerType",
                  "integerType": {}
                },
                "required": false,
                "format": null,
                "example": "",
                "children": []
              }
            ]
          },
          {
            "name": "changelog",
            "description": "Changelog describing changes in this version.",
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
          }
        ]
      },
      "example": "{\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"trainer\":{\"trainerId\":\"ri.models..trainer.autogluon_tabular_regression\",\"version\":\"0.388.0\"},\"name\":\"Initial configuration\",\"resources\":{\"memory\":\"4G\",\"cpu\":\"2\"},\"createdTime\":\"2003-05-06T12:34:56.789Z\",\"version\":1,\"workerConfig\":{\"outputs\":{\"model\":{\"type\":\"model\",\"modelRid\":\"ri.models.main.model.a1b2c3d4-e5f6-7890-abcd-ef1234567890\"}},\"inputs\":{\"input_df\":{\"type\":\"dataset\",\"rid\":\"ri.foundry.main.dataset.a1b2c3d4-e5f6-7890-abcd-ef1234567890\",\"columnMapping\":{\"target_column\":[\"target\"]},\"ignoreColumns\":[],\"selectColumns\":[]}}},\"trainerId\":\"ri.models..trainer.autogluon_tabular_regression\"}"
    },
    "errorResponses": [
      {
        "name": "ModelStudioNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested Model Studio was not found.",
        "parameters": [
          "studioRid"
        ]
      },
      {
        "name": "TrainerNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The specified trainer does not exist.",
        "parameters": [
          "trainerId"
        ]
      },
      {
        "name": "CreateConfigValidationError",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The provided configuration is invalid.",
        "parameters": [
          "studioRid",
          "validationFailures"
        ]
      },
      {
        "name": "CreateModelStudioConfigVersionPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not create the ModelStudioConfigVersion.",
        "parameters": [
          "modelStudioRid"
        ]
      }
    ]
  }
}
```
