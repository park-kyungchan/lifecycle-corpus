---
title: "List Executions Resource"
source_url: "https://www.palantir.com/docs/foundry/api/v2/observability-v2-resources/resources/list-executions-resource/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Executions Resource

`POST /api/v2/observability/resources/{resourceRid}/listExecutions`

Operation: `v2.listExecutionsResource`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

List recent executions (function runs, automation runs, etc.) for a given resource.
Returns execution summaries ordered by most recent first.
Only completed executions are included in the results.

If neither `startTime` nor `endTime` is specified, executions from the last 24 hours
are returned.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:observability-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listExecutionsResource",
    "path": "/api/v2/observability/resources/{resourceRid}/listExecutions",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nList recent executions (function runs, automation runs, etc.) for a given resource.\nReturns execution summaries ordered by most recent first.\nOnly completed executions are included in the results.\n\nIf neither `startTime` nor `endTime` is specified, executions from the last 24 hours\nare returned.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:observability-read`.\n",
    "scopes": [
      {
        "name": "api:observability-read"
      }
    ],
    "pathParameters": [
      {
        "name": "resourceRid",
        "description": "The Resource Identifier (RID) of the Foundry resource.\n",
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
        "example": "ri.function-registry.main.function.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da",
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
        "name": "ListExecutionsResourceRequest",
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
            "name": "startTime",
            "description": "Return executions that started at or after this time. Defaults to 24 hours ago.",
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
            "description": "Return executions that started before this time (exclusive). Defaults to now.",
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
            "name": "where",
            "description": "Optional filter to narrow the execution results.",
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "not": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "or": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "in": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "and": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "isNull": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "gte": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "eq": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "lte": {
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
                "name": "not",
                "description": "Negates a filter.",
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
                    "name": "filter",
                    "description": "Filter for execution search. Operators (`eq`, `gte`, `lte`, `in`, `isNull`) are the\ndiscriminator; the `field` parameter names the Execution property to filter on;\n`value` is the operand. Compose with `and`, `or`, and `not`.\n\nNot every operator is valid for every field; invalid combinations are rejected with\n`InvalidExecutionFilter`. See `ExecutionField` for the available fields.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "not": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "or": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "in": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "and": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "isNull": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "gte": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "eq": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "lte": {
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
                "description": "Combines multiple filters with OR logic. At least one filter must match.",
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
                        "listItemAlias": "ExecutionFilter",
                        "listItemType": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "not": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "or": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "in": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "and": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "isNull": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "gte": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "eq": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "lte": {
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
                        "name": "ExecutionFilter",
                        "description": "Filter for execution search. Operators (`eq`, `gte`, `lte`, `in`, `isNull`) are the\ndiscriminator; the `field` parameter names the Execution property to filter on;\n`value` is the operand. Compose with `and`, `or`, and `not`.\n\nNot every operator is valid for every field; invalid combinations are rejected with\n`InvalidExecutionFilter`. See `ExecutionField` for the available fields.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "not": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "or": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "in": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "and": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "isNull": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "gte": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "eq": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "lte": {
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
                "name": "in",
                "description": "Matches executions where the specified field is one of the values in the list.",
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
                    "description": "The Execution property being filtered. Each field supports a specific set of operators:\n- `status` (enum: SUCCEEDED, FAILED): `eq`, `in`\n- `duration` (Core.Duration): `gte`, `lte`\n- `userId` (Core.UserId): `eq`, `in`, `isNull`\n- `callerRid` (string): `eq`, `in`, `isNull`\n- `resourceVersion` (string): `eq`, `in`\n- `failureReason` (string): `eq`, `in`\n- `foundryTraceId` (string): `eq`, `in`\n- `traceOwningRid` (string): `eq`, `in`\n",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "status",
                          "duration",
                          "userId",
                          "callerRid",
                          "resourceVersion",
                          "failureReason",
                          "foundryTraceId",
                          "traceOwningRid"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "status",
                    "children": []
                  },
                  {
                    "name": "value",
                    "description": "List of values to match against. Element type depends on the field.",
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "any",
                        "listItemType": {
                          "type": "anyType",
                          "anyType": {}
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "[\"SUCCEEDED\",\"FAILED\"]",
                    "children": []
                  }
                ]
              },
              {
                "name": "and",
                "description": "Combines multiple filters with AND logic. All filters must match.",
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
                        "listItemAlias": "ExecutionFilter",
                        "listItemType": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "not": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "or": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "in": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "and": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "isNull": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "gte": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "eq": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "lte": {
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
                        "name": "ExecutionFilter",
                        "description": "Filter for execution search. Operators (`eq`, `gte`, `lte`, `in`, `isNull`) are the\ndiscriminator; the `field` parameter names the Execution property to filter on;\n`value` is the operand. Compose with `and`, `or`, and `not`.\n\nNot every operator is valid for every field; invalid combinations are rejected with\n`InvalidExecutionFilter`. See `ExecutionField` for the available fields.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "not": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "or": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "in": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "and": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "isNull": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "gte": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "eq": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "lte": {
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
                "name": "isNull",
                "description": "Matches executions where the specified field is absent. Only valid for optional fields\n(e.g., `callerRid` for \"no caller\", `userId` for system-triggered executions).\n",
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
                    "description": "The Execution property being filtered. Each field supports a specific set of operators:\n- `status` (enum: SUCCEEDED, FAILED): `eq`, `in`\n- `duration` (Core.Duration): `gte`, `lte`\n- `userId` (Core.UserId): `eq`, `in`, `isNull`\n- `callerRid` (string): `eq`, `in`, `isNull`\n- `resourceVersion` (string): `eq`, `in`\n- `failureReason` (string): `eq`, `in`\n- `foundryTraceId` (string): `eq`, `in`\n- `traceOwningRid` (string): `eq`, `in`\n",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "status",
                          "duration",
                          "userId",
                          "callerRid",
                          "resourceVersion",
                          "failureReason",
                          "foundryTraceId",
                          "traceOwningRid"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "status",
                    "children": []
                  }
                ]
              },
              {
                "name": "gte",
                "description": "Matches executions where the specified field is greater than or equal to the value.\nOnly valid for ordered fields (currently `duration`).\n",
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
                    "description": "The Execution property being filtered. Each field supports a specific set of operators:\n- `status` (enum: SUCCEEDED, FAILED): `eq`, `in`\n- `duration` (Core.Duration): `gte`, `lte`\n- `userId` (Core.UserId): `eq`, `in`, `isNull`\n- `callerRid` (string): `eq`, `in`, `isNull`\n- `resourceVersion` (string): `eq`, `in`\n- `failureReason` (string): `eq`, `in`\n- `foundryTraceId` (string): `eq`, `in`\n- `traceOwningRid` (string): `eq`, `in`\n",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "status",
                          "duration",
                          "userId",
                          "callerRid",
                          "resourceVersion",
                          "failureReason",
                          "foundryTraceId",
                          "traceOwningRid"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "status",
                    "children": []
                  },
                  {
                    "name": "value",
                    "description": "The lower bound (inclusive). Supported units: MILLISECONDS, SECONDS, MINUTES, HOURS.\nNegative values are rejected.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"unit\":\"SECONDS\",\"value\":30}",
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
                        "description": "The unit of duration.",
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
                        "example": "SECONDS",
                        "children": []
                      }
                    ]
                  }
                ]
              },
              {
                "name": "eq",
                "description": "Matches executions where the specified field equals the value exactly.",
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
                    "description": "The Execution property being filtered. Each field supports a specific set of operators:\n- `status` (enum: SUCCEEDED, FAILED): `eq`, `in`\n- `duration` (Core.Duration): `gte`, `lte`\n- `userId` (Core.UserId): `eq`, `in`, `isNull`\n- `callerRid` (string): `eq`, `in`, `isNull`\n- `resourceVersion` (string): `eq`, `in`\n- `failureReason` (string): `eq`, `in`\n- `foundryTraceId` (string): `eq`, `in`\n- `traceOwningRid` (string): `eq`, `in`\n",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "status",
                          "duration",
                          "userId",
                          "callerRid",
                          "resourceVersion",
                          "failureReason",
                          "foundryTraceId",
                          "traceOwningRid"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "status",
                    "children": []
                  },
                  {
                    "name": "value",
                    "description": "The value to match against. Type depends on the field — see `ExecutionField` docs.",
                    "generalDescription": null,
                    "type": {
                      "type": "anyType",
                      "anyType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "SUCCEEDED",
                    "children": []
                  }
                ]
              },
              {
                "name": "lte",
                "description": "Matches executions where the specified field is less than or equal to the value.\nOnly valid for ordered fields (currently `duration`).\n",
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
                    "description": "The Execution property being filtered. Each field supports a specific set of operators:\n- `status` (enum: SUCCEEDED, FAILED): `eq`, `in`\n- `duration` (Core.Duration): `gte`, `lte`\n- `userId` (Core.UserId): `eq`, `in`, `isNull`\n- `callerRid` (string): `eq`, `in`, `isNull`\n- `resourceVersion` (string): `eq`, `in`\n- `failureReason` (string): `eq`, `in`\n- `foundryTraceId` (string): `eq`, `in`\n- `traceOwningRid` (string): `eq`, `in`\n",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "status",
                          "duration",
                          "userId",
                          "callerRid",
                          "resourceVersion",
                          "failureReason",
                          "foundryTraceId",
                          "traceOwningRid"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "status",
                    "children": []
                  },
                  {
                    "name": "value",
                    "description": "The upper bound (inclusive). Supported units: MILLISECONDS, SECONDS, MINUTES, HOURS.\nNegative values are rejected.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"unit\":\"SECONDS\",\"value\":30}",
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
                        "description": "The unit of duration.",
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
                        "example": "SECONDS",
                        "children": []
                      }
                    ]
                  }
                ]
              }
            ]
          },
          {
            "name": "pageSize",
            "description": "The maximum number of executions to return per page. Maximum value is 100.\n",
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
            "description": "A token to retrieve the next page of results from a previous request.\n",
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
      "example": "{\"pageSize\":100,\"pageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}"
    },
    "response": {
      "body": {
        "name": "ListExecutionsResponse",
        "description": "A page of execution results.",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"duration\":{\"unit\":\"SECONDS\",\"value\":30},\"foundryTraceId\":\"1f168a0f-8f5a-648c-8ce4-21d9f1ce17c2\",\"resourceVersion\":\"1.2.0\",\"failureReason\":\"timeout\",\"traceOwningRid\":\"ri.object-sentinel.main.monitor.f7c14421-54f4-4e9f-b6f2-1971b79d612b\",\"resourceRid\":\"ri.function-registry.main.function.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"startTime\":\"2024-09-25T17:29:35.974Z\",\"callerRid\":\"ri.workshop.main.module.f1e2d3c4-b5a6-7890-1234-567890abcdef\",\"status\":\"SUCCEEDED\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}",
        "children": [
          {
            "name": "data",
            "description": "The list of executions matching the query.",
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "Execution",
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
                "name": "Execution",
                "description": "A single run of a Foundry compute resource (e.g., one function invocation,\none automation run).\n",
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
                    "name": "traceOwningRid",
                    "description": "The RID of the resource that owns the trace context for this execution. Pair with\n`foundryTraceId` to retrieve logs for the execution.\n",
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
                    "example": "ri.object-sentinel.main.monitor.f7c14421-54f4-4e9f-b6f2-1971b79d612b",
                    "children": []
                  },
                  {
                    "name": "foundryTraceId",
                    "description": "The Foundry trace ID for this execution. Uniquely identifies the trace, but on its\nown is not yet sufficient to look up logs — pair with `traceOwningRid` to retrieve\nlogs for the execution.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "1f168a0f-8f5a-648c-8ce4-21d9f1ce17c2",
                    "children": []
                  },
                  {
                    "name": "resourceRid",
                    "description": "The Resource Identifier (RID) of the resource that produced this execution.",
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
                    "example": "ri.function-registry.main.function.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da",
                    "children": []
                  },
                  {
                    "name": "resourceVersion",
                    "description": "The version of the resource at the time of execution.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "1.2.0",
                    "children": []
                  },
                  {
                    "name": "status",
                    "description": "Whether the execution succeeded or failed.",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "SUCCEEDED",
                          "FAILED"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "SUCCEEDED",
                    "children": []
                  },
                  {
                    "name": "failureReason",
                    "description": "An enumerated reason for why the execution failed, if applicable.\nThis is a classification string (e.g., \"invalid_parameter\", \"timeout\"), not free-text.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "timeout",
                    "children": []
                  },
                  {
                    "name": "startTime",
                    "description": "The time at which the execution started.",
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
                    "example": "2024-09-25T17:29:35.974Z",
                    "children": []
                  },
                  {
                    "name": "duration",
                    "description": "The total duration of the execution.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"unit\":\"SECONDS\",\"value\":30}",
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
                        "description": "The unit of duration.",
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
                        "example": "SECONDS",
                        "children": []
                      }
                    ]
                  },
                  {
                    "name": "callerRid",
                    "description": "The RID of the caller that triggered the execution (e.g., the Workshop app\nor automation that initiated it).\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "ri.workshop.main.module.f1e2d3c4-b5a6-7890-1234-567890abcdef",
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
      "example": "{\"data\":[{\"duration\":{\"unit\":\"SECONDS\",\"value\":30},\"foundryTraceId\":\"1f168a0f-8f5a-648c-8ce4-21d9f1ce17c2\",\"resourceVersion\":\"1.2.0\",\"failureReason\":\"timeout\",\"traceOwningRid\":\"ri.object-sentinel.main.monitor.f7c14421-54f4-4e9f-b6f2-1971b79d612b\",\"resourceRid\":\"ri.function-registry.main.function.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"startTime\":\"2024-09-25T17:29:35.974Z\",\"callerRid\":\"ri.workshop.main.module.f1e2d3c4-b5a6-7890-1234-567890abcdef\",\"status\":\"SUCCEEDED\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}"
    },
    "errorResponses": [
      {
        "name": "InvalidExecutionFilter",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The provided execution filter is invalid. This may be due to missing required fields\nor other malformed filter parameters.\n",
        "parameters": []
      },
      {
        "name": "ListExecutionsPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The provided token does not have permission to list executions for this resource.\n",
        "parameters": [
          "resourceRid"
        ]
      },
      {
        "name": "ListExecutionsResourcePermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not listExecutions the Resource.",
        "parameters": [
          "resourceRid"
        ]
      },
      {
        "name": "ResourceNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Resource could not be found.",
        "parameters": [
          "resourceRid"
        ]
      }
    ]
  }
}
```
