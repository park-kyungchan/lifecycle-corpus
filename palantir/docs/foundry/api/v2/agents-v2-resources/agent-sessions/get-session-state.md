---
title: "Get Session State"
source_url: "https://www.palantir.com/docs/foundry/api/v2/agents-v2-resources/agent-sessions/get-session-state/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Session State

`GET /api/v2/agents/agentSessions/{agentSessionId}/getSessionState`

Operation: `v2.getSessionState`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Get the state of an Agent session.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:agents-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getSessionState",
    "path": "/api/v2/agents/agentSessions/{agentSessionId}/getSessionState",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nGet the state of an Agent session.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:agents-read`.\n",
    "scopes": [
      {
        "name": "api:agents-read"
      }
    ],
    "pathParameters": [
      {
        "name": "agentSessionId",
        "description": "Identifies an Agent session.",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
        "children": []
      }
    ],
    "queryParameters": [
      {
        "name": "consistencyKey",
        "description": "The minimum session state the response must include. If the requested state is not yet available, the\nresult is `behind`. When omitted, the API returns the latest session state available to the server.\n",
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
        "name": "GetStateResponse",
        "description": "The result of reading Agent session state.",
        "generalDescription": null,
        "type": {
          "type": "unionType",
          "unionType": {
            "subTypes": {
              "behind": {
                "type": "objectType",
                "objectType": {}
              },
              "available": {
                "type": "objectType",
                "objectType": {}
              },
              "notReady": {
                "type": "objectType",
                "objectType": {}
              }
            }
          }
        },
        "required": true,
        "format": null,
        "example": "{\"type\":\"notReady\"}",
        "children": [
          {
            "name": "behind",
            "description": "The server has not yet observed the requested consistency key. The session may or may not have started. Retry\nthe request after a short delay.\n",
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
            "name": "available",
            "description": "The requested state and its session status are available.",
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
                "name": "arguments",
                "description": "The original session arguments, structured according to the selected Agent version.\n\nA present key with an empty value is treated as `null`.\n",
                "generalDescription": null,
                "type": {
                  "type": "mapType",
                  "mapType": {
                    "mapKeyAlias": "ArgumentName",
                    "mapKeyType": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "mapValueAlias": "JsonValue",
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
                    "name": "ArgumentName",
                    "description": "The name of an input accepted when creating an Agent session.",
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
                    "name": "JsonValue",
                    "description": "A JSON value whose expected shape is defined by the Agent implementation. Values are provided as direct JSON,\nfor example `{\"name\": \"Alice\"}`, rather than as a JSON-encoded string such as `\"{\\\"name\\\": \\\"Alice\\\"}\"`.\n",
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
                "name": "consistencyKey",
                "description": "Identifies the latest session state reflected by this response.",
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
                "name": "agentState",
                "description": "Additional state persisted in the session. Specific to the Agent implementation.",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": true,
                "format": null,
                "example": "{\"data\":{\"orderStatus\":\"IN_TRANSIT\"}}",
                "children": [
                  {
                    "name": "data",
                    "description": "A JSON value whose expected shape is defined by the Agent implementation. Values are provided as direct JSON,\nfor example `{\"name\": \"Alice\"}`, rather than as a JSON-encoded string such as `\"{\\\"name\\\": \\\"Alice\\\"}\"`.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "anyType",
                      "anyType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"name\":\"Alice\"}",
                    "children": []
                  }
                ]
              },
              {
                "name": "contextItems",
                "description": "Every context item known to the session, keyed by its identifier.",
                "generalDescription": null,
                "type": {
                  "type": "mapType",
                  "mapType": {
                    "mapKeyAlias": "ContextItemId",
                    "mapKeyType": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "mapValueAlias": "ContextItem",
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
                    "name": "ContextItemId",
                    "description": "Identifies a context item within an Agent session.",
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
                    "name": "ContextItem",
                    "description": "A unit of context data in the session, such as a user message or tool call.",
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
                        "name": "contextItemType",
                        "description": "Discriminator value which identifies the context item kind.",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "message",
                        "children": []
                      },
                      {
                        "name": "data",
                        "description": "The context item data, structured according to the Agent implementation.",
                        "generalDescription": null,
                        "type": {
                          "type": "anyType",
                          "anyType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "{\"name\":\"Alice\"}",
                        "children": []
                      }
                    ]
                  }
                ]
              },
              {
                "name": "contextItemOrder",
                "description": "The top-level order of context items.",
                "generalDescription": null,
                "type": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "ContextItemId",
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
                    "name": "ContextItemId",
                    "description": "Identifies a context item within an Agent session.",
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
                "name": "status",
                "description": "The current lifecycle status of an Agent session.",
                "generalDescription": null,
                "type": {
                  "type": "unionType",
                  "unionType": {
                    "subTypes": {
                      "canceled": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "completed": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "failed": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "live": {
                        "type": "objectType",
                        "objectType": {}
                      }
                    }
                  }
                },
                "required": true,
                "format": null,
                "example": "{\"type\":\"live\"}",
                "children": [
                  {
                    "name": "canceled",
                    "description": "The session has been canceled. It is not doing any work and cannot accept new events.",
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
                    "name": "completed",
                    "description": "The session has completed. It is not doing any work and cannot accept new events.",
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
                    "name": "failed",
                    "description": "The session has failed. It is not doing any work and cannot accept new events.",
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
                    "name": "live",
                    "description": "The session is live and can do more work. This does not mean the Agent is currently working; the Agent may be\nsuspended and waiting to be triggered by an event.\n",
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
            "name": "notReady",
            "description": "The session has not started and its state cannot be read yet. Retry after a short delay.",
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
      "example": "{\"type\":\"notReady\"}"
    },
    "errorResponses": [
      {
        "name": "InvalidConsistencyKey",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The provided consistency key does not match the expected format.",
        "parameters": [
          "consistencyKey"
        ]
      },
      {
        "name": "GetSessionStatePermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not getSessionState the AgentSession.",
        "parameters": [
          "agentSessionId"
        ]
      },
      {
        "name": "AgentSessionNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given AgentSession could not be found.",
        "parameters": [
          "agentSessionId"
        ]
      }
    ]
  }
}
```
