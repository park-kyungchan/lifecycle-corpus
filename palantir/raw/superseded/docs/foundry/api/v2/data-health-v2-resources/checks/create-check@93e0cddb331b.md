---
title: "Create Check"
source_url: "https://www.palantir.com/docs/foundry/api/v2/data-health-v2-resources/checks/create-check/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Check

`POST /api/v2/dataHealth/checks`

Operation: `v2.createCheck`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Creates a new Check.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:data-health-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.createCheck",
    "path": "/api/v2/dataHealth/checks",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nCreates a new Check.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:data-health-write`.\n",
    "scopes": [
      {
        "name": "api:data-health-write"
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
        "name": "CreateCheckRequest",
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
            "name": "config",
            "description": "Configuration of a check.\n",
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "numericColumnRange": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "jobStatus": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "numericColumnMean": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "dateColumnRange": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "jobDuration": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "approximateUniquePercentage": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "buildStatus": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "columnType": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "allowedColumnValues": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "timeSinceLastUpdated": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "scheduleStatus": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "nullPercentage": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "scheduleDuration": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "totalColumnCount": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "numericColumnMedian": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "buildDuration": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "schemaComparison": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "primaryKey": {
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
                "name": "numericColumnRange",
                "description": "Checks that values in a numeric column fall within a specified range.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "columnName",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "column",
                    "children": []
                  },
                  {
                    "name": "numericBoundsConfig",
                    "description": "Configuration for numeric bounds check with severity settings.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"severity\":\"MODERATE\",\"numericBounds\":{\"upperBound\":1000.0,\"lowerBound\":0.0}}",
                    "children": [
                      {
                        "name": "numericBounds",
                        "description": "The range of numeric values a check is expected to be within.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "{\"upperBound\":1000.0,\"lowerBound\":0.0}",
                        "children": [
                          {
                            "name": "lowerBound",
                            "description": null,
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
                            "example": "0.0",
                            "children": []
                          },
                          {
                            "name": "upperBound",
                            "description": null,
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
                            "example": "1000.0",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "severity",
                        "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "MODERATE",
                              "CRITICAL"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "MODERATE",
                        "children": []
                      }
                    ]
                  }
                ]
              },
              {
                "name": "jobStatus",
                "description": "Checks the status of the most recent job run on the dataset.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "statusCheckConfig",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"severity\":\"MODERATE\",\"escalationConfig\":{\"timeIntervalInSeconds\":30,\"failuresToCritical\":1}}",
                    "children": [
                      {
                        "name": "severity",
                        "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "MODERATE",
                              "CRITICAL"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "MODERATE",
                        "children": []
                      },
                      {
                        "name": "escalationConfig",
                        "description": "The configuration for when the severity of the failing health check should be escalated to CRITICAL – after a given number of failures, possibly within a time interval.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"timeIntervalInSeconds\":30,\"failuresToCritical\":1}",
                        "children": [
                          {
                            "name": "failuresToCritical",
                            "description": null,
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
                            "name": "timeIntervalInSeconds",
                            "description": null,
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
                            "example": "30",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "numericColumnMean",
                "description": "Checks the mean value of a numeric column.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "numericColumnCheckConfig",
                    "description": "Configuration for numeric column-based checks (such as mean or median). At least one of numericBounds or trend must be specified. Both may be provided to validate both the absolute value range and the trend behavior over time.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"numericBounds\":{\"severity\":\"MODERATE\",\"numericBounds\":{\"upperBound\":1000.0,\"lowerBound\":0.0}},\"trend\":{\"severity\":\"MODERATE\",\"differenceBounds\":{\"upperBound\":1000.0,\"lowerBound\":0.0},\"trendType\":\"NON_DECREASING\"},\"columnName\":\"amount\"}",
                    "children": [
                      {
                        "name": "columnName",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "amount",
                        "children": []
                      },
                      {
                        "name": "numericBounds",
                        "description": "Configuration for numeric bounds check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"numericBounds\":{\"upperBound\":1000.0,\"lowerBound\":0.0}}",
                        "children": [
                          {
                            "name": "numericBounds",
                            "description": "The range of numeric values a check is expected to be within.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"upperBound\":1000.0,\"lowerBound\":0.0}",
                            "children": [
                              {
                                "name": "lowerBound",
                                "description": null,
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
                                "example": "0.0",
                                "children": []
                              },
                              {
                                "name": "upperBound",
                                "description": null,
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
                                "example": "1000.0",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "trend",
                        "description": "Configuration for trend-based validation with severity settings. At least one of trendType or differenceBounds must be specified. Both may be provided to validate both the trend pattern and the magnitude of change.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"differenceBounds\":{\"upperBound\":1000.0,\"lowerBound\":0.0},\"trendType\":\"NON_DECREASING\"}",
                        "children": [
                          {
                            "name": "trendType",
                            "description": "The type of trend to validate:\n- NON_INCREASING: Values should not increase over time\n- NON_DECREASING: Values should not decrease over time\n- STRICTLY_INCREASING: Values should strictly increase over time\n- STRICTLY_DECREASING: Values should strictly decrease over time\n- CONSTANT: Values should remain constant over time",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "NON_INCREASING",
                                  "NON_DECREASING",
                                  "STRICTLY_INCREASING",
                                  "STRICTLY_DECREASING",
                                  "CONSTANT"
                                ]
                              }
                            },
                            "required": false,
                            "format": null,
                            "example": "NON_DECREASING",
                            "children": []
                          },
                          {
                            "name": "differenceBounds",
                            "description": "The range of numeric values a check is expected to be within.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": "{\"upperBound\":1000.0,\"lowerBound\":0.0}",
                            "children": [
                              {
                                "name": "lowerBound",
                                "description": null,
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
                                "example": "0.0",
                                "children": []
                              },
                              {
                                "name": "upperBound",
                                "description": null,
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
                                "example": "1000.0",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "dateColumnRange",
                "description": "Checks that values in a date column fall within a specified range.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "columnName",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "column",
                    "children": []
                  },
                  {
                    "name": "dateBoundsConfig",
                    "description": "Configuration for date bounds check with severity settings.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"severity\":\"MODERATE\",\"dateBounds\":{\"upperBound\":\"2024-12-31T23:59:59Z\",\"lowerBound\":\"2024-01-01T00:00:00Z\"}}",
                    "children": [
                      {
                        "name": "dateBounds",
                        "description": "The range of date values a check is expected to be within.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "{\"upperBound\":\"2024-12-31T23:59:59Z\",\"lowerBound\":\"2024-01-01T00:00:00Z\"}",
                        "children": [
                          {
                            "name": "lowerBound",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": false,
                            "format": {
                              "type": "dateTimeFormat",
                              "dateTimeFormat": {}
                            },
                            "example": "2024-01-01T00:00:00Z",
                            "children": []
                          },
                          {
                            "name": "upperBound",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": false,
                            "format": {
                              "type": "dateTimeFormat",
                              "dateTimeFormat": {}
                            },
                            "example": "2024-12-31T23:59:59Z",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "severity",
                        "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "MODERATE",
                              "CRITICAL"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "MODERATE",
                        "children": []
                      }
                    ]
                  }
                ]
              },
              {
                "name": "jobDuration",
                "description": "Checks the total time a job takes to complete.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "timeCheckConfig",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"timeBounds\":{\"severity\":\"MODERATE\",\"timeBounds\":{\"lowerBoundInSeconds\":3600,\"upperBoundInSeconds\":3600}},\"medianDeviation\":{\"severity\":\"MODERATE\",\"medianDeviation\":{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}}}",
                    "children": [
                      {
                        "name": "timeBounds",
                        "description": "Configuration for time bounds check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"timeBounds\":{\"lowerBoundInSeconds\":3600,\"upperBoundInSeconds\":3600}}",
                        "children": [
                          {
                            "name": "timeBounds",
                            "description": "The configuration for the range of time between which the health check is expected to succeed.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"lowerBoundInSeconds\":3600,\"upperBoundInSeconds\":3600}",
                            "children": [
                              {
                                "name": "lowerBoundInSeconds",
                                "description": null,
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
                                "example": "3600",
                                "children": []
                              },
                              {
                                "name": "upperBoundInSeconds",
                                "description": null,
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
                                "example": "3600",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "medianDeviation",
                        "description": "Configuration for median deviation check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"medianDeviation\":{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}}",
                        "children": [
                          {
                            "name": "medianDeviation",
                            "description": "The number of thresholds the build's duration differs from the median.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}",
                            "children": [
                              {
                                "name": "boundsType",
                                "description": "The three types of median deviations a bounds type can have: - LOWER_BOUND – Tests for significant deviations below the median value, - UPPER_BOUND – Tests for significant deviations above the median value, - TWO_TAILED – Tests for significant deviations in either direction from the median value.",
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "LOWER_BOUND",
                                      "UPPER_BOUND",
                                      "TWO_TAILED"
                                    ]
                                  }
                                },
                                "required": false,
                                "format": null,
                                "example": "TWO_TAILED",
                                "children": []
                              },
                              {
                                "name": "dataPoints",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "integerType",
                                  "integerType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "10",
                                "children": []
                              },
                              {
                                "name": "deviationThreshold",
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
                                "example": "2.0",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "approximateUniquePercentage",
                "description": "Checks the approximate percentage of unique values in a specific column.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "percentageCheckConfig",
                    "description": "Configuration for percentage-based checks (such as null percentage).",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"medianDeviation\":{\"severity\":\"MODERATE\",\"medianDeviation\":{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}},\"percentageBounds\":{\"severity\":\"MODERATE\",\"percentageBounds\":{\"upperBoundPercentage\":50.0,\"lowerBoundPercentage\":50.0}},\"columnName\":\"user_id\"}",
                    "children": [
                      {
                        "name": "columnName",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "user_id",
                        "children": []
                      },
                      {
                        "name": "percentageBounds",
                        "description": "Configuration for percentage bounds check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"percentageBounds\":{\"upperBoundPercentage\":50.0,\"lowerBoundPercentage\":50.0}}",
                        "children": [
                          {
                            "name": "percentageBounds",
                            "description": "The configuration for the range of percentage values between which the health check is expected to succeed.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"upperBoundPercentage\":50.0,\"lowerBoundPercentage\":50.0}",
                            "children": [
                              {
                                "name": "lowerBoundPercentage",
                                "description": "A percentage value in the range 0.0 to 100.0.\n\nValidation rules:\n * must be greater than or equal to 0.0\n * must be less than or equal to 100.0",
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
                                "example": "50.0",
                                "children": []
                              },
                              {
                                "name": "upperBoundPercentage",
                                "description": "A percentage value in the range 0.0 to 100.0.\n\nValidation rules:\n * must be greater than or equal to 0.0\n * must be less than or equal to 100.0",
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
                                "example": "50.0",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "medianDeviation",
                        "description": "Configuration for median deviation check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"medianDeviation\":{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}}",
                        "children": [
                          {
                            "name": "medianDeviation",
                            "description": "The number of thresholds the build's duration differs from the median.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}",
                            "children": [
                              {
                                "name": "boundsType",
                                "description": "The three types of median deviations a bounds type can have: - LOWER_BOUND – Tests for significant deviations below the median value, - UPPER_BOUND – Tests for significant deviations above the median value, - TWO_TAILED – Tests for significant deviations in either direction from the median value.",
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "LOWER_BOUND",
                                      "UPPER_BOUND",
                                      "TWO_TAILED"
                                    ]
                                  }
                                },
                                "required": false,
                                "format": null,
                                "example": "TWO_TAILED",
                                "children": []
                              },
                              {
                                "name": "dataPoints",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "integerType",
                                  "integerType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "10",
                                "children": []
                              },
                              {
                                "name": "deviationThreshold",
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
                                "example": "2.0",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "buildStatus",
                "description": "Checks the status of the most recent build of the dataset.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "statusCheckConfig",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"severity\":\"MODERATE\",\"escalationConfig\":{\"timeIntervalInSeconds\":30,\"failuresToCritical\":1}}",
                    "children": [
                      {
                        "name": "severity",
                        "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "MODERATE",
                              "CRITICAL"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "MODERATE",
                        "children": []
                      },
                      {
                        "name": "escalationConfig",
                        "description": "The configuration for when the severity of the failing health check should be escalated to CRITICAL – after a given number of failures, possibly within a time interval.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"timeIntervalInSeconds\":30,\"failuresToCritical\":1}",
                        "children": [
                          {
                            "name": "failuresToCritical",
                            "description": null,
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
                            "name": "timeIntervalInSeconds",
                            "description": null,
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
                            "example": "30",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "columnType",
                "description": "Checks the existence and optionally the type of a specific column.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "columnTypeConfig",
                    "description": "Configuration for column type validation with severity settings.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"severity\":\"MODERATE\",\"expectedType\":\"STRING\",\"columnName\":\"user_id\"}",
                    "children": [
                      {
                        "name": "columnName",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "user_id",
                        "children": []
                      },
                      {
                        "name": "expectedType",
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
                        "required": false,
                        "format": null,
                        "example": "STRING",
                        "children": []
                      },
                      {
                        "name": "severity",
                        "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "MODERATE",
                              "CRITICAL"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "MODERATE",
                        "children": []
                      }
                    ]
                  }
                ]
              },
              {
                "name": "allowedColumnValues",
                "description": "Checks that values in a column are within an allowed set of values.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "columnName",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "status",
                    "children": []
                  },
                  {
                    "name": "allowedValues",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "ColumnValue",
                        "listItemType": {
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
                              "string": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "numeric": {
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
                        "name": "ColumnValue",
                        "description": "A column value that can be of different types.",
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
                              "string": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "numeric": {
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
                            "name": "date",
                            "description": "A date column value.",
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
                                "example": "2024-01-01T00:00:00Z",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "boolean",
                            "description": "A boolean column value.",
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
                                "example": "true",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "string",
                            "description": "A string column value.",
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
                                "example": "approved",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "numeric",
                            "description": "A numeric column value.",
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
                                "example": "42.0",
                                "children": []
                              }
                            ]
                          }
                        ]
                      }
                    ]
                  },
                  {
                    "name": "allowNull",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "booleanType",
                      "booleanType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "true",
                    "children": []
                  },
                  {
                    "name": "severity",
                    "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "MODERATE",
                          "CRITICAL"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "MODERATE",
                    "children": []
                  }
                ]
              },
              {
                "name": "timeSinceLastUpdated",
                "description": "Checks the total time since the dataset has updated.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "timeCheckConfig",
                    "description": "Defines the configuration of a transaction-based time check.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"timeBounds\":{\"severity\":\"MODERATE\",\"timeBounds\":{\"lowerBoundInSeconds\":3600,\"upperBoundInSeconds\":3600}},\"medianDeviation\":{\"severity\":\"MODERATE\",\"medianDeviation\":{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}}}",
                    "children": [
                      {
                        "name": "timeBounds",
                        "description": "Configuration for time bounds check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"timeBounds\":{\"lowerBoundInSeconds\":3600,\"upperBoundInSeconds\":3600}}",
                        "children": [
                          {
                            "name": "timeBounds",
                            "description": "The configuration for the range of time between which the health check is expected to succeed.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"lowerBoundInSeconds\":3600,\"upperBoundInSeconds\":3600}",
                            "children": [
                              {
                                "name": "lowerBoundInSeconds",
                                "description": null,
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
                                "example": "3600",
                                "children": []
                              },
                              {
                                "name": "upperBoundInSeconds",
                                "description": null,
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
                                "example": "3600",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "medianDeviation",
                        "description": "Configuration for median deviation check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"medianDeviation\":{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}}",
                        "children": [
                          {
                            "name": "medianDeviation",
                            "description": "The number of thresholds the build's duration differs from the median.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}",
                            "children": [
                              {
                                "name": "boundsType",
                                "description": "The three types of median deviations a bounds type can have: - LOWER_BOUND – Tests for significant deviations below the median value, - UPPER_BOUND – Tests for significant deviations above the median value, - TWO_TAILED – Tests for significant deviations in either direction from the median value.",
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "LOWER_BOUND",
                                      "UPPER_BOUND",
                                      "TWO_TAILED"
                                    ]
                                  }
                                },
                                "required": false,
                                "format": null,
                                "example": "TWO_TAILED",
                                "children": []
                              },
                              {
                                "name": "dataPoints",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "integerType",
                                  "integerType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "10",
                                "children": []
                              },
                              {
                                "name": "deviationThreshold",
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
                                "example": "2.0",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "ignoreEmptyTransactions",
                        "description": "Whether empty transactions should be ignored when calculating time since last updated. If true (default), only transactions with actual data changes are considered.",
                        "generalDescription": null,
                        "type": {
                          "type": "booleanType",
                          "booleanType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "",
                        "children": []
                      }
                    ]
                  }
                ]
              },
              {
                "name": "scheduleStatus",
                "description": "Checks the status of the most recent schedule run.",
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
                    "name": "subject",
                    "description": "A schedule resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"scheduleRid\":\"ri.scheduler.main.schedule.8843955e-37d1-4363-85eb-539833e10a41\"}",
                    "children": [
                      {
                        "name": "scheduleRid",
                        "description": "The RID of a Schedule.",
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
                        "example": "ri.scheduler.main.schedule.8843955e-37d1-4363-85eb-539833e10a41",
                        "children": []
                      }
                    ]
                  },
                  {
                    "name": "statusCheckConfig",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"severity\":\"MODERATE\",\"escalationConfig\":{\"timeIntervalInSeconds\":30,\"failuresToCritical\":1}}",
                    "children": [
                      {
                        "name": "severity",
                        "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "MODERATE",
                              "CRITICAL"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "MODERATE",
                        "children": []
                      },
                      {
                        "name": "escalationConfig",
                        "description": "The configuration for when the severity of the failing health check should be escalated to CRITICAL – after a given number of failures, possibly within a time interval.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"timeIntervalInSeconds\":30,\"failuresToCritical\":1}",
                        "children": [
                          {
                            "name": "failuresToCritical",
                            "description": null,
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
                            "name": "timeIntervalInSeconds",
                            "description": null,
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
                            "example": "30",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "nullPercentage",
                "description": "Checks the percentage of null values in a specific column.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "percentageCheckConfig",
                    "description": "Configuration for percentage-based checks (such as null percentage).",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"medianDeviation\":{\"severity\":\"MODERATE\",\"medianDeviation\":{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}},\"percentageBounds\":{\"severity\":\"MODERATE\",\"percentageBounds\":{\"upperBoundPercentage\":50.0,\"lowerBoundPercentage\":50.0}},\"columnName\":\"user_id\"}",
                    "children": [
                      {
                        "name": "columnName",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "user_id",
                        "children": []
                      },
                      {
                        "name": "percentageBounds",
                        "description": "Configuration for percentage bounds check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"percentageBounds\":{\"upperBoundPercentage\":50.0,\"lowerBoundPercentage\":50.0}}",
                        "children": [
                          {
                            "name": "percentageBounds",
                            "description": "The configuration for the range of percentage values between which the health check is expected to succeed.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"upperBoundPercentage\":50.0,\"lowerBoundPercentage\":50.0}",
                            "children": [
                              {
                                "name": "lowerBoundPercentage",
                                "description": "A percentage value in the range 0.0 to 100.0.\n\nValidation rules:\n * must be greater than or equal to 0.0\n * must be less than or equal to 100.0",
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
                                "example": "50.0",
                                "children": []
                              },
                              {
                                "name": "upperBoundPercentage",
                                "description": "A percentage value in the range 0.0 to 100.0.\n\nValidation rules:\n * must be greater than or equal to 0.0\n * must be less than or equal to 100.0",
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
                                "example": "50.0",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "medianDeviation",
                        "description": "Configuration for median deviation check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"medianDeviation\":{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}}",
                        "children": [
                          {
                            "name": "medianDeviation",
                            "description": "The number of thresholds the build's duration differs from the median.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}",
                            "children": [
                              {
                                "name": "boundsType",
                                "description": "The three types of median deviations a bounds type can have: - LOWER_BOUND – Tests for significant deviations below the median value, - UPPER_BOUND – Tests for significant deviations above the median value, - TWO_TAILED – Tests for significant deviations in either direction from the median value.",
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "LOWER_BOUND",
                                      "UPPER_BOUND",
                                      "TWO_TAILED"
                                    ]
                                  }
                                },
                                "required": false,
                                "format": null,
                                "example": "TWO_TAILED",
                                "children": []
                              },
                              {
                                "name": "dataPoints",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "integerType",
                                  "integerType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "10",
                                "children": []
                              },
                              {
                                "name": "deviationThreshold",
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
                                "example": "2.0",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "scheduleDuration",
                "description": "Checks the total time a schedule takes to complete.",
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
                    "name": "subject",
                    "description": "A schedule resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"scheduleRid\":\"ri.scheduler.main.schedule.8843955e-37d1-4363-85eb-539833e10a41\"}",
                    "children": [
                      {
                        "name": "scheduleRid",
                        "description": "The RID of a Schedule.",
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
                        "example": "ri.scheduler.main.schedule.8843955e-37d1-4363-85eb-539833e10a41",
                        "children": []
                      }
                    ]
                  },
                  {
                    "name": "timeCheckConfig",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"timeBounds\":{\"severity\":\"MODERATE\",\"timeBounds\":{\"lowerBoundInSeconds\":3600,\"upperBoundInSeconds\":3600}},\"medianDeviation\":{\"severity\":\"MODERATE\",\"medianDeviation\":{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}}}",
                    "children": [
                      {
                        "name": "timeBounds",
                        "description": "Configuration for time bounds check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"timeBounds\":{\"lowerBoundInSeconds\":3600,\"upperBoundInSeconds\":3600}}",
                        "children": [
                          {
                            "name": "timeBounds",
                            "description": "The configuration for the range of time between which the health check is expected to succeed.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"lowerBoundInSeconds\":3600,\"upperBoundInSeconds\":3600}",
                            "children": [
                              {
                                "name": "lowerBoundInSeconds",
                                "description": null,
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
                                "example": "3600",
                                "children": []
                              },
                              {
                                "name": "upperBoundInSeconds",
                                "description": null,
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
                                "example": "3600",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "medianDeviation",
                        "description": "Configuration for median deviation check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"medianDeviation\":{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}}",
                        "children": [
                          {
                            "name": "medianDeviation",
                            "description": "The number of thresholds the build's duration differs from the median.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}",
                            "children": [
                              {
                                "name": "boundsType",
                                "description": "The three types of median deviations a bounds type can have: - LOWER_BOUND – Tests for significant deviations below the median value, - UPPER_BOUND – Tests for significant deviations above the median value, - TWO_TAILED – Tests for significant deviations in either direction from the median value.",
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "LOWER_BOUND",
                                      "UPPER_BOUND",
                                      "TWO_TAILED"
                                    ]
                                  }
                                },
                                "required": false,
                                "format": null,
                                "example": "TWO_TAILED",
                                "children": []
                              },
                              {
                                "name": "dataPoints",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "integerType",
                                  "integerType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "10",
                                "children": []
                              },
                              {
                                "name": "deviationThreshold",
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
                                "example": "2.0",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "totalColumnCount",
                "description": "Checks the total number of columns in the dataset.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "columnCountConfig",
                    "description": "Configuration for column count validation with severity settings.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"severity\":\"MODERATE\",\"expectedValue\":10}",
                    "children": [
                      {
                        "name": "expectedValue",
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
                        "example": "10",
                        "children": []
                      },
                      {
                        "name": "severity",
                        "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "MODERATE",
                              "CRITICAL"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "MODERATE",
                        "children": []
                      }
                    ]
                  }
                ]
              },
              {
                "name": "numericColumnMedian",
                "description": "Checks the median value of a numeric column.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "numericColumnCheckConfig",
                    "description": "Configuration for numeric column-based checks (such as mean or median). At least one of numericBounds or trend must be specified. Both may be provided to validate both the absolute value range and the trend behavior over time.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"numericBounds\":{\"severity\":\"MODERATE\",\"numericBounds\":{\"upperBound\":1000.0,\"lowerBound\":0.0}},\"trend\":{\"severity\":\"MODERATE\",\"differenceBounds\":{\"upperBound\":1000.0,\"lowerBound\":0.0},\"trendType\":\"NON_DECREASING\"},\"columnName\":\"amount\"}",
                    "children": [
                      {
                        "name": "columnName",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "amount",
                        "children": []
                      },
                      {
                        "name": "numericBounds",
                        "description": "Configuration for numeric bounds check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"numericBounds\":{\"upperBound\":1000.0,\"lowerBound\":0.0}}",
                        "children": [
                          {
                            "name": "numericBounds",
                            "description": "The range of numeric values a check is expected to be within.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"upperBound\":1000.0,\"lowerBound\":0.0}",
                            "children": [
                              {
                                "name": "lowerBound",
                                "description": null,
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
                                "example": "0.0",
                                "children": []
                              },
                              {
                                "name": "upperBound",
                                "description": null,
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
                                "example": "1000.0",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "trend",
                        "description": "Configuration for trend-based validation with severity settings. At least one of trendType or differenceBounds must be specified. Both may be provided to validate both the trend pattern and the magnitude of change.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"differenceBounds\":{\"upperBound\":1000.0,\"lowerBound\":0.0},\"trendType\":\"NON_DECREASING\"}",
                        "children": [
                          {
                            "name": "trendType",
                            "description": "The type of trend to validate:\n- NON_INCREASING: Values should not increase over time\n- NON_DECREASING: Values should not decrease over time\n- STRICTLY_INCREASING: Values should strictly increase over time\n- STRICTLY_DECREASING: Values should strictly decrease over time\n- CONSTANT: Values should remain constant over time",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "NON_INCREASING",
                                  "NON_DECREASING",
                                  "STRICTLY_INCREASING",
                                  "STRICTLY_DECREASING",
                                  "CONSTANT"
                                ]
                              }
                            },
                            "required": false,
                            "format": null,
                            "example": "NON_DECREASING",
                            "children": []
                          },
                          {
                            "name": "differenceBounds",
                            "description": "The range of numeric values a check is expected to be within.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": "{\"upperBound\":1000.0,\"lowerBound\":0.0}",
                            "children": [
                              {
                                "name": "lowerBound",
                                "description": null,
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
                                "example": "0.0",
                                "children": []
                              },
                              {
                                "name": "upperBound",
                                "description": null,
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
                                "example": "1000.0",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "buildDuration",
                "description": "Checks the total time a build takes to complete.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "timeCheckConfig",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"timeBounds\":{\"severity\":\"MODERATE\",\"timeBounds\":{\"lowerBoundInSeconds\":3600,\"upperBoundInSeconds\":3600}},\"medianDeviation\":{\"severity\":\"MODERATE\",\"medianDeviation\":{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}}}",
                    "children": [
                      {
                        "name": "timeBounds",
                        "description": "Configuration for time bounds check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"timeBounds\":{\"lowerBoundInSeconds\":3600,\"upperBoundInSeconds\":3600}}",
                        "children": [
                          {
                            "name": "timeBounds",
                            "description": "The configuration for the range of time between which the health check is expected to succeed.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"lowerBoundInSeconds\":3600,\"upperBoundInSeconds\":3600}",
                            "children": [
                              {
                                "name": "lowerBoundInSeconds",
                                "description": null,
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
                                "example": "3600",
                                "children": []
                              },
                              {
                                "name": "upperBoundInSeconds",
                                "description": null,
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
                                "example": "3600",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "medianDeviation",
                        "description": "Configuration for median deviation check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"medianDeviation\":{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}}",
                        "children": [
                          {
                            "name": "medianDeviation",
                            "description": "The number of thresholds the build's duration differs from the median.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}",
                            "children": [
                              {
                                "name": "boundsType",
                                "description": "The three types of median deviations a bounds type can have: - LOWER_BOUND – Tests for significant deviations below the median value, - UPPER_BOUND – Tests for significant deviations above the median value, - TWO_TAILED – Tests for significant deviations in either direction from the median value.",
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "LOWER_BOUND",
                                      "UPPER_BOUND",
                                      "TWO_TAILED"
                                    ]
                                  }
                                },
                                "required": false,
                                "format": null,
                                "example": "TWO_TAILED",
                                "children": []
                              },
                              {
                                "name": "dataPoints",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "integerType",
                                  "integerType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "10",
                                "children": []
                              },
                              {
                                "name": "deviationThreshold",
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
                                "example": "2.0",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "schemaComparison",
                "description": "Checks the dataset schema against an expected schema.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "schemaComparisonConfig",
                    "description": "Configuration for schema comparison validation with severity settings.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"severity\":\"MODERATE\",\"schemaComparisonType\":\"EXACT_MATCH_ORDERED_COLUMNS\",\"expectedSchema\":{\"columns\":[{\"columnType\":\"ARRAY\",\"name\":\"column\"}]}}",
                    "children": [
                      {
                        "name": "expectedSchema",
                        "description": "Information about a dataset schema including all columns.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "{\"columns\":[{\"columnType\":\"ARRAY\",\"name\":\"column\"}]}",
                        "children": [
                          {
                            "name": "columns",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "ColumnInfo",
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
                                "name": "ColumnInfo",
                                "description": "Information about a column including its name and type.",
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
                                    "example": "column",
                                    "children": []
                                  },
                                  {
                                    "name": "columnType",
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
                                    "required": false,
                                    "format": null,
                                    "example": "ARRAY",
                                    "children": []
                                  }
                                ]
                              }
                            ]
                          }
                        ]
                      },
                      {
                        "name": "schemaComparisonType",
                        "description": "The type of schema comparison to perform:\n- EXACT_MATCH_ORDERED_COLUMNS: Schemas must have identical columns in the same order.\n- EXACT_MATCH_UNORDERED_COLUMNS: Schemas must have identical columns but order doesn't matter.\n- COLUMN_ADDITIONS_ALLOWED: Expected schema columns must be present, additional columns are allowed and \n  missing column types are ignored.\n- COLUMN_ADDITIONS_ALLOWED_STRICT: Expected schema columns must be present, additional columns are allowed. \n  Both expected and actual columns must specify types and they must match exactly.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "EXACT_MATCH_ORDERED_COLUMNS",
                              "EXACT_MATCH_UNORDERED_COLUMNS",
                              "COLUMN_ADDITIONS_ALLOWED",
                              "COLUMN_ADDITIONS_ALLOWED_STRICT"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "EXACT_MATCH_ORDERED_COLUMNS",
                        "children": []
                      },
                      {
                        "name": "severity",
                        "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "MODERATE",
                              "CRITICAL"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "MODERATE",
                        "children": []
                      }
                    ]
                  }
                ]
              },
              {
                "name": "primaryKey",
                "description": "Checks the uniqueness and non-null values of one or more columns (primary key constraint).",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "primaryKeyConfig",
                    "description": "Configuration for primary key validation with severity settings.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"severity\":\"MODERATE\",\"columnNames\":[\"user_id\",\"account_id\"]}",
                    "children": [
                      {
                        "name": "columnNames",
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
                        "required": false,
                        "format": null,
                        "example": "[\"user_id\",\"account_id\"]",
                        "children": [
                          {
                            "name": "ColumnName",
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
                        "name": "severity",
                        "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "MODERATE",
                              "CRITICAL"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "MODERATE",
                        "children": []
                      }
                    ]
                  }
                ]
              }
            ]
          },
          {
            "name": "intent",
            "description": "A note about why the Check was set up.\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": null,
            "example": "Check to ensure builds are passing.",
            "children": []
          }
        ]
      },
      "example": "{\"intent\":\"Check to ensure builds are passing.\"}"
    },
    "response": {
      "body": {
        "name": "Check",
        "description": "The created Check",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"updatedTime\":\"2024-09-25T17:29:35.974Z\",\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"groups\":[\"ri.data-health.main.check-group.08e376a8-607d-4f44-b8dd-b4587be6ce9b\"],\"rid\":\"ri.data-health.main.check.8e27b13a-e21b-4232-ae1b-76ccf5ff42b3\",\"intent\":\"Check to ensure builds are passing.\"}",
        "children": [
          {
            "name": "rid",
            "description": "The unique resource identifier (RID) of a Data Health Check.",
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
            "example": "ri.data-health.main.check.8e27b13a-e21b-4232-ae1b-76ccf5ff42b3",
            "children": []
          },
          {
            "name": "groups",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "CheckGroupRid",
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
                "name": "CheckGroupRid",
                "description": "The unique resource identifier (RID) of a CheckGroup.",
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
            "name": "config",
            "description": "Configuration of a check.\n",
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "numericColumnRange": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "jobStatus": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "numericColumnMean": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "dateColumnRange": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "jobDuration": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "approximateUniquePercentage": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "buildStatus": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "columnType": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "allowedColumnValues": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "timeSinceLastUpdated": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "scheduleStatus": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "nullPercentage": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "scheduleDuration": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "totalColumnCount": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "numericColumnMedian": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "buildDuration": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "schemaComparison": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "primaryKey": {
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
                "name": "numericColumnRange",
                "description": "Checks that values in a numeric column fall within a specified range.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "columnName",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "column",
                    "children": []
                  },
                  {
                    "name": "numericBoundsConfig",
                    "description": "Configuration for numeric bounds check with severity settings.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"severity\":\"MODERATE\",\"numericBounds\":{\"upperBound\":1000.0,\"lowerBound\":0.0}}",
                    "children": [
                      {
                        "name": "numericBounds",
                        "description": "The range of numeric values a check is expected to be within.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "{\"upperBound\":1000.0,\"lowerBound\":0.0}",
                        "children": [
                          {
                            "name": "lowerBound",
                            "description": null,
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
                            "example": "0.0",
                            "children": []
                          },
                          {
                            "name": "upperBound",
                            "description": null,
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
                            "example": "1000.0",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "severity",
                        "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "MODERATE",
                              "CRITICAL"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "MODERATE",
                        "children": []
                      }
                    ]
                  }
                ]
              },
              {
                "name": "jobStatus",
                "description": "Checks the status of the most recent job run on the dataset.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "statusCheckConfig",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"severity\":\"MODERATE\",\"escalationConfig\":{\"timeIntervalInSeconds\":30,\"failuresToCritical\":1}}",
                    "children": [
                      {
                        "name": "severity",
                        "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "MODERATE",
                              "CRITICAL"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "MODERATE",
                        "children": []
                      },
                      {
                        "name": "escalationConfig",
                        "description": "The configuration for when the severity of the failing health check should be escalated to CRITICAL – after a given number of failures, possibly within a time interval.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"timeIntervalInSeconds\":30,\"failuresToCritical\":1}",
                        "children": [
                          {
                            "name": "failuresToCritical",
                            "description": null,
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
                            "name": "timeIntervalInSeconds",
                            "description": null,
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
                            "example": "30",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "numericColumnMean",
                "description": "Checks the mean value of a numeric column.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "numericColumnCheckConfig",
                    "description": "Configuration for numeric column-based checks (such as mean or median). At least one of numericBounds or trend must be specified. Both may be provided to validate both the absolute value range and the trend behavior over time.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"numericBounds\":{\"severity\":\"MODERATE\",\"numericBounds\":{\"upperBound\":1000.0,\"lowerBound\":0.0}},\"trend\":{\"severity\":\"MODERATE\",\"differenceBounds\":{\"upperBound\":1000.0,\"lowerBound\":0.0},\"trendType\":\"NON_DECREASING\"},\"columnName\":\"amount\"}",
                    "children": [
                      {
                        "name": "columnName",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "amount",
                        "children": []
                      },
                      {
                        "name": "numericBounds",
                        "description": "Configuration for numeric bounds check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"numericBounds\":{\"upperBound\":1000.0,\"lowerBound\":0.0}}",
                        "children": [
                          {
                            "name": "numericBounds",
                            "description": "The range of numeric values a check is expected to be within.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"upperBound\":1000.0,\"lowerBound\":0.0}",
                            "children": [
                              {
                                "name": "lowerBound",
                                "description": null,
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
                                "example": "0.0",
                                "children": []
                              },
                              {
                                "name": "upperBound",
                                "description": null,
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
                                "example": "1000.0",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "trend",
                        "description": "Configuration for trend-based validation with severity settings. At least one of trendType or differenceBounds must be specified. Both may be provided to validate both the trend pattern and the magnitude of change.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"differenceBounds\":{\"upperBound\":1000.0,\"lowerBound\":0.0},\"trendType\":\"NON_DECREASING\"}",
                        "children": [
                          {
                            "name": "trendType",
                            "description": "The type of trend to validate:\n- NON_INCREASING: Values should not increase over time\n- NON_DECREASING: Values should not decrease over time\n- STRICTLY_INCREASING: Values should strictly increase over time\n- STRICTLY_DECREASING: Values should strictly decrease over time\n- CONSTANT: Values should remain constant over time",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "NON_INCREASING",
                                  "NON_DECREASING",
                                  "STRICTLY_INCREASING",
                                  "STRICTLY_DECREASING",
                                  "CONSTANT"
                                ]
                              }
                            },
                            "required": false,
                            "format": null,
                            "example": "NON_DECREASING",
                            "children": []
                          },
                          {
                            "name": "differenceBounds",
                            "description": "The range of numeric values a check is expected to be within.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": "{\"upperBound\":1000.0,\"lowerBound\":0.0}",
                            "children": [
                              {
                                "name": "lowerBound",
                                "description": null,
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
                                "example": "0.0",
                                "children": []
                              },
                              {
                                "name": "upperBound",
                                "description": null,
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
                                "example": "1000.0",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "dateColumnRange",
                "description": "Checks that values in a date column fall within a specified range.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "columnName",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "column",
                    "children": []
                  },
                  {
                    "name": "dateBoundsConfig",
                    "description": "Configuration for date bounds check with severity settings.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"severity\":\"MODERATE\",\"dateBounds\":{\"upperBound\":\"2024-12-31T23:59:59Z\",\"lowerBound\":\"2024-01-01T00:00:00Z\"}}",
                    "children": [
                      {
                        "name": "dateBounds",
                        "description": "The range of date values a check is expected to be within.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "{\"upperBound\":\"2024-12-31T23:59:59Z\",\"lowerBound\":\"2024-01-01T00:00:00Z\"}",
                        "children": [
                          {
                            "name": "lowerBound",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": false,
                            "format": {
                              "type": "dateTimeFormat",
                              "dateTimeFormat": {}
                            },
                            "example": "2024-01-01T00:00:00Z",
                            "children": []
                          },
                          {
                            "name": "upperBound",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": false,
                            "format": {
                              "type": "dateTimeFormat",
                              "dateTimeFormat": {}
                            },
                            "example": "2024-12-31T23:59:59Z",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "severity",
                        "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "MODERATE",
                              "CRITICAL"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "MODERATE",
                        "children": []
                      }
                    ]
                  }
                ]
              },
              {
                "name": "jobDuration",
                "description": "Checks the total time a job takes to complete.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "timeCheckConfig",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"timeBounds\":{\"severity\":\"MODERATE\",\"timeBounds\":{\"lowerBoundInSeconds\":3600,\"upperBoundInSeconds\":3600}},\"medianDeviation\":{\"severity\":\"MODERATE\",\"medianDeviation\":{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}}}",
                    "children": [
                      {
                        "name": "timeBounds",
                        "description": "Configuration for time bounds check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"timeBounds\":{\"lowerBoundInSeconds\":3600,\"upperBoundInSeconds\":3600}}",
                        "children": [
                          {
                            "name": "timeBounds",
                            "description": "The configuration for the range of time between which the health check is expected to succeed.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"lowerBoundInSeconds\":3600,\"upperBoundInSeconds\":3600}",
                            "children": [
                              {
                                "name": "lowerBoundInSeconds",
                                "description": null,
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
                                "example": "3600",
                                "children": []
                              },
                              {
                                "name": "upperBoundInSeconds",
                                "description": null,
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
                                "example": "3600",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "medianDeviation",
                        "description": "Configuration for median deviation check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"medianDeviation\":{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}}",
                        "children": [
                          {
                            "name": "medianDeviation",
                            "description": "The number of thresholds the build's duration differs from the median.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}",
                            "children": [
                              {
                                "name": "boundsType",
                                "description": "The three types of median deviations a bounds type can have: - LOWER_BOUND – Tests for significant deviations below the median value, - UPPER_BOUND – Tests for significant deviations above the median value, - TWO_TAILED – Tests for significant deviations in either direction from the median value.",
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "LOWER_BOUND",
                                      "UPPER_BOUND",
                                      "TWO_TAILED"
                                    ]
                                  }
                                },
                                "required": false,
                                "format": null,
                                "example": "TWO_TAILED",
                                "children": []
                              },
                              {
                                "name": "dataPoints",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "integerType",
                                  "integerType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "10",
                                "children": []
                              },
                              {
                                "name": "deviationThreshold",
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
                                "example": "2.0",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "approximateUniquePercentage",
                "description": "Checks the approximate percentage of unique values in a specific column.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "percentageCheckConfig",
                    "description": "Configuration for percentage-based checks (such as null percentage).",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"medianDeviation\":{\"severity\":\"MODERATE\",\"medianDeviation\":{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}},\"percentageBounds\":{\"severity\":\"MODERATE\",\"percentageBounds\":{\"upperBoundPercentage\":50.0,\"lowerBoundPercentage\":50.0}},\"columnName\":\"user_id\"}",
                    "children": [
                      {
                        "name": "columnName",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "user_id",
                        "children": []
                      },
                      {
                        "name": "percentageBounds",
                        "description": "Configuration for percentage bounds check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"percentageBounds\":{\"upperBoundPercentage\":50.0,\"lowerBoundPercentage\":50.0}}",
                        "children": [
                          {
                            "name": "percentageBounds",
                            "description": "The configuration for the range of percentage values between which the health check is expected to succeed.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"upperBoundPercentage\":50.0,\"lowerBoundPercentage\":50.0}",
                            "children": [
                              {
                                "name": "lowerBoundPercentage",
                                "description": "A percentage value in the range 0.0 to 100.0.\n\nValidation rules:\n * must be greater than or equal to 0.0\n * must be less than or equal to 100.0",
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
                                "example": "50.0",
                                "children": []
                              },
                              {
                                "name": "upperBoundPercentage",
                                "description": "A percentage value in the range 0.0 to 100.0.\n\nValidation rules:\n * must be greater than or equal to 0.0\n * must be less than or equal to 100.0",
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
                                "example": "50.0",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "medianDeviation",
                        "description": "Configuration for median deviation check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"medianDeviation\":{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}}",
                        "children": [
                          {
                            "name": "medianDeviation",
                            "description": "The number of thresholds the build's duration differs from the median.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}",
                            "children": [
                              {
                                "name": "boundsType",
                                "description": "The three types of median deviations a bounds type can have: - LOWER_BOUND – Tests for significant deviations below the median value, - UPPER_BOUND – Tests for significant deviations above the median value, - TWO_TAILED – Tests for significant deviations in either direction from the median value.",
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "LOWER_BOUND",
                                      "UPPER_BOUND",
                                      "TWO_TAILED"
                                    ]
                                  }
                                },
                                "required": false,
                                "format": null,
                                "example": "TWO_TAILED",
                                "children": []
                              },
                              {
                                "name": "dataPoints",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "integerType",
                                  "integerType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "10",
                                "children": []
                              },
                              {
                                "name": "deviationThreshold",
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
                                "example": "2.0",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "buildStatus",
                "description": "Checks the status of the most recent build of the dataset.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "statusCheckConfig",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"severity\":\"MODERATE\",\"escalationConfig\":{\"timeIntervalInSeconds\":30,\"failuresToCritical\":1}}",
                    "children": [
                      {
                        "name": "severity",
                        "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "MODERATE",
                              "CRITICAL"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "MODERATE",
                        "children": []
                      },
                      {
                        "name": "escalationConfig",
                        "description": "The configuration for when the severity of the failing health check should be escalated to CRITICAL – after a given number of failures, possibly within a time interval.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"timeIntervalInSeconds\":30,\"failuresToCritical\":1}",
                        "children": [
                          {
                            "name": "failuresToCritical",
                            "description": null,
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
                            "name": "timeIntervalInSeconds",
                            "description": null,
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
                            "example": "30",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "columnType",
                "description": "Checks the existence and optionally the type of a specific column.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "columnTypeConfig",
                    "description": "Configuration for column type validation with severity settings.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"severity\":\"MODERATE\",\"expectedType\":\"STRING\",\"columnName\":\"user_id\"}",
                    "children": [
                      {
                        "name": "columnName",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "user_id",
                        "children": []
                      },
                      {
                        "name": "expectedType",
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
                        "required": false,
                        "format": null,
                        "example": "STRING",
                        "children": []
                      },
                      {
                        "name": "severity",
                        "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "MODERATE",
                              "CRITICAL"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "MODERATE",
                        "children": []
                      }
                    ]
                  }
                ]
              },
              {
                "name": "allowedColumnValues",
                "description": "Checks that values in a column are within an allowed set of values.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "columnName",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "status",
                    "children": []
                  },
                  {
                    "name": "allowedValues",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "ColumnValue",
                        "listItemType": {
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
                              "string": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "numeric": {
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
                        "name": "ColumnValue",
                        "description": "A column value that can be of different types.",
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
                              "string": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "numeric": {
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
                            "name": "date",
                            "description": "A date column value.",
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
                                "example": "2024-01-01T00:00:00Z",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "boolean",
                            "description": "A boolean column value.",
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
                                "example": "true",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "string",
                            "description": "A string column value.",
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
                                "example": "approved",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "numeric",
                            "description": "A numeric column value.",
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
                                "example": "42.0",
                                "children": []
                              }
                            ]
                          }
                        ]
                      }
                    ]
                  },
                  {
                    "name": "allowNull",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "booleanType",
                      "booleanType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "true",
                    "children": []
                  },
                  {
                    "name": "severity",
                    "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "MODERATE",
                          "CRITICAL"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "MODERATE",
                    "children": []
                  }
                ]
              },
              {
                "name": "timeSinceLastUpdated",
                "description": "Checks the total time since the dataset has updated.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "timeCheckConfig",
                    "description": "Defines the configuration of a transaction-based time check.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"timeBounds\":{\"severity\":\"MODERATE\",\"timeBounds\":{\"lowerBoundInSeconds\":3600,\"upperBoundInSeconds\":3600}},\"medianDeviation\":{\"severity\":\"MODERATE\",\"medianDeviation\":{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}}}",
                    "children": [
                      {
                        "name": "timeBounds",
                        "description": "Configuration for time bounds check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"timeBounds\":{\"lowerBoundInSeconds\":3600,\"upperBoundInSeconds\":3600}}",
                        "children": [
                          {
                            "name": "timeBounds",
                            "description": "The configuration for the range of time between which the health check is expected to succeed.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"lowerBoundInSeconds\":3600,\"upperBoundInSeconds\":3600}",
                            "children": [
                              {
                                "name": "lowerBoundInSeconds",
                                "description": null,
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
                                "example": "3600",
                                "children": []
                              },
                              {
                                "name": "upperBoundInSeconds",
                                "description": null,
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
                                "example": "3600",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "medianDeviation",
                        "description": "Configuration for median deviation check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"medianDeviation\":{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}}",
                        "children": [
                          {
                            "name": "medianDeviation",
                            "description": "The number of thresholds the build's duration differs from the median.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}",
                            "children": [
                              {
                                "name": "boundsType",
                                "description": "The three types of median deviations a bounds type can have: - LOWER_BOUND – Tests for significant deviations below the median value, - UPPER_BOUND – Tests for significant deviations above the median value, - TWO_TAILED – Tests for significant deviations in either direction from the median value.",
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "LOWER_BOUND",
                                      "UPPER_BOUND",
                                      "TWO_TAILED"
                                    ]
                                  }
                                },
                                "required": false,
                                "format": null,
                                "example": "TWO_TAILED",
                                "children": []
                              },
                              {
                                "name": "dataPoints",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "integerType",
                                  "integerType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "10",
                                "children": []
                              },
                              {
                                "name": "deviationThreshold",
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
                                "example": "2.0",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "ignoreEmptyTransactions",
                        "description": "Whether empty transactions should be ignored when calculating time since last updated. If true (default), only transactions with actual data changes are considered.",
                        "generalDescription": null,
                        "type": {
                          "type": "booleanType",
                          "booleanType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "",
                        "children": []
                      }
                    ]
                  }
                ]
              },
              {
                "name": "scheduleStatus",
                "description": "Checks the status of the most recent schedule run.",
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
                    "name": "subject",
                    "description": "A schedule resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"scheduleRid\":\"ri.scheduler.main.schedule.8843955e-37d1-4363-85eb-539833e10a41\"}",
                    "children": [
                      {
                        "name": "scheduleRid",
                        "description": "The RID of a Schedule.",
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
                        "example": "ri.scheduler.main.schedule.8843955e-37d1-4363-85eb-539833e10a41",
                        "children": []
                      }
                    ]
                  },
                  {
                    "name": "statusCheckConfig",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"severity\":\"MODERATE\",\"escalationConfig\":{\"timeIntervalInSeconds\":30,\"failuresToCritical\":1}}",
                    "children": [
                      {
                        "name": "severity",
                        "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "MODERATE",
                              "CRITICAL"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "MODERATE",
                        "children": []
                      },
                      {
                        "name": "escalationConfig",
                        "description": "The configuration for when the severity of the failing health check should be escalated to CRITICAL – after a given number of failures, possibly within a time interval.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"timeIntervalInSeconds\":30,\"failuresToCritical\":1}",
                        "children": [
                          {
                            "name": "failuresToCritical",
                            "description": null,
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
                            "name": "timeIntervalInSeconds",
                            "description": null,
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
                            "example": "30",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "nullPercentage",
                "description": "Checks the percentage of null values in a specific column.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "percentageCheckConfig",
                    "description": "Configuration for percentage-based checks (such as null percentage).",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"medianDeviation\":{\"severity\":\"MODERATE\",\"medianDeviation\":{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}},\"percentageBounds\":{\"severity\":\"MODERATE\",\"percentageBounds\":{\"upperBoundPercentage\":50.0,\"lowerBoundPercentage\":50.0}},\"columnName\":\"user_id\"}",
                    "children": [
                      {
                        "name": "columnName",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "user_id",
                        "children": []
                      },
                      {
                        "name": "percentageBounds",
                        "description": "Configuration for percentage bounds check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"percentageBounds\":{\"upperBoundPercentage\":50.0,\"lowerBoundPercentage\":50.0}}",
                        "children": [
                          {
                            "name": "percentageBounds",
                            "description": "The configuration for the range of percentage values between which the health check is expected to succeed.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"upperBoundPercentage\":50.0,\"lowerBoundPercentage\":50.0}",
                            "children": [
                              {
                                "name": "lowerBoundPercentage",
                                "description": "A percentage value in the range 0.0 to 100.0.\n\nValidation rules:\n * must be greater than or equal to 0.0\n * must be less than or equal to 100.0",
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
                                "example": "50.0",
                                "children": []
                              },
                              {
                                "name": "upperBoundPercentage",
                                "description": "A percentage value in the range 0.0 to 100.0.\n\nValidation rules:\n * must be greater than or equal to 0.0\n * must be less than or equal to 100.0",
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
                                "example": "50.0",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "medianDeviation",
                        "description": "Configuration for median deviation check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"medianDeviation\":{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}}",
                        "children": [
                          {
                            "name": "medianDeviation",
                            "description": "The number of thresholds the build's duration differs from the median.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}",
                            "children": [
                              {
                                "name": "boundsType",
                                "description": "The three types of median deviations a bounds type can have: - LOWER_BOUND – Tests for significant deviations below the median value, - UPPER_BOUND – Tests for significant deviations above the median value, - TWO_TAILED – Tests for significant deviations in either direction from the median value.",
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "LOWER_BOUND",
                                      "UPPER_BOUND",
                                      "TWO_TAILED"
                                    ]
                                  }
                                },
                                "required": false,
                                "format": null,
                                "example": "TWO_TAILED",
                                "children": []
                              },
                              {
                                "name": "dataPoints",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "integerType",
                                  "integerType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "10",
                                "children": []
                              },
                              {
                                "name": "deviationThreshold",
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
                                "example": "2.0",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "scheduleDuration",
                "description": "Checks the total time a schedule takes to complete.",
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
                    "name": "subject",
                    "description": "A schedule resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"scheduleRid\":\"ri.scheduler.main.schedule.8843955e-37d1-4363-85eb-539833e10a41\"}",
                    "children": [
                      {
                        "name": "scheduleRid",
                        "description": "The RID of a Schedule.",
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
                        "example": "ri.scheduler.main.schedule.8843955e-37d1-4363-85eb-539833e10a41",
                        "children": []
                      }
                    ]
                  },
                  {
                    "name": "timeCheckConfig",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"timeBounds\":{\"severity\":\"MODERATE\",\"timeBounds\":{\"lowerBoundInSeconds\":3600,\"upperBoundInSeconds\":3600}},\"medianDeviation\":{\"severity\":\"MODERATE\",\"medianDeviation\":{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}}}",
                    "children": [
                      {
                        "name": "timeBounds",
                        "description": "Configuration for time bounds check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"timeBounds\":{\"lowerBoundInSeconds\":3600,\"upperBoundInSeconds\":3600}}",
                        "children": [
                          {
                            "name": "timeBounds",
                            "description": "The configuration for the range of time between which the health check is expected to succeed.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"lowerBoundInSeconds\":3600,\"upperBoundInSeconds\":3600}",
                            "children": [
                              {
                                "name": "lowerBoundInSeconds",
                                "description": null,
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
                                "example": "3600",
                                "children": []
                              },
                              {
                                "name": "upperBoundInSeconds",
                                "description": null,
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
                                "example": "3600",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "medianDeviation",
                        "description": "Configuration for median deviation check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"medianDeviation\":{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}}",
                        "children": [
                          {
                            "name": "medianDeviation",
                            "description": "The number of thresholds the build's duration differs from the median.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}",
                            "children": [
                              {
                                "name": "boundsType",
                                "description": "The three types of median deviations a bounds type can have: - LOWER_BOUND – Tests for significant deviations below the median value, - UPPER_BOUND – Tests for significant deviations above the median value, - TWO_TAILED – Tests for significant deviations in either direction from the median value.",
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "LOWER_BOUND",
                                      "UPPER_BOUND",
                                      "TWO_TAILED"
                                    ]
                                  }
                                },
                                "required": false,
                                "format": null,
                                "example": "TWO_TAILED",
                                "children": []
                              },
                              {
                                "name": "dataPoints",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "integerType",
                                  "integerType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "10",
                                "children": []
                              },
                              {
                                "name": "deviationThreshold",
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
                                "example": "2.0",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "totalColumnCount",
                "description": "Checks the total number of columns in the dataset.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "columnCountConfig",
                    "description": "Configuration for column count validation with severity settings.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"severity\":\"MODERATE\",\"expectedValue\":10}",
                    "children": [
                      {
                        "name": "expectedValue",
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
                        "example": "10",
                        "children": []
                      },
                      {
                        "name": "severity",
                        "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "MODERATE",
                              "CRITICAL"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "MODERATE",
                        "children": []
                      }
                    ]
                  }
                ]
              },
              {
                "name": "numericColumnMedian",
                "description": "Checks the median value of a numeric column.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "numericColumnCheckConfig",
                    "description": "Configuration for numeric column-based checks (such as mean or median). At least one of numericBounds or trend must be specified. Both may be provided to validate both the absolute value range and the trend behavior over time.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"numericBounds\":{\"severity\":\"MODERATE\",\"numericBounds\":{\"upperBound\":1000.0,\"lowerBound\":0.0}},\"trend\":{\"severity\":\"MODERATE\",\"differenceBounds\":{\"upperBound\":1000.0,\"lowerBound\":0.0},\"trendType\":\"NON_DECREASING\"},\"columnName\":\"amount\"}",
                    "children": [
                      {
                        "name": "columnName",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "amount",
                        "children": []
                      },
                      {
                        "name": "numericBounds",
                        "description": "Configuration for numeric bounds check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"numericBounds\":{\"upperBound\":1000.0,\"lowerBound\":0.0}}",
                        "children": [
                          {
                            "name": "numericBounds",
                            "description": "The range of numeric values a check is expected to be within.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"upperBound\":1000.0,\"lowerBound\":0.0}",
                            "children": [
                              {
                                "name": "lowerBound",
                                "description": null,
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
                                "example": "0.0",
                                "children": []
                              },
                              {
                                "name": "upperBound",
                                "description": null,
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
                                "example": "1000.0",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "trend",
                        "description": "Configuration for trend-based validation with severity settings. At least one of trendType or differenceBounds must be specified. Both may be provided to validate both the trend pattern and the magnitude of change.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"differenceBounds\":{\"upperBound\":1000.0,\"lowerBound\":0.0},\"trendType\":\"NON_DECREASING\"}",
                        "children": [
                          {
                            "name": "trendType",
                            "description": "The type of trend to validate:\n- NON_INCREASING: Values should not increase over time\n- NON_DECREASING: Values should not decrease over time\n- STRICTLY_INCREASING: Values should strictly increase over time\n- STRICTLY_DECREASING: Values should strictly decrease over time\n- CONSTANT: Values should remain constant over time",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "NON_INCREASING",
                                  "NON_DECREASING",
                                  "STRICTLY_INCREASING",
                                  "STRICTLY_DECREASING",
                                  "CONSTANT"
                                ]
                              }
                            },
                            "required": false,
                            "format": null,
                            "example": "NON_DECREASING",
                            "children": []
                          },
                          {
                            "name": "differenceBounds",
                            "description": "The range of numeric values a check is expected to be within.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": "{\"upperBound\":1000.0,\"lowerBound\":0.0}",
                            "children": [
                              {
                                "name": "lowerBound",
                                "description": null,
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
                                "example": "0.0",
                                "children": []
                              },
                              {
                                "name": "upperBound",
                                "description": null,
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
                                "example": "1000.0",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "buildDuration",
                "description": "Checks the total time a build takes to complete.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "timeCheckConfig",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"timeBounds\":{\"severity\":\"MODERATE\",\"timeBounds\":{\"lowerBoundInSeconds\":3600,\"upperBoundInSeconds\":3600}},\"medianDeviation\":{\"severity\":\"MODERATE\",\"medianDeviation\":{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}}}",
                    "children": [
                      {
                        "name": "timeBounds",
                        "description": "Configuration for time bounds check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"timeBounds\":{\"lowerBoundInSeconds\":3600,\"upperBoundInSeconds\":3600}}",
                        "children": [
                          {
                            "name": "timeBounds",
                            "description": "The configuration for the range of time between which the health check is expected to succeed.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"lowerBoundInSeconds\":3600,\"upperBoundInSeconds\":3600}",
                            "children": [
                              {
                                "name": "lowerBoundInSeconds",
                                "description": null,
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
                                "example": "3600",
                                "children": []
                              },
                              {
                                "name": "upperBoundInSeconds",
                                "description": null,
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
                                "example": "3600",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "medianDeviation",
                        "description": "Configuration for median deviation check with severity settings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"severity\":\"MODERATE\",\"medianDeviation\":{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}}",
                        "children": [
                          {
                            "name": "medianDeviation",
                            "description": "The number of thresholds the build's duration differs from the median.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"deviationThreshold\":2.0,\"dataPoints\":10,\"boundsType\":\"TWO_TAILED\"}",
                            "children": [
                              {
                                "name": "boundsType",
                                "description": "The three types of median deviations a bounds type can have: - LOWER_BOUND – Tests for significant deviations below the median value, - UPPER_BOUND – Tests for significant deviations above the median value, - TWO_TAILED – Tests for significant deviations in either direction from the median value.",
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "LOWER_BOUND",
                                      "UPPER_BOUND",
                                      "TWO_TAILED"
                                    ]
                                  }
                                },
                                "required": false,
                                "format": null,
                                "example": "TWO_TAILED",
                                "children": []
                              },
                              {
                                "name": "dataPoints",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "integerType",
                                  "integerType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "10",
                                "children": []
                              },
                              {
                                "name": "deviationThreshold",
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
                                "example": "2.0",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "severity",
                            "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MODERATE",
                                  "CRITICAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "MODERATE",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "schemaComparison",
                "description": "Checks the dataset schema against an expected schema.",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "schemaComparisonConfig",
                    "description": "Configuration for schema comparison validation with severity settings.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"severity\":\"MODERATE\",\"schemaComparisonType\":\"EXACT_MATCH_ORDERED_COLUMNS\",\"expectedSchema\":{\"columns\":[{\"columnType\":\"ARRAY\",\"name\":\"column\"}]}}",
                    "children": [
                      {
                        "name": "expectedSchema",
                        "description": "Information about a dataset schema including all columns.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "{\"columns\":[{\"columnType\":\"ARRAY\",\"name\":\"column\"}]}",
                        "children": [
                          {
                            "name": "columns",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "ColumnInfo",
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
                                "name": "ColumnInfo",
                                "description": "Information about a column including its name and type.",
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
                                    "example": "column",
                                    "children": []
                                  },
                                  {
                                    "name": "columnType",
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
                                    "required": false,
                                    "format": null,
                                    "example": "ARRAY",
                                    "children": []
                                  }
                                ]
                              }
                            ]
                          }
                        ]
                      },
                      {
                        "name": "schemaComparisonType",
                        "description": "The type of schema comparison to perform:\n- EXACT_MATCH_ORDERED_COLUMNS: Schemas must have identical columns in the same order.\n- EXACT_MATCH_UNORDERED_COLUMNS: Schemas must have identical columns but order doesn't matter.\n- COLUMN_ADDITIONS_ALLOWED: Expected schema columns must be present, additional columns are allowed and \n  missing column types are ignored.\n- COLUMN_ADDITIONS_ALLOWED_STRICT: Expected schema columns must be present, additional columns are allowed. \n  Both expected and actual columns must specify types and they must match exactly.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "EXACT_MATCH_ORDERED_COLUMNS",
                              "EXACT_MATCH_UNORDERED_COLUMNS",
                              "COLUMN_ADDITIONS_ALLOWED",
                              "COLUMN_ADDITIONS_ALLOWED_STRICT"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "EXACT_MATCH_ORDERED_COLUMNS",
                        "children": []
                      },
                      {
                        "name": "severity",
                        "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "MODERATE",
                              "CRITICAL"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "MODERATE",
                        "children": []
                      }
                    ]
                  }
                ]
              },
              {
                "name": "primaryKey",
                "description": "Checks the uniqueness and non-null values of one or more columns (primary key constraint).",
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
                    "name": "subject",
                    "description": "A dataset resource type.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"branchId\":\"master\"}",
                    "children": [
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
                        "name": "branchId",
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
                    ]
                  },
                  {
                    "name": "primaryKeyConfig",
                    "description": "Configuration for primary key validation with severity settings.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"severity\":\"MODERATE\",\"columnNames\":[\"user_id\",\"account_id\"]}",
                    "children": [
                      {
                        "name": "columnNames",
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
                        "required": false,
                        "format": null,
                        "example": "[\"user_id\",\"account_id\"]",
                        "children": [
                          {
                            "name": "ColumnName",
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
                        "name": "severity",
                        "description": "The severity level of the check. Possible values are MODERATE or CRITICAL.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "MODERATE",
                              "CRITICAL"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "MODERATE",
                        "children": []
                      }
                    ]
                  }
                ]
              }
            ]
          },
          {
            "name": "intent",
            "description": "A note about why the Check was set up.\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": null,
            "example": "Check to ensure builds are passing.",
            "children": []
          },
          {
            "name": "createdBy",
            "description": "The user that created the Check.",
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
            "example": "f05f8da4-b84c-4fca-9c77-8af0b13d11de",
            "children": []
          },
          {
            "name": "updatedTime",
            "description": "The timestamp when the Check was last updated.",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": {
              "type": "dateTimeFormat",
              "dateTimeFormat": {}
            },
            "example": "2024-09-25T17:29:35.974Z",
            "children": []
          }
        ]
      },
      "example": "{\"updatedTime\":\"2024-09-25T17:29:35.974Z\",\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"groups\":[\"ri.data-health.main.check-group.08e376a8-607d-4f44-b8dd-b4587be6ce9b\"],\"rid\":\"ri.data-health.main.check.8e27b13a-e21b-4232-ae1b-76ccf5ff42b3\",\"intent\":\"Check to ensure builds are passing.\"}"
    },
    "errorResponses": [
      {
        "name": "CheckAlreadyExists",
        "errorCode": "CONFLICT",
        "description": "A check of the given type for the given subject(s) already exists. The conflicting check will be returned\nif the provided token has permission to view it.\n",
        "parameters": [
          "conflictingCheck"
        ]
      },
      {
        "name": "InvalidTimeCheckConfig",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The TimeCheckConfig is invalid. It must contain at least one of timeBounds or medianDeviation.\n",
        "parameters": []
      },
      {
        "name": "InvalidPercentageCheckConfig",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The PercentageCheckConfig is invalid. It must contain at least one of percentageBounds or medianDeviation.\n",
        "parameters": []
      },
      {
        "name": "InvalidNumericColumnCheckConfig",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The NumericColumnCheckConfig is invalid. It must contain at least one of numericBounds or trend.\n",
        "parameters": []
      },
      {
        "name": "InvalidTrendConfig",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The TrendConfig is invalid. It must contain at least one of trendType or differenceBounds.\n",
        "parameters": []
      },
      {
        "name": "InvalidTransactionTimeCheckConfig",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The TransactionTimeCheckConfig is invalid. It must contain at least one of timeBounds or medianDeviation.\n",
        "parameters": []
      },
      {
        "name": "CheckTypeNotSupported",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The type of the requested check is not yet supported in the Platform API.\n",
        "parameters": [
          "checkType"
        ]
      },
      {
        "name": "CreateCheckPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not create the Check.",
        "parameters": []
      }
    ]
  }
}
```
