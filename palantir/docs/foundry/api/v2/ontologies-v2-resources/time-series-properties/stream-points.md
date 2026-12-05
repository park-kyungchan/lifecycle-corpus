---
title: "Stream Points"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/time-series-properties/stream-points/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Stream Points

`POST /api/v2/ontologies/{ontology}/objects/{objectType}/{primaryKey}/timeseries/{property}/streamPoints`

Operation: `v2.streamPoints`

Stream all of the points of a time series property.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.streamPoints",
    "path": "/api/v2/ontologies/{ontology}/objects/{objectType}/{primaryKey}/timeseries/{property}/streamPoints",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Stream all of the points of a time series property.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.\n",
    "scopes": [
      {
        "name": "api:ontologies-read"
      }
    ],
    "pathParameters": [
      {
        "name": "ontology",
        "description": "The API name or RID of the Ontology. To find the API name or RID, use the **List Ontologies** endpoint or\ncheck the **Ontology Manager**.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "palantir",
        "children": []
      },
      {
        "name": "objectType",
        "description": "The API name of the object type. To find the API name, use the **List object types** endpoint or\ncheck the **Ontology Manager**.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "employee",
        "children": []
      },
      {
        "name": "primaryKey",
        "description": "The primary key of the object with the time series property.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "50030",
        "children": []
      },
      {
        "name": "property",
        "description": "The API name of the time series property. To find the API name for your time series property,\ncheck the **Ontology Manager** or use the **Get object type** endpoint.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "performance",
        "children": []
      }
    ],
    "queryParameters": [
      {
        "name": "sdkPackageRid",
        "description": "The package rid of the generated SDK.\n",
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
      },
      {
        "name": "sdkVersion",
        "description": "The version of the generated SDK.\n",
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
        "name": "format",
        "description": "The output format to serialize the output binary stream in. Default is\nJSON. ARROW is more efficient than JSON at streaming a large sized response.\n",
        "generalDescription": null,
        "type": {
          "type": "enumType",
          "enumType": {
            "items": [
              "JSON",
              "ARROW"
            ]
          }
        },
        "required": false,
        "format": null,
        "example": "",
        "children": []
      }
    ],
    "request": {
      "body": {
        "name": "StreamTimeSeriesPointsRequest",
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
            "name": "range",
            "description": "An absolute or relative range for a time series query.",
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "absolute": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "relative": {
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
                "name": "absolute",
                "description": "ISO 8601 timestamps forming a range for a time series query. Start is inclusive and end is exclusive.",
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
                    "name": "startTime",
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
                    "example": "",
                    "children": []
                  },
                  {
                    "name": "endTime",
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
                    "example": "",
                    "children": []
                  }
                ]
              },
              {
                "name": "relative",
                "description": "A relative time range for a time series query.\n",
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
                    "name": "startTime",
                    "description": "A relative time, such as \"3 days before\" or \"2 hours after\" the current moment.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "when",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "BEFORE",
                              "AFTER"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "value",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "integerType",
                          "integerType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "unit",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "MILLISECONDS",
                              "SECONDS",
                              "MINUTES",
                              "HOURS",
                              "DAYS",
                              "WEEKS",
                              "MONTHS",
                              "YEARS"
                            ]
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
                    "name": "endTime",
                    "description": "A relative time, such as \"3 days before\" or \"2 hours after\" the current moment.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "when",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "BEFORE",
                              "AFTER"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "value",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "integerType",
                          "integerType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "unit",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "MILLISECONDS",
                              "SECONDS",
                              "MINUTES",
                              "HOURS",
                              "DAYS",
                              "WEEKS",
                              "MONTHS",
                              "YEARS"
                            ]
                          }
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
            "name": "aggregate",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": false,
            "format": null,
            "example": "",
            "children": [
              {
                "name": "method",
                "description": "The aggregation function to use for aggregating time series data.\n",
                "generalDescription": null,
                "type": {
                  "type": "enumType",
                  "enumType": {
                    "items": [
                      "SUM",
                      "MEAN",
                      "STANDARD_DEVIATION",
                      "MAX",
                      "MIN",
                      "PERCENT_CHANGE",
                      "DIFFERENCE",
                      "PRODUCT",
                      "COUNT",
                      "FIRST",
                      "LAST"
                    ]
                  }
                },
                "required": true,
                "format": null,
                "example": "",
                "children": []
              },
              {
                "name": "strategy",
                "description": "CUMULATIVE aggregates all points up to the current point.\nROLLING aggregates all points in a rolling window whose size is either the specified number of points or\ntime duration.\nPERIODIC aggregates all points in specified time windows.\n",
                "generalDescription": null,
                "type": {
                  "type": "unionType",
                  "unionType": {
                    "subTypes": {
                      "rolling": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "periodic": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "cumulative": {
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
                    "name": "rolling",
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
                        "name": "windowSize",
                        "description": "A rolling window is a moving subset of data points that ends at the current timestamp (inclusive)\nand spans a specified duration (window size). As new data points are added, old points fall out of the\nwindow if they are outside the specified duration.\n\nRolling windows are commonly used for smoothing data, detecting trends, and reducing noise\nin time series analysis.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "duration": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "pointsCount": {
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
                            "name": "duration",
                            "description": "A measurement of duration.",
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
                                "description": "The duration value.",
                                "generalDescription": null,
                                "type": {
                                  "type": "integerType",
                                  "integerType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "30",
                                "children": []
                              },
                              {
                                "name": "unit",
                                "description": "The unit of a fixed-width duration. Each day is 24 hours and each week is 7 days.",
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "NANOSECONDS",
                                      "SECONDS",
                                      "MINUTES",
                                      "HOURS",
                                      "DAYS",
                                      "WEEKS"
                                    ]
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
                            "name": "pointsCount",
                            "description": "Number of points in each window.",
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
                                "name": "count",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "integerType",
                                  "integerType": {}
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
                    "name": "periodic",
                    "description": "Aggregates values over discrete, periodic windows for a given time series.\n\nA periodic window divides the time series into windows of fixed durations.\nFor each window, an aggregate function is applied to the points within that window. The result is a time series\nwith values representing the aggregate for each window. Windows with no data points are not included\nin the output.\n\nPeriodic aggregation is useful for downsampling a continuous stream of data to larger granularities such as\nhourly, daily, monthly.\n",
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
                        "name": "windowSize",
                        "description": "A measurement of duration.",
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
                            "name": "value",
                            "description": "The duration value.",
                            "generalDescription": null,
                            "type": {
                              "type": "integerType",
                              "integerType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "30",
                            "children": []
                          },
                          {
                            "name": "unit",
                            "description": "The unit of a fixed-width duration. Each day is 24 hours and each week is 7 days.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "NANOSECONDS",
                                  "SECONDS",
                                  "MINUTES",
                                  "HOURS",
                                  "DAYS",
                                  "WEEKS"
                                ]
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
                        "name": "alignmentTimestamp",
                        "description": "The timestamp used to align the result, such that ticks in the result time series will lie at integer\nmultiples of the window duration from the alignment timestamp.\n\nDefault is the first epoch timestamp (January 1, 1970, 00:00:00 UTC) so that all aggregated points have\ntimestamps at midnight UTC at the start of each window duration.\n\nFor example, for a weekly aggregate with alignment timestamp 5 January, 8:33PM, \neach aggregated timestamp will lie on the 7 day intervals at 8:33PM starting at 5 January.\n",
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
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "windowType",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "START",
                              "END"
                            ]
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
                    "name": "cumulative",
                    "description": "The cumulative aggregate is calculated progressively for each point in the input time series,\nconsidering all preceding points up to and including the current point.\n",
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
      "example": "{\"range\":{\"type\":\"relative\",\"startTime\":{\"when\":\"BEFORE\",\"value\":5,\"unit\":\"MONTHS\"},\"endTime\":{\"when\":\"BEFORE\",\"value\":1,\"unit\":\"MONTHS\"}}}"
    },
    "response": {
      "body": {
        "name": "body",
        "description": "Success response.",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": {
          "type": "binaryFormat",
          "binaryFormat": {}
        },
        "example": null,
        "children": []
      },
      "example": ""
    },
    "errorResponses": []
  }
}
```
