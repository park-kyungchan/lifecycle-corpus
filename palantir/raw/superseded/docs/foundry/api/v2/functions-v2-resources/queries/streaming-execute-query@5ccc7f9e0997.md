---
title: "Streaming Execute Query"
source_url: "https://www.palantir.com/docs/foundry/api/v2/functions-v2-resources/queries/streaming-execute-query/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Streaming Execute Query

`POST /api/v2/functions/queries/{queryApiName}/streamingExecute`

Operation: `v2.streamingExecuteQuery`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Executes a Query and returns results as a Server-Sent Events (`text/event-stream`) stream.
By default, this executes the highest semantic version of the query, excluding pre-release
versions. To resolve the most recently published version instead, including pre-release
versions, set `latestVersionResolution` to `PUBLISH_TIME`.

This endpoint supports all Query functions. Each SSE event's `data` field is a JSON-encoded
`StreamingExecuteQueryResponse` – either a data batch (`type: data`) carrying one or more
result values, or an error (`type: error`) emitted before stream termination if execution
fails. Non-streaming functions emit a single data event containing the entire result;
streaming functions emit a data event per batch as results become available.

Per the Server-Sent Events specification, each event is terminated by a blank line:

```
data: {"type":"data","value":[{"productId":"SKU-001","price":29.99}]}

data: {"type":"error","errorCode":"INVALID_ARGUMENT","errorName":"QueryRuntimeError","errorInstanceId":"3f8a9c7b-2e4d-4a1f-9b8c-7d6e5f4a3b2c","errorDescription":"Division by zero","parameters":{}}

```


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:functions-execute`.

## Content as served (endpoint)

````json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.streamingExecuteQuery",
    "path": "/api/v2/functions/queries/{queryApiName}/streamingExecute",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nExecutes a Query and returns results as a Server-Sent Events (`text/event-stream`) stream.\nBy default, this executes the highest semantic version of the query, excluding pre-release\nversions. To resolve the most recently published version instead, including pre-release\nversions, set `latestVersionResolution` to `PUBLISH_TIME`.\n\nThis endpoint supports all Query functions. Each SSE event's `data` field is a JSON-encoded\n`StreamingExecuteQueryResponse` – either a data batch (`type: data`) carrying one or more\nresult values, or an error (`type: error`) emitted before stream termination if execution\nfails. Non-streaming functions emit a single data event containing the entire result;\nstreaming functions emit a data event per batch as results become available.\n\nPer the Server-Sent Events specification, each event is terminated by a blank line:\n\n```\ndata: {\"type\":\"data\",\"value\":[{\"productId\":\"SKU-001\",\"price\":29.99}]}\n\ndata: {\"type\":\"error\",\"errorCode\":\"INVALID_ARGUMENT\",\"errorName\":\"QueryRuntimeError\",\"errorInstanceId\":\"3f8a9c7b-2e4d-4a1f-9b8c-7d6e5f4a3b2c\",\"errorDescription\":\"Division by zero\",\"parameters\":{}}\n\n```\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:functions-execute`.\n",
    "scopes": [
      {
        "name": "api:functions-execute"
      }
    ],
    "pathParameters": [
      {
        "name": "queryApiName",
        "description": "The name of the Query in the API.",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "myQueryFunction",
        "children": []
      }
    ],
    "queryParameters": [
      {
        "name": "transactionId",
        "description": "The ID of a transaction to read from. Transactions are an experimental feature and not all workflows may be supported.",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": false,
        "format": null,
        "example": "transaction-1",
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
        "name": "StreamingExecuteQueryRequest",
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
            "name": "ontology",
            "description": "Optional ontology identifier (RID or API name). When provided, executes an ontology-scoped\nfunction. When omitted, executes a global function.\n",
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
            "name": "parameters",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "ParameterId",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "DataValue",
                "mapValueType": {
                  "type": "anyType",
                  "anyType": {}
                }
              }
            },
            "required": false,
            "format": null,
            "example": "",
            "children": [
              {
                "name": "ParameterId",
                "description": "The unique identifier of the parameter. Parameters are used as inputs when an action or query is applied.\nParameters can be viewed and managed in the **Ontology Manager**.\n",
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
                "name": "DataValue",
                "description": "Represents the value of data in the following format. Note that these values can be nested, for example an array of structs.\n| Type                        | JSON encoding                                         | Example                                                                       |\n|-----------------------------|-------------------------------------------------------|-------------------------------------------------------------------------------|\n| Array                       | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                               |\n| Attachment                  | string                                                | `\"ri.attachments.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"`       |\n| Boolean                     | boolean                                               | `true`                                                                        |\n| Byte                        | number                                                | `31`                                                                          |\n| Date                        | ISO 8601 extended local date string                   | `\"2021-05-01\"`                                                                |\n| Decimal                     | string                                                | `\"2.718281828\"`                                                               |\n| Float                       | number                                                | `3.14159265`                                                                  |\n| Double                      | number                                                | `3.14159265`                                                                  |\n| Geoshape                    | GeoJSON geometry, as an object or string              | `{\"type\": \"Point\", \"coordinates\": [102.0, 0.5]}`                              |\n| Integer                     | number                                                | `238940`                                                                      |\n| Long                        | string                                                | `\"58319870951433\"`                                                            |\n| Marking                     | string                                                | `\"MU\"`                                                                        |\n| Entry set                   | array of key/value entries                            | `[{\"key\": \"alpha\", \"value\": 1}]`                                             |\n| Object                      | primary key                                           | `123`                                                                         |\n| Interface object            | object type API name and primary key                  | `{\"objectTypeApiName\": \"Aircraft\", \"primaryKeyValue\": 123}`                   |\n| Null                        | null                                                  | `null`                                                                        |\n| Set                         | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                               |\n| Short                       | number                                                | `8739`                                                                        |\n| String                      | string                                                | `\"Call me Ishmael\"`                                                           |\n| Struct                      | JSON object                                           | `{\"name\": \"John Doe\", \"age\": 42}`                                             |\n| TwoDimensionalAggregation   | JSON object                                           | `{\"groups\": [{\"key\": \"alpha\", \"value\": 100}, {\"key\": \"beta\", \"value\": 101}]}` |\n| ThreeDimensionalAggregation | JSON object                                           | `{\"groups\": [{\"key\": \"NYC\", \"groups\": [{\"key\": \"Engineer\", \"value\" : 100}]}]}`|\n| Timestamp                   | ISO 8601 extended offset date-time string in UTC zone | `\"2021-01-04T05:00:00Z\"`                                                      |\n",
                "generalDescription": null,
                "type": {
                  "type": "anyType",
                  "anyType": {}
                },
                "required": true,
                "format": null,
                "example": null,
                "children": []
              }
            ]
          },
          {
            "name": "version",
            "description": "The version of the query to execute. When used with `branch`, the specified version must exist on the branch.\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": null,
            "example": "1.2.3",
            "children": []
          },
          {
            "name": "branch",
            "description": "The Foundry branch to execute the query from. If not specified, the default branch is used.\nWhen provided without `version`, the latest version on this branch is used.\nWhen provided with `version`, the specified version must exist on the branch.\n",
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
            "name": "latestVersionResolution",
            "description": "Controls how latest version is resolved when `version` is omitted. Defaults to `SEMANTIC_VERSION`.\n",
            "generalDescription": null,
            "type": {
              "type": "enumType",
              "enumType": {
                "items": [
                  "PUBLISH_TIME",
                  "SEMANTIC_VERSION"
                ]
              }
            },
            "required": false,
            "format": null,
            "example": "PUBLISH_TIME",
            "children": []
          },
          {
            "name": "includePrerelease",
            "description": "When resolving the latest version, whether prerelease versions are considered. Defaults to `false`,\nexcept when `latestVersionResolution` is `PUBLISH_TIME`. Not supported together with `version`.\n",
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
      },
      "example": "{\"latestVersionResolution\":\"PUBLISH_TIME\",\"parameters\":{\"price\":29.99},\"version\":\"1.2.3\",\"branch\":\"ri.branch..branch.d827184f-ee0e-4351-8b70-efbe51e07252\",\"ontology\":\"example-ontology\"}"
    },
    "response": {
      "body": {
        "name": "StreamingExecuteQueryResponse",
        "description": "Returns a stream of Server-Sent Events (`text/event-stream`). Each event's `data` field is a JSON-encoded payload of the type described below.\n\nA single message in a streaming Query execution response. Each message contains either a data batch or an error.\n",
        "generalDescription": null,
        "type": {
          "type": "unionType",
          "unionType": {
            "subTypes": {
              "data": {
                "type": "objectType",
                "objectType": {}
              },
              "error": {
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
            "name": "data",
            "description": "A batch of query results.",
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
                "description": "Represents the value of data in the following format. Note that these values can be nested, for example an array of structs.\n| Type                        | JSON encoding                                         | Example                                                                       |\n|-----------------------------|-------------------------------------------------------|-------------------------------------------------------------------------------|\n| Array                       | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                               |\n| Attachment                  | string                                                | `\"ri.attachments.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"`       |\n| Boolean                     | boolean                                               | `true`                                                                        |\n| Byte                        | number                                                | `31`                                                                          |\n| Date                        | ISO 8601 extended local date string                   | `\"2021-05-01\"`                                                                |\n| Decimal                     | string                                                | `\"2.718281828\"`                                                               |\n| Float                       | number                                                | `3.14159265`                                                                  |\n| Double                      | number                                                | `3.14159265`                                                                  |\n| Geoshape                    | GeoJSON geometry, as an object or string              | `{\"type\": \"Point\", \"coordinates\": [102.0, 0.5]}`                              |\n| Integer                     | number                                                | `238940`                                                                      |\n| Long                        | string                                                | `\"58319870951433\"`                                                            |\n| Marking                     | string                                                | `\"MU\"`                                                                        |\n| Entry set                   | array of key/value entries                            | `[{\"key\": \"alpha\", \"value\": 1}]`                                             |\n| Object                      | primary key                                           | `123`                                                                         |\n| Interface object            | object type API name and primary key                  | `{\"objectTypeApiName\": \"Aircraft\", \"primaryKeyValue\": 123}`                   |\n| Null                        | null                                                  | `null`                                                                        |\n| Set                         | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                               |\n| Short                       | number                                                | `8739`                                                                        |\n| String                      | string                                                | `\"Call me Ishmael\"`                                                           |\n| Struct                      | JSON object                                           | `{\"name\": \"John Doe\", \"age\": 42}`                                             |\n| TwoDimensionalAggregation   | JSON object                                           | `{\"groups\": [{\"key\": \"alpha\", \"value\": 100}, {\"key\": \"beta\", \"value\": 101}]}` |\n| ThreeDimensionalAggregation | JSON object                                           | `{\"groups\": [{\"key\": \"NYC\", \"groups\": [{\"key\": \"Engineer\", \"value\" : 100}]}]}`|\n| Timestamp                   | ISO 8601 extended offset date-time string in UTC zone | `\"2021-01-04T05:00:00Z\"`                                                      |\n",
                "generalDescription": null,
                "type": {
                  "type": "anyType",
                  "anyType": {}
                },
                "required": true,
                "format": null,
                "example": "29.99",
                "children": []
              }
            ]
          },
          {
            "name": "error",
            "description": "An error that occurred during query execution.",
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
                "name": "errorCode",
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
                "name": "errorName",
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
                "name": "errorInstanceId",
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
                "name": "errorDescription",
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
                "name": "parameters",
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
              }
            ]
          }
        ]
      },
      "example": ""
    },
    "errorResponses": [
      {
        "name": "StreamingExecuteQueryPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not streamingExecute the Query.",
        "parameters": [
          "queryApiName"
        ]
      }
    ]
  }
}
````
