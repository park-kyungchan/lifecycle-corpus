---
title: "Search Experiments"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/experiments/search-experiments/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Search Experiments

`POST /api/v2/models/{modelRid}/experiments/search`

Operation: `v2.searchExperiments`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Search experiments using complex nested queries on experiment metadata, parameters, series,
and summary metrics. Supports AND/OR/NOT combinations and various predicates.
Returns a maximum of 100 results per page.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.searchExperiments",
    "path": "/api/v2/models/{modelRid}/experiments/search",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nSearch experiments using complex nested queries on experiment metadata, parameters, series,\nand summary metrics. Supports AND/OR/NOT combinations and various predicates.\nReturns a maximum of 100 results per page.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.\n",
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
        "name": "SearchExperimentsRequest",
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
            "name": "where",
            "description": "Optional search filter for filtering experiments. If not provided, all experiments for the model are returned.",
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "seriesFilter": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "contains": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "not": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "or": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "and": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "parameterFilter": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "summaryMetricFilter": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "eq": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "startsWith": {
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
                "name": "seriesFilter",
                "description": "Filter that atomically binds a series name to a metric comparison,\nensuring all conditions are evaluated on the same series.\n",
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
                    "name": "seriesName",
                    "description": "The name of the series to filter on.",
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
                    "name": "field",
                    "description": "The series metric to compare.",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "LENGTH",
                          "AGGREGATION_MIN",
                          "AGGREGATION_MAX",
                          "AGGREGATION_LAST"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "LENGTH",
                    "children": []
                  },
                  {
                    "name": "operator",
                    "description": "The comparison operator (EQ, GT, or LT).",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "EQ",
                          "GT",
                          "LT"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "EQ",
                    "children": []
                  },
                  {
                    "name": "value",
                    "description": "The value to compare against.",
                    "generalDescription": null,
                    "type": {
                      "type": "anyType",
                      "anyType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "",
                    "children": []
                  }
                ]
              },
              {
                "name": "contains",
                "description": "Filter for substring containment matches.",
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
                    "name": "field",
                    "description": "Fields that support substring containment filtering.",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "EXPERIMENT_NAME",
                          "PARAMETER_NAME",
                          "SERIES_NAME"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "EXPERIMENT_NAME",
                    "children": []
                  },
                  {
                    "name": "value",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "anyType",
                      "anyType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "",
                    "children": []
                  }
                ]
              },
              {
                "name": "not",
                "description": "Returns experiments where the filter is not satisfied.",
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
                    "description": "Filter for searching experiments using operator-based composition.\nSupports equality, text matching, boolean combination operators, and compound filters\nthat atomically bind a name to a value comparison.\n\nExample filters:\n- Simple status: {\"eq\": {\"field\": \"STATUS\", \"value\": \"RUNNING\"}}\n- Branch match: {\"eq\": {\"field\": \"BRANCH\", \"value\": \"master\"}}\n- Parameter filter: {\"parameterFilter\": {\"parameterName\": \"learning_rate\", \"operator\": \"GT\", \"value\": 0.01}}\n- Combined: {\"and\": {\"filters\": [\n    {\"eq\": {\"field\": \"STATUS\", \"value\": \"SUCCEEDED\"}},\n    {\"parameterFilter\": {\"parameterName\": \"learning_rate\", \"operator\": \"GT\", \"value\": 0.5}}\n  ]}}\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "seriesFilter": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "contains": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "not": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "or": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "and": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "parameterFilter": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "summaryMetricFilter": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "eq": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "startsWith": {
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
                "name": "or",
                "description": "Returns experiments where at least one filter is satisfied.",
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
                    "name": "filters",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "SearchExperimentsFilter",
                        "listItemType": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "seriesFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "contains": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "not": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "or": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "and": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "parameterFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "summaryMetricFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "eq": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "startsWith": {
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
                        "name": "SearchExperimentsFilter",
                        "description": "Filter for searching experiments using operator-based composition.\nSupports equality, text matching, boolean combination operators, and compound filters\nthat atomically bind a name to a value comparison.\n\nExample filters:\n- Simple status: {\"eq\": {\"field\": \"STATUS\", \"value\": \"RUNNING\"}}\n- Branch match: {\"eq\": {\"field\": \"BRANCH\", \"value\": \"master\"}}\n- Parameter filter: {\"parameterFilter\": {\"parameterName\": \"learning_rate\", \"operator\": \"GT\", \"value\": 0.01}}\n- Combined: {\"and\": {\"filters\": [\n    {\"eq\": {\"field\": \"STATUS\", \"value\": \"SUCCEEDED\"}},\n    {\"parameterFilter\": {\"parameterName\": \"learning_rate\", \"operator\": \"GT\", \"value\": 0.5}}\n  ]}}\n",
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "seriesFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "contains": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "not": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "or": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "and": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "parameterFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "summaryMetricFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "eq": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "startsWith": {
                                "type": "objectType",
                                "objectType": {}
                              }
                            }
                          }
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
                "name": "and",
                "description": "Returns experiments where every filter is satisfied.",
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
                    "name": "filters",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "SearchExperimentsFilter",
                        "listItemType": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "seriesFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "contains": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "not": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "or": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "and": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "parameterFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "summaryMetricFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "eq": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "startsWith": {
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
                        "name": "SearchExperimentsFilter",
                        "description": "Filter for searching experiments using operator-based composition.\nSupports equality, text matching, boolean combination operators, and compound filters\nthat atomically bind a name to a value comparison.\n\nExample filters:\n- Simple status: {\"eq\": {\"field\": \"STATUS\", \"value\": \"RUNNING\"}}\n- Branch match: {\"eq\": {\"field\": \"BRANCH\", \"value\": \"master\"}}\n- Parameter filter: {\"parameterFilter\": {\"parameterName\": \"learning_rate\", \"operator\": \"GT\", \"value\": 0.01}}\n- Combined: {\"and\": {\"filters\": [\n    {\"eq\": {\"field\": \"STATUS\", \"value\": \"SUCCEEDED\"}},\n    {\"parameterFilter\": {\"parameterName\": \"learning_rate\", \"operator\": \"GT\", \"value\": 0.5}}\n  ]}}\n",
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "seriesFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "contains": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "not": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "or": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "and": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "parameterFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "summaryMetricFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "eq": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "startsWith": {
                                "type": "objectType",
                                "objectType": {}
                              }
                            }
                          }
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
                "name": "parameterFilter",
                "description": "Filter that atomically binds a parameter name to a value comparison,\nensuring both conditions are evaluated on the same parameter.\nSupported combinations:\n- EQ: boolean, double, integer, or datetime value\n- GT/LT: double, integer, or datetime value\n- CONTAINS: string value (substring match on the parameter's string value)\n",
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
                    "name": "parameterName",
                    "description": "The exact name of the parameter to filter on.",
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
                    "name": "operator",
                    "description": "The comparison operator to apply.",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "EQ",
                          "GT",
                          "LT",
                          "CONTAINS"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "EQ",
                    "children": []
                  },
                  {
                    "name": "value",
                    "description": "The value to compare against.",
                    "generalDescription": null,
                    "type": {
                      "type": "anyType",
                      "anyType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "",
                    "children": []
                  }
                ]
              },
              {
                "name": "summaryMetricFilter",
                "description": "Filter that atomically binds a series name and aggregation type to a value comparison,\nensuring all conditions are evaluated on the same summary metric.\n",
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
                    "name": "seriesName",
                    "description": "The name of the series this metric belongs to.",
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
                    "description": "The aggregation type (MIN, MAX, LAST).",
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
                    "name": "operator",
                    "description": "The comparison operator (EQ, GT, or LT).",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "EQ",
                          "GT",
                          "LT"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "EQ",
                    "children": []
                  },
                  {
                    "name": "value",
                    "description": "The value to compare against.",
                    "generalDescription": null,
                    "type": {
                      "type": "anyType",
                      "anyType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "",
                    "children": []
                  }
                ]
              },
              {
                "name": "eq",
                "description": "Filter for exact field value matches.",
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
                    "name": "field",
                    "description": "Fields that support equality filtering.",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "STATUS",
                          "BRANCH",
                          "EXPERIMENT_NAME",
                          "EXPERIMENT_RID",
                          "JOB_RID",
                          "TAG",
                          "PARAMETER_NAME",
                          "SERIES_NAME"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "STATUS",
                    "children": []
                  },
                  {
                    "name": "value",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "anyType",
                      "anyType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "",
                    "children": []
                  }
                ]
              },
              {
                "name": "startsWith",
                "description": "Filter for prefix matches.",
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
                    "name": "field",
                    "description": "Fields that support prefix filtering.",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "EXPERIMENT_NAME",
                          "PARAMETER_NAME",
                          "SERIES_NAME"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "EXPERIMENT_NAME",
                    "children": []
                  },
                  {
                    "name": "value",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "anyType",
                      "anyType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "",
                    "children": []
                  }
                ]
              }
            ]
          },
          {
            "name": "orderBy",
            "description": "The field to sort by. Default is to sort by relevance.",
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": false,
            "format": null,
            "example": "{\"field\":\"EXPERIMENT_NAME\",\"direction\":\"ASC\"}",
            "children": [
              {
                "name": "field",
                "description": "Fields to order experiment search results by.",
                "generalDescription": null,
                "type": {
                  "type": "enumType",
                  "enumType": {
                    "items": [
                      "EXPERIMENT_NAME",
                      "CREATED_TIME"
                    ]
                  }
                },
                "required": true,
                "format": null,
                "example": "EXPERIMENT_NAME",
                "children": []
              },
              {
                "name": "direction",
                "description": "Specifies the ordering direction (can be either `ASC` or `DESC`)",
                "generalDescription": null,
                "type": {
                  "type": "enumType",
                  "enumType": {
                    "items": [
                      "ASC",
                      "DESC"
                    ]
                  }
                },
                "required": true,
                "format": null,
                "example": "ASC",
                "children": []
              }
            ]
          },
          {
            "name": "pageSize",
            "description": "The maximum number of results to return. Default 50, maximum of 100.",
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
            "description": "PageToken to identify the next page to retrieve. Leave empty for the first request.",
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
      "example": "{\"orderBy\":{\"field\":\"EXPERIMENT_NAME\",\"direction\":\"ASC\"},\"pageSize\":100,\"pageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}"
    },
    "response": {
      "body": {
        "name": "SearchExperimentsResponse",
        "description": "Response from searching experiments.",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"source\":{\"type\":\"codeWorkspace\",\"containerRid\":\"ri.foundry-container-service.main.container.a1b2c3d4-e5f6-7890-abcd-ef1234567890\",\"deploymentRid\":\"ri.foundry-container-service.main.deployment.b2c3d4e5-f6a7-8901-bcde-f12345678901\"},\"rid\":\"ri.models.main.experiment.abc123\",\"branch\":\"master\",\"summaryMetrics\":[{\"seriesName\":\"loss\",\"aggregation\":\"LAST\",\"value\":0.07}],\"tags\":[\"production\"],\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"series\":[{\"name\":\"loss\",\"length\":100,\"value\":{\"type\":\"double\",\"min\":0.05,\"max\":1.5,\"last\":0.07}}],\"linkedModelVersion\":\"ri.models.main.model-version.adf94926-c3ac-41ea-beb2-4946699d08ee\",\"createdTime\":\"2003-05-06T12:34:56.789Z\",\"jobRid\":\"ri.foundry.main.job.aaf94076-d773-4732-a1df-3b638eb50448\",\"parameters\":[{\"name\":\"learning_rate\",\"value\":{\"type\":\"double\",\"value\":0.001}}],\"modelRid\":\"ri.models.main.model.f351c142-0e4c-4b12-adc2-6e1539737ae9\",\"status\":\"RUNNING\",\"artifacts\":{\"predictions_table\":{\"name\":\"predictions_table\",\"description\":\"Test set predictions\",\"sizeBytes\":4096,\"details\":{\"type\":\"table\",\"rowCount\":100}}}}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}",
        "children": [
          {
            "name": "data",
            "description": "List of experiments matching the search criteria.",
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "Experiment",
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
                "name": "Experiment",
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
              }
            ]
          },
          {
            "name": "nextPageToken",
            "description": "Token for retrieving the next page of results, if more results are available.",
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
      "example": "{\"data\":[{\"source\":{\"type\":\"codeWorkspace\",\"containerRid\":\"ri.foundry-container-service.main.container.a1b2c3d4-e5f6-7890-abcd-ef1234567890\",\"deploymentRid\":\"ri.foundry-container-service.main.deployment.b2c3d4e5-f6a7-8901-bcde-f12345678901\"},\"rid\":\"ri.models.main.experiment.abc123\",\"branch\":\"master\",\"summaryMetrics\":[{\"seriesName\":\"loss\",\"aggregation\":\"LAST\",\"value\":0.07}],\"tags\":[\"production\"],\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"series\":[{\"name\":\"loss\",\"length\":100,\"value\":{\"type\":\"double\",\"min\":0.05,\"max\":1.5,\"last\":0.07}}],\"linkedModelVersion\":\"ri.models.main.model-version.adf94926-c3ac-41ea-beb2-4946699d08ee\",\"createdTime\":\"2003-05-06T12:34:56.789Z\",\"jobRid\":\"ri.foundry.main.job.aaf94076-d773-4732-a1df-3b638eb50448\",\"parameters\":[{\"name\":\"learning_rate\",\"value\":{\"type\":\"double\",\"value\":0.001}}],\"modelRid\":\"ri.models.main.model.f351c142-0e4c-4b12-adc2-6e1539737ae9\",\"status\":\"RUNNING\",\"artifacts\":{\"predictions_table\":{\"name\":\"predictions_table\",\"description\":\"Test set predictions\",\"sizeBytes\":4096,\"details\":{\"type\":\"table\",\"rowCount\":100}}}}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}"
    },
    "errorResponses": [
      {
        "name": "InvalidExperimentSearchFilter",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The search filter is invalid. This can occur when using an unsupported operator and value type\ncombination in a parameter filter, filtering by an unsupported status, or providing a malformed filter.\n",
        "parameters": [
          "reason"
        ]
      },
      {
        "name": "SearchExperimentsPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not search the Experiment.",
        "parameters": [
          "modelRid"
        ]
      }
    ]
  }
}
```
