---
title: "Get Session Trace"
source_url: "https://www.palantir.com/docs/foundry/api/v2/aip-agents-v2-resources/session-traces/get-session-trace/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Session Trace

`GET /api/v2/aipAgents/agents/{agentRid}/sessions/{sessionRid}/sessionTraces/{sessionTraceId}`

Operation: `v2.getSessionTrace`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Get the trace of a Chatbot Studio Agent response. The trace lists the sequence of steps that a Chatbot Studio Agent took to arrive at
an answer. For example, a trace may include steps such as context retrieval and tool calls. Clients should
poll this endpoint to check the realtime progress of a response until the trace is completed.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getSessionTrace",
    "path": "/api/v2/aipAgents/agents/{agentRid}/sessions/{sessionRid}/sessionTraces/{sessionTraceId}",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nGet the trace of a Chatbot Studio Agent response. The trace lists the sequence of steps that a Chatbot Studio Agent took to arrive at\nan answer. For example, a trace may include steps such as context retrieval and tool calls. Clients should\npoll this endpoint to check the realtime progress of a response until the trace is completed.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-read`.\n",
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
      },
      {
        "name": "sessionTraceId",
        "description": "The unique identifier for the trace.\n",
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
        "name": "SessionTrace",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"toolCallGroups\":[{\"toolCalls\":[{\"toolMetadata\":{\"name\":\"Object Query Tool\",\"type\":\"FUNCTION\"},\"input\":{\"thought\":\"I need to find the customer with the name 'Titan Technologies'.\"}}]}],\"id\":\"12345678-1234-5678-1234-123456789abc\",\"contexts\":{\"functionRetrievedContexts\":[{\"functionVersion\":\"1.2.3\",\"functionRid\":\"ri.function-registry.main.function.8cb2d957-f0e6-4e0c-81de-e701bd54b18c\"}],\"objectContexts\":[{\"objectRids\":[\"ri.phonograph2-objects.main.object.48668bf6-8878-48d2-b8f8-f0017593feb5\"],\"propertyTypeRids\":[\"ri.ontology.main.property.7899aeb4-a389-4f2e-a0fd-e7193a4f6cb1\"]}]},\"status\":\"IN_PROGRESS\"}",
        "children": [
          {
            "name": "id",
            "description": "The unique identifier for the trace.\n",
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
          },
          {
            "name": "status",
            "description": "This indicates whether the Chatbot Studio Agent has finished generating the final response. Clients should keep polling\nthe `getSessionTrace` endpoint until the status is `COMPLETE`.\n",
            "generalDescription": null,
            "type": {
              "type": "enumType",
              "enumType": {
                "items": [
                  "IN_PROGRESS",
                  "COMPLETE"
                ]
              }
            },
            "required": true,
            "format": null,
            "example": "IN_PROGRESS",
            "children": []
          },
          {
            "name": "contexts",
            "description": "Any additional context which was provided by the client or retrieved automatically by the Chatbot Studio Agent, grouped\nby context type. Empty if no additional context was provided or configured to be automatically\nretrieved. A present SessionExchangeContexts object with empty lists indicates that context retrieval\nwas attempted but no context was found.\nNote that this field will only be populated once the response generation has completed.\n",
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
            "name": "toolCallGroups",
            "description": "List of tool call groups that were triggered at the same point in the trace for the Chatbot Studio Agent response\ngeneration. The groups are returned in the same order as they were triggered by the Chatbot Studio Agent.\n",
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "ToolCallGroup",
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
                "name": "ToolCallGroup",
                "description": "List of tool calls that were triggered at the same point in the trace for the Chatbot Studio Agent response generation.\n",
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
                    "name": "toolCalls",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "ToolCall",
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
                        "name": "ToolCall",
                        "description": "A tool call with its input and output.",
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
                            "name": "toolMetadata",
                            "description": "Details about the tool that was called, including the name and type of the tool.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"name\":\"Object Query Tool\",\"type\":\"FUNCTION\"}",
                            "children": [
                              {
                                "name": "name",
                                "description": "The name of the tool that was called, as configured on the Chatbot Studio Agent.",
                                "generalDescription": null,
                                "type": {
                                  "type": "stringType",
                                  "stringType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "Object Query Tool",
                                "children": []
                              },
                              {
                                "name": "type",
                                "description": "The type of the tool that was called.",
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "FUNCTION",
                                      "ACTION",
                                      "ONTOLOGY_SEMANTIC_SEARCH",
                                      "OBJECT_QUERY",
                                      "UPDATE_APPLICATION_VARIABLE",
                                      "REQUEST_CLARIFICATION",
                                      "OBJECT_QUERY_WITH_SQL",
                                      "CODE_EXECUTION"
                                    ]
                                  }
                                },
                                "required": true,
                                "format": null,
                                "example": "FUNCTION",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "input",
                            "description": "Input parameters for a tool call.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"thought\":\"I need to find the customer with the name 'Titan Technologies'.\"}",
                            "children": [
                              {
                                "name": "thought",
                                "description": "Any additional message content that the Chatbot Studio Agent provided for why it chose to call the tool.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "stringType",
                                  "stringType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": "I need to find the customer with the name 'Titan Technologies'.",
                                "children": []
                              },
                              {
                                "name": "inputs",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "mapType",
                                  "mapType": {
                                    "mapKeyAlias": "ToolInputName",
                                    "mapKeyType": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "mapValueAlias": "ToolInputValue",
                                    "mapValueType": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "string": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "rid": {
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
                                    "name": "ToolInputName",
                                    "description": "The name of a tool input parameter.",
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
                                    "name": "ToolInputValue",
                                    "description": "A tool input value, which can be either a string or a Resource Identifier (RID).",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "string": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "rid": {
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
                                        "description": "A string value that was passed as input to a tool.",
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
                                        "name": "rid",
                                        "description": "A Resource Identifier (RID) that was passed as input to a tool.",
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
                                            "example": "ri.object-set.main.temporary-object-set.8b12d4a9-4cf5-43c4-a612-77e5fc015e02",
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
                            "name": "output",
                            "description": "Empty if the tool call is in progress.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "success": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "failure": {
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
                                "name": "success",
                                "description": "The successful output of a tool call.",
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
                                    "name": "output",
                                    "description": "A tool output value, which can be either a string or a Resource Identifier (RID).",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "string": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "rid": {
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
                                        "name": "string",
                                        "description": "A string value that was returned from a tool.",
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
                                        "name": "rid",
                                        "description": "A Resource Identifier (RID) value that was returned from a tool.",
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
                                            "example": "ri.object-set.main.temporary-object-set.8b12d4a9-4cf5-43c4-a612-77e5fc015e02",
                                            "children": []
                                          }
                                        ]
                                      }
                                    ]
                                  }
                                ]
                              },
                              {
                                "name": "failure",
                                "description": "The failed output of a tool call.",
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
                                    "name": "correctionMessage",
                                    "description": "The correction message returned by the tool if the tool call was not successful.\nThis is a message that the tool returned to the Chatbot Studio Agent, which may be used to correct the\nChatbot Studio Agent's input to the tool.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "The order ID must be a string.",
                                    "children": []
                                  }
                                ]
                              }
                            ]
                          }
                        ]
                      }
                    ]
                  }
                ]
              }
            ]
          }
        ]
      },
      "example": "{\"toolCallGroups\":[{\"toolCalls\":[{\"toolMetadata\":{\"name\":\"Object Query Tool\",\"type\":\"FUNCTION\"},\"input\":{\"thought\":\"I need to find the customer with the name 'Titan Technologies'.\"}}]}],\"id\":\"12345678-1234-5678-1234-123456789abc\",\"contexts\":{\"functionRetrievedContexts\":[{\"functionVersion\":\"1.2.3\",\"functionRid\":\"ri.function-registry.main.function.8cb2d957-f0e6-4e0c-81de-e701bd54b18c\"}],\"objectContexts\":[{\"objectRids\":[\"ri.phonograph2-objects.main.object.48668bf6-8878-48d2-b8f8-f0017593feb5\"],\"propertyTypeRids\":[\"ri.ontology.main.property.7899aeb4-a389-4f2e-a0fd-e7193a4f6cb1\"]}]},\"status\":\"IN_PROGRESS\"}"
    },
    "errorResponses": [
      {
        "name": "SessionTraceNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given SessionTrace could not be found.",
        "parameters": [
          "sessionTraceId",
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
