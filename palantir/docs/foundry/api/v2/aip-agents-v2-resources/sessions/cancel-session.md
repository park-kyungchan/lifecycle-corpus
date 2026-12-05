---
title: "Cancel Session"
source_url: "https://www.palantir.com/docs/foundry/api/v2/aip-agents-v2-resources/sessions/cancel-session/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Cancel Session

`POST /api/v2/aipAgents/agents/{agentRid}/sessions/{sessionRid}/cancel`

Operation: `v2.cancelSession`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Cancel an in-progress streamed exchange with a Chatbot Studio Agent which was initiated with `streamingContinue`.
Canceling an exchange allows clients to prevent the exchange from being added to the session, or to provide a response to replace the Chatbot Studio Agent-generated response.
Note that canceling an exchange does not terminate the stream returned by `streamingContinue`; clients should close the stream on triggering the cancellation request to stop reading from the stream.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.cancelSession",
    "path": "/api/v2/aipAgents/agents/{agentRid}/sessions/{sessionRid}/cancel",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nCancel an in-progress streamed exchange with a Chatbot Studio Agent which was initiated with `streamingContinue`.\nCanceling an exchange allows clients to prevent the exchange from being added to the session, or to provide a response to replace the Chatbot Studio Agent-generated response.\nNote that canceling an exchange does not terminate the stream returned by `streamingContinue`; clients should close the stream on triggering the cancellation request to stop reading from the stream.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-write`.\n",
    "scopes": [
      {
        "name": "api:aip-agents-write"
      }
    ],
    "pathParameters": [
      {
        "name": "agentRid",
        "description": "An RID identifying a Chatbot Studio Agent created in [AIP Chatbot Studio](/docs/foundry/chatbot-studio/overview/).",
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
        "example": "ri.aip-agents..agent.732cd5b4-7ca7-4219-aabb-6e976faf63b1",
        "children": []
      },
      {
        "name": "sessionRid",
        "description": "The Resource Identifier (RID) of the conversation session.",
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
        "example": "ri.aip-agents..session.292db3b2-b653-4de6-971c-7e97a7b881d6",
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
        "name": "CancelSessionRequest",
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
            "name": "messageId",
            "description": "The identifier for the in-progress exchange to cancel.\nThis should match the `messageId` which was provided when initiating the exchange with `streamingContinue`.\n",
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
            "example": "00f8412a-c29d-4063-a417-8052825285a5",
            "children": []
          },
          {
            "name": "response",
            "description": "When specified, the exchange is added to the session with the client-provided response as the result.\nWhen omitted, the exchange is not added to the session.\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": null,
            "example": "The status of your order is **In Transit**.",
            "children": []
          }
        ]
      },
      "example": "{\"response\":\"The status of your order is **In Transit**.\",\"messageId\":\"00f8412a-c29d-4063-a417-8052825285a5\"}"
    },
    "response": {
      "body": {
        "name": "CancelSessionResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"result\":{\"totalTokensUsed\":6448,\"agentMarkdownResponse\":\"The status of your order is **In Transit**.\",\"sessionTraceId\":\"12345678-1234-5678-1234-123456789abc\",\"interruptedOutput\":false}}",
        "children": [
          {
            "name": "result",
            "description": "If the `response` field was specified, this returns the result that was added to the session for the canceled exchange, with the client-provided response.\nIf no `response` was specified in the request, this returns an empty response, as no exchange was added to the session.\n",
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": false,
            "format": null,
            "example": "{\"totalTokensUsed\":6448,\"agentMarkdownResponse\":\"The status of your order is **In Transit**.\",\"sessionTraceId\":\"12345678-1234-5678-1234-123456789abc\",\"interruptedOutput\":false}",
            "children": [
              {
                "name": "agentMarkdownResponse",
                "description": "The final text response generated by the Chatbot Studio Agent. Responses are formatted using markdown.\n",
                "generalDescription": null,
                "type": {
                  "type": "stringType",
                  "stringType": {}
                },
                "required": true,
                "format": null,
                "example": "The status of your order is **In Transit**.",
                "children": []
              },
              {
                "name": "parameterUpdates",
                "description": "Any updates to application variable values which were generated by the Chatbot Studio Agent for this exchange.\nUpdates can only be generated for application variables configured with `READ_WRITE` access on the Chatbot Studio Agent in AIP Chatbot Studio.\n",
                "generalDescription": null,
                "type": {
                  "type": "mapType",
                  "mapType": {
                    "mapKeyAlias": "ParameterId",
                    "mapKeyType": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "mapValueAlias": "ParameterValueUpdate",
                    "mapValueType": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "string": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "objectSet": {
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
                    "name": "ParameterId",
                    "description": "The unique identifier for a variable configured in the application state of a Chatbot Studio Agent in [AIP Chatbot Studio](/docs/foundry/chatbot-studio/overview/).\n",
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
                    "name": "ParameterValueUpdate",
                    "description": "A value update for an [application variable](/docs/foundry/chatbot-studio/application-state/) generated by the Chatbot Studio Agent.\nFor `StringParameter` types, this will be the updated string value.\nFor `ObjectSetParameter` types, this will be a Resource Identifier (RID) for the updated object set.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "string": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "objectSet": {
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
                        "name": "string",
                        "description": "A value passed for `StringParameter` application variable types.",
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
                            "example": "Titan Technologies",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "objectSet",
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
                            "name": "value",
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
                      }
                    ]
                  }
                ]
              },
              {
                "name": "totalTokensUsed",
                "description": "Total tokens used to compute the result. Omitted if token usage information is not supported by the model used for the session.\n",
                "generalDescription": null,
                "type": {
                  "type": "integerType",
                  "integerType": {}
                },
                "required": false,
                "format": null,
                "example": "6448",
                "children": []
              },
              {
                "name": "interruptedOutput",
                "description": "True if the exchange was canceled.\nIn that case, the response (if any) was provided by the client as part of the cancellation request rather than by the Chatbot Studio Agent.\n",
                "generalDescription": null,
                "type": {
                  "type": "booleanType",
                  "booleanType": {}
                },
                "required": true,
                "format": null,
                "example": "false",
                "children": []
              },
              {
                "name": "sessionTraceId",
                "description": "The unique identifier for the session trace. The session trace lists the sequence of steps that a Chatbot Studio Agent\ntakes to arrive at an answer. For example, a trace may include steps such as context retrieval and tool calls.\n",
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
                "example": "12345678-1234-5678-1234-123456789abc",
                "children": []
              }
            ]
          }
        ]
      },
      "example": "{\"result\":{\"totalTokensUsed\":6448,\"agentMarkdownResponse\":\"The status of your order is **In Transit**.\",\"sessionTraceId\":\"12345678-1234-5678-1234-123456789abc\",\"interruptedOutput\":false}}"
    },
    "errorResponses": [
      {
        "name": "CancelSessionFailedMessageNotInProgress",
        "errorCode": "INVALID_ARGUMENT",
        "description": "Unable to cancel the requested session exchange as no in-progress exchange was found\nfor the provided message identifier.\nThis is expected if no exchange was initiated with the provided message identifier\nthrough a `streamingContinue` request, or if the exchange for this identifier has already completed\nand cannot be canceled, or if the exchange has already been canceled.\nThis error can also occur if the cancellation was requested immediately after requesting the exchange\nthrough a `streamingContinue` request, and the exchange has not started yet.\nClients should handle these errors gracefully, and can reload the session content to get the latest\nconversation state.\n",
        "parameters": [
          "messageId",
          "agentRid",
          "sessionRid"
        ]
      },
      {
        "name": "CancelSessionPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not cancel the Session.",
        "parameters": [
          "agentRid",
          "sessionRid"
        ]
      },
      {
        "name": "SessionNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Session could not be found.",
        "parameters": [
          "agentRid",
          "sessionRid"
        ]
      },
      {
        "name": "AgentNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Agent could not be found.",
        "parameters": [
          "agentRid"
        ]
      }
    ]
  }
}
```
