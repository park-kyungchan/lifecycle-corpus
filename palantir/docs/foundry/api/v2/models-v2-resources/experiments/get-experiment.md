---
title: "Get Experiment"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/experiments/get-experiment/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Experiment

`GET /api/v2/models/{modelRid}/experiments/{experimentRid}`

Operation: `v2.getExperiment`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Retrieve a single experiment with all metadata, parameters, series metadata, and summary metrics.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getExperiment",
    "path": "/api/v2/models/{modelRid}/experiments/{experimentRid}",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nRetrieve a single experiment with all metadata, parameters, series metadata, and summary metrics.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.\n",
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
      },
      {
        "name": "experimentRid",
        "description": "The Resource Identifier (RID) of an Experiment.",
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
        "example": "ri.models.main.experiment.abc123",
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
    "request": null,
    "response": {
      "body": {
        "name": "Experiment",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"source\":{\"type\":\"codeWorkspace\",\"containerRid\":\"ri.foundry-container-service.main.container.a1b2c3d4-e5f6-7890-abcd-ef1234567890\",\"deploymentRid\":\"ri.foundry-container-service.main.deployment.b2c3d4e5-f6a7-8901-bcde-f12345678901\"},\"rid\":\"ri.models.main.experiment.abc123\",\"branch\":\"master\",\"summaryMetrics\":[{\"seriesName\":\"loss\",\"aggregation\":\"LAST\",\"value\":0.07}],\"tags\":[\"production\"],\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"series\":[{\"name\":\"loss\",\"length\":100,\"value\":{\"type\":\"double\",\"min\":0.05,\"max\":1.5,\"last\":0.07}}],\"linkedModelVersion\":\"ri.models.main.model-version.adf94926-c3ac-41ea-beb2-4946699d08ee\",\"createdTime\":\"2003-05-06T12:34:56.789Z\",\"jobRid\":\"ri.foundry.main.job.aaf94076-d773-4732-a1df-3b638eb50448\",\"parameters\":[{\"name\":\"learning_rate\",\"value\":{\"type\":\"double\",\"value\":0.001}}],\"modelRid\":\"ri.models.main.model.f351c142-0e4c-4b12-adc2-6e1539737ae9\",\"status\":\"RUNNING\",\"artifacts\":{\"predictions_table\":{\"name\":\"predictions_table\",\"description\":\"Test set predictions\",\"sizeBytes\":4096,\"details\":{\"type\":\"table\",\"rowCount\":100}}}}",
        "children": [
          {
            "name": "rid",
            "description": "The Resource Identifier (RID) of an Experiment.",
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
            "example": "ri.models.main.experiment.abc123",
            "children": []
          },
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
            "name": "source",
            "description": "The source from which the experiment was created.",
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "codeWorkspace": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "authoring": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "sdk": {
                    "type": "objectType",
                    "objectType": {}
                  }
                }
              }
            },
            "required": true,
            "format": null,
            "example": "{\"type\":\"codeWorkspace\",\"containerRid\":\"ri.foundry-container-service.main.container.a1b2c3d4-e5f6-7890-abcd-ef1234567890\",\"deploymentRid\":\"ri.foundry-container-service.main.deployment.b2c3d4e5-f6a7-8901-bcde-f12345678901\"}",
            "children": [
              {
                "name": "codeWorkspace",
                "description": "Experiment created from a code workspace.",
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
                    "name": "containerRid",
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
                    "name": "deploymentRid",
                    "description": null,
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
                    "example": "",
                    "children": []
                  }
                ]
              },
              {
                "name": "authoring",
                "description": "Experiment created from an authoring repository.",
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
                    "name": "stemmaRid",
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
                "name": "sdk",
                "description": "Experiment created from the SDK.",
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
          },
          {
            "name": "status",
            "description": "The current status of an experiment.",
            "generalDescription": null,
            "type": {
              "type": "enumType",
              "enumType": {
                "items": [
                  "RUNNING",
                  "SUCCEEDED",
                  "FAILED"
                ]
              }
            },
            "required": true,
            "format": null,
            "example": "RUNNING",
            "children": []
          },
          {
            "name": "statusMessage",
            "description": null,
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
            "name": "branch",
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
            "name": "parameters",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "Parameter",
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
                "name": "Parameter",
                "description": "A parameter with its name and value.",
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
                    "description": "The parameter name",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "learning_rate",
                    "children": []
                  },
                  {
                    "name": "value",
                    "description": "The parameter value",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "datetime": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "boolean": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "string": {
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
                          }
                        }
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"type\":\"double\",\"value\":0.001}",
                    "children": [
                      {
                        "name": "datetime",
                        "description": "A datetime parameter value.",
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
                            "name": "value",
                            "description": null,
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
                            "example": "",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "boolean",
                        "description": "A boolean parameter value.",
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
                            "name": "value",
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
                          }
                        ]
                      },
                      {
                        "name": "string",
                        "description": "A string parameter value.",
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
                            "name": "value",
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
                        "name": "double",
                        "description": "A double parameter value.",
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
                            "name": "value",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "numberType",
                              "numberType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "doubleFormat",
                              "doubleFormat": {}
                            },
                            "example": "",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "integer",
                        "description": "An integer parameter value.",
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
                            "name": "value",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "longFormat",
                              "longFormat": {}
                            },
                            "example": "",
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
            "name": "series",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "SeriesAggregations",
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
                "name": "SeriesAggregations",
                "description": "Series with precomputed aggregation values.",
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
                    "description": "The series name",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "loss",
                    "children": []
                  },
                  {
                    "name": "length",
                    "description": "Number of values in the series. This field may be absent when series aggregations are derived from summary metrics rather than the full series data.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": {
                      "type": "longFormat",
                      "longFormat": {}
                    },
                    "example": "",
                    "children": []
                  },
                  {
                    "name": "value",
                    "description": "Aggregated values for this series",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "double": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"type\":\"double\",\"min\":0.05,\"max\":1.5,\"last\":0.07}",
                    "children": [
                      {
                        "name": "double",
                        "description": "Aggregated statistics for numeric series.",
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
                            "name": "min",
                            "description": "Minimum value in the series. Absent if the metric has not been computed.",
                            "generalDescription": null,
                            "type": {
                              "type": "numberType",
                              "numberType": {}
                            },
                            "required": false,
                            "format": {
                              "type": "doubleFormat",
                              "doubleFormat": {}
                            },
                            "example": "",
                            "children": []
                          },
                          {
                            "name": "max",
                            "description": "Maximum value in the series. Absent if the metric has not been computed.",
                            "generalDescription": null,
                            "type": {
                              "type": "numberType",
                              "numberType": {}
                            },
                            "required": false,
                            "format": {
                              "type": "doubleFormat",
                              "doubleFormat": {}
                            },
                            "example": "",
                            "children": []
                          },
                          {
                            "name": "last",
                            "description": "Most recent value in the series. Absent if the metric has not been computed.",
                            "generalDescription": null,
                            "type": {
                              "type": "numberType",
                              "numberType": {}
                            },
                            "required": false,
                            "format": {
                              "type": "doubleFormat",
                              "doubleFormat": {}
                            },
                            "example": "",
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
            "name": "summaryMetrics",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "SummaryMetric",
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
                "name": "SummaryMetric",
                "description": "A summary metric with series name, aggregation type, and computed value.",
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
                    "name": "seriesName",
                    "description": "Name of the series this metric belongs to",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "loss",
                    "children": []
                  },
                  {
                    "name": "aggregation",
                    "description": "Type of aggregation (MIN, MAX, LAST)",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "MIN",
                          "MAX",
                          "LAST"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "MIN",
                    "children": []
                  },
                  {
                    "name": "value",
                    "description": "The computed value",
                    "generalDescription": null,
                    "type": {
                      "type": "numberType",
                      "numberType": {}
                    },
                    "required": true,
                    "format": {
                      "type": "doubleFormat",
                      "doubleFormat": {}
                    },
                    "example": "",
                    "children": []
                  }
                ]
              }
            ]
          },
          {
            "name": "artifacts",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "ExperimentArtifactName",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "ExperimentArtifactMetadata",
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
                "name": "ExperimentArtifactName",
                "description": "The name of an experiment artifact.",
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
                "name": "ExperimentArtifactMetadata",
                "description": "Metadata about an experiment artifact.",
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
                    "description": "The name of an experiment artifact.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "predictions_table",
                    "children": []
                  },
                  {
                    "name": "description",
                    "description": null,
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
                    "name": "sizeBytes",
                    "description": "The size of the file or attachment in bytes.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": {
                      "type": "longFormat",
                      "longFormat": {}
                    },
                    "example": "72526847",
                    "children": []
                  },
                  {
                    "name": "details",
                    "description": "Details about an experiment artifact.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "table": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"type\":\"table\",\"rowCount\":100}",
                    "children": [
                      {
                        "name": "table",
                        "description": "Details about a table artifact.",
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
                            "name": "rowCount",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "longFormat",
                              "longFormat": {}
                            },
                            "example": "",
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
            "name": "tags",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "ExperimentTagText",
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
                "name": "ExperimentTagText",
                "description": "A tag associated with an experiment.",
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
            "name": "linkedModelVersion",
            "description": "The Resource Identifier (RID) of a Model Version.",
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
            "example": "ri.models.main.model-version.adf94926-c3ac-41ea-beb2-4946699d08ee",
            "children": []
          },
          {
            "name": "jobRid",
            "description": "The RID of a Job.",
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
            "example": "ri.foundry.main.job.aaf94076-d773-4732-a1df-3b638eb50448",
            "children": []
          }
        ]
      },
      "example": "{\"source\":{\"type\":\"codeWorkspace\",\"containerRid\":\"ri.foundry-container-service.main.container.a1b2c3d4-e5f6-7890-abcd-ef1234567890\",\"deploymentRid\":\"ri.foundry-container-service.main.deployment.b2c3d4e5-f6a7-8901-bcde-f12345678901\"},\"rid\":\"ri.models.main.experiment.abc123\",\"branch\":\"master\",\"summaryMetrics\":[{\"seriesName\":\"loss\",\"aggregation\":\"LAST\",\"value\":0.07}],\"tags\":[\"production\"],\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"series\":[{\"name\":\"loss\",\"length\":100,\"value\":{\"type\":\"double\",\"min\":0.05,\"max\":1.5,\"last\":0.07}}],\"linkedModelVersion\":\"ri.models.main.model-version.adf94926-c3ac-41ea-beb2-4946699d08ee\",\"createdTime\":\"2003-05-06T12:34:56.789Z\",\"jobRid\":\"ri.foundry.main.job.aaf94076-d773-4732-a1df-3b638eb50448\",\"parameters\":[{\"name\":\"learning_rate\",\"value\":{\"type\":\"double\",\"value\":0.001}}],\"modelRid\":\"ri.models.main.model.f351c142-0e4c-4b12-adc2-6e1539737ae9\",\"status\":\"RUNNING\",\"artifacts\":{\"predictions_table\":{\"name\":\"predictions_table\",\"description\":\"Test set predictions\",\"sizeBytes\":4096,\"details\":{\"type\":\"table\",\"rowCount\":100}}}}"
    },
    "errorResponses": [
      {
        "name": "ModelExperimentNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested experiment was not found or the user lacks permission to access it.",
        "parameters": [
          "modelRid",
          "experimentRid"
        ]
      },
      {
        "name": "ExperimentNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Experiment could not be found.",
        "parameters": [
          "experimentRid",
          "modelRid"
        ]
      }
    ]
  }
}
```
