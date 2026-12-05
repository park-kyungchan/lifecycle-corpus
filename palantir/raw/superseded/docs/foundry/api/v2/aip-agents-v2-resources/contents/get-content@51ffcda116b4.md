---
title: "Get Content"
source_url: "https://www.palantir.com/docs/foundry/api/v2/aip-agents-v2-resources/contents/get-content/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Content

`GET /api/v2/aipAgents/agents/{agentRid}/sessions/{sessionRid}/content`

Operation: `v2.getContent`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Get the conversation content for a session between the calling user and a Chatbot Studio Agent.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getContent",
    "path": "/api/v2/aipAgents/agents/{agentRid}/sessions/{sessionRid}/content",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nGet the conversation content for a session between the calling user and a Chatbot Studio Agent.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-read`.\n",
    "scopes": [
      {
        "name": "api:aip-agents-read"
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
    "request": null,
    "response": {
      "body": {
        "name": "Content",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"exchanges\":[{\"result\":{\"totalTokensUsed\":6448,\"agentMarkdownResponse\":\"The status of your order is **In Transit**.\",\"sessionTraceId\":\"12345678-1234-5678-1234-123456789abc\",\"interruptedOutput\":false},\"userInput\":{\"text\":\"What is the status of my order?\"},\"contexts\":{\"functionRetrievedContexts\":[{\"functionVersion\":\"1.2.3\",\"functionRid\":\"ri.function-registry.main.function.8cb2d957-f0e6-4e0c-81de-e701bd54b18c\"}],\"objectContexts\":[{\"objectRids\":[\"ri.phonograph2-objects.main.object.48668bf6-8878-48d2-b8f8-f0017593feb5\"],\"propertyTypeRids\":[\"ri.ontology.main.property.7899aeb4-a389-4f2e-a0fd-e7193a4f6cb1\"]}]}}]}",
        "children": [
          {
            "name": "exchanges",
            "description": "The conversation history for the session, represented as a list of exchanges.\nEach exchange represents an initiating message from the user and the Chatbot Studio Agent's response.\nExchanges are returned in chronological order, starting with the first exchange.\n",
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "SessionExchange",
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
                "name": "SessionExchange",
                "description": "Represents an individual exchange between a user and a Chatbot Studio Agent in a conversation session.",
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
                    "name": "userInput",
                    "description": "The user message that initiated the exchange.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"text\":\"What is the status of my order?\"}",
                    "children": [
                      {
                        "name": "text",
                        "description": "The user message text.",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "What is the status of my order?",
                        "children": []
                      }
                    ]
                  },
                  {
                    "name": "contexts",
                    "description": "Additional retrieved context that was included in the prompt to the Chatbot Studio Agent.\nThis may include context that was passed by the client with the user input, or relevant context that was automatically retrieved and added based on available data sources configured on the Chatbot Studio Agent.\nEmpty if no additional context was included in the prompt.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "{\"functionRetrievedContexts\":[{\"functionVersion\":\"1.2.3\",\"functionRid\":\"ri.function-registry.main.function.8cb2d957-f0e6-4e0c-81de-e701bd54b18c\"}],\"objectContexts\":[{\"objectRids\":[\"ri.phonograph2-objects.main.object.48668bf6-8878-48d2-b8f8-f0017593feb5\"],\"propertyTypeRids\":[\"ri.ontology.main.property.7899aeb4-a389-4f2e-a0fd-e7193a4f6cb1\"]}]}",
                    "children": [
                      {
                        "name": "objectContexts",
                        "description": "Relevant object context for the user's message that was included in the prompt to the Chatbot Studio Agent.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "ObjectContext",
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
                            "name": "ObjectContext",
                            "description": "Details of relevant retrieved object instances for a user's message to include as additional context in the prompt to the Chatbot Studio Agent.\n",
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
                                "name": "objectRids",
                                "description": "The RIDs of the relevant object instances to include in the prompt.",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "ObjectRid",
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
                                    "name": "ObjectRid",
                                    "description": "The unique resource identifier of an object, useful for interacting with other Foundry APIs.\n",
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
                                "name": "propertyTypeRids",
                                "description": "The RIDs of the property types for the given objects to include in the prompt.",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "PropertyTypeRid",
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
                                    "name": "PropertyTypeRid",
                                    "description": "The unique resource identifier of a property.",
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
                      },
                      {
                        "name": "functionRetrievedContexts",
                        "description": "Context retrieved from running a function that was included as additional context in the prompt to the Chatbot Studio Agent.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "FunctionRetrievedContext",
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
                            "name": "FunctionRetrievedContext",
                            "description": "Context retrieved from running a function to include as additional context in the prompt to the Chatbot Studio Agent.\n",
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
                                "name": "functionRid",
                                "description": "The unique resource identifier of a Function, useful for interacting with other Foundry APIs.\n",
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
                                "example": "ri.function-registry.main.function.8cb2d957-f0e6-4e0c-81de-e701bd54b18c",
                                "children": []
                              },
                              {
                                "name": "functionVersion",
                                "description": "The version of the given Function, written `<major>.<minor>.<patch>-<tag>`, where `-<tag>` is optional.\nExamples: `1.2.3`, `1.2.3-rc1`.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "stringType",
                                  "stringType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "1.2.3",
                                "children": []
                              },
                              {
                                "name": "retrievedPrompt",
                                "description": "String content returned from a context retrieval function.\n",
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
                          }
                        ]
                      }
                    ]
                  },
                  {
                    "name": "result",
                    "description": "The final result for the exchange.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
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
              }
            ]
          }
        ]
      },
      "example": "{\"exchanges\":[{\"result\":{\"totalTokensUsed\":6448,\"agentMarkdownResponse\":\"The status of your order is **In Transit**.\",\"sessionTraceId\":\"12345678-1234-5678-1234-123456789abc\",\"interruptedOutput\":false},\"userInput\":{\"text\":\"What is the status of my order?\"},\"contexts\":{\"functionRetrievedContexts\":[{\"functionVersion\":\"1.2.3\",\"functionRid\":\"ri.function-registry.main.function.8cb2d957-f0e6-4e0c-81de-e701bd54b18c\"}],\"objectContexts\":[{\"objectRids\":[\"ri.phonograph2-objects.main.object.48668bf6-8878-48d2-b8f8-f0017593feb5\"],\"propertyTypeRids\":[\"ri.ontology.main.property.7899aeb4-a389-4f2e-a0fd-e7193a4f6cb1\"]}]}}]}"
    },
    "errorResponses": [
      {
        "name": "ContentNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Content could not be found.",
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
      },
      {
        "name": "SessionNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Session could not be found.",
        "parameters": [
          "agentRid",
          "sessionRid"
        ]
      }
    ]
  }
}
```
