---
title: "Get Chatbot Studio Agent"
source_url: "https://www.palantir.com/docs/foundry/api/v2/aip-agents-v2-resources/agents/get-agent/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Chatbot Studio Agent

`GET /api/v2/aipAgents/agents/{agentRid}`

Operation: `v2.getAgent`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Get details for a Chatbot Studio Agent.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getAgent",
    "path": "/api/v2/aipAgents/agents/{agentRid}",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nGet details for a Chatbot Studio Agent.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-read`.\n",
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
      }
    ],
    "queryParameters": [
      {
        "name": "version",
        "description": "The version of the Chatbot Studio Agent to retrieve. If not specified, the latest published version will be returned.\n",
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
        "name": "Agent",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"metadata\":{\"displayName\":\"Supply Chain Support Agent\",\"suggestedPrompts\":[\"What is the status of my order?\",\"How do I track my shipment?\"],\"description\":\"An intelligent assistant to help answer questions about supply chain operations.\",\"inputPlaceholder\":\"Ask about supply chain operations...\"},\"rid\":\"ri.aip-agents..agent.732cd5b4-7ca7-4219-aabb-6e976faf63b1\",\"version\":\"1.0\",\"parameters\":{\"customerName\":{\"access\":\"READ_ONLY\",\"description\":\"The name of the customer to answer supply chain-related questions for.\"}}}",
        "children": [
          {
            "name": "rid",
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
            "name": "version",
            "description": "The version of this instance of the Chatbot Studio Agent.",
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
            "name": "metadata",
            "description": "Metadata for a Chatbot Studio Agent.",
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": true,
            "format": null,
            "example": "{\"displayName\":\"Supply Chain Support Agent\",\"suggestedPrompts\":[\"What is the status of my order?\",\"How do I track my shipment?\"],\"description\":\"An intelligent assistant to help answer questions about supply chain operations.\",\"inputPlaceholder\":\"Ask about supply chain operations...\"}",
            "children": [
              {
                "name": "displayName",
                "description": "The name of the Chatbot Studio Agent.",
                "generalDescription": null,
                "type": {
                  "type": "stringType",
                  "stringType": {}
                },
                "required": true,
                "format": null,
                "example": "Supply Chain Support Agent",
                "children": []
              },
              {
                "name": "description",
                "description": "The description for the Chatbot Studio Agent.",
                "generalDescription": null,
                "type": {
                  "type": "stringType",
                  "stringType": {}
                },
                "required": false,
                "format": null,
                "example": "An intelligent assistant to help answer questions about supply chain operations.",
                "children": []
              },
              {
                "name": "inputPlaceholder",
                "description": "The default text to show as the placeholder input for chats with the Chatbot Studio Agent.",
                "generalDescription": null,
                "type": {
                  "type": "stringType",
                  "stringType": {}
                },
                "required": false,
                "format": null,
                "example": "Ask about supply chain operations...",
                "children": []
              },
              {
                "name": "suggestedPrompts",
                "description": "Prompts to show to the user as example messages to start a conversation with the Chatbot Studio Agent.\n",
                "generalDescription": null,
                "type": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "string",
                    "listItemType": {
                      "type": "stringType",
                      "stringType": {}
                    }
                  }
                },
                "required": false,
                "format": null,
                "example": "[\"What is the status of my order?\",\"How do I track my shipment?\"]",
                "children": []
              }
            ]
          },
          {
            "name": "parameters",
            "description": "The types and names of variables configured for the Chatbot Studio Agent in [AIP Chatbot Studio](/docs/foundry/chatbot-studio/overview/) in the [application state](/docs/foundry/chatbot-studio/application-state/).\nThese variables can be used to send custom values in prompts sent to a Chatbot Studio Agent to customize and control the Chatbot Studio Agent's behavior.\n",
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "ParameterId",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "Parameter",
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
                "name": "Parameter",
                "description": "A variable configured in the application state of a Chatbot Studio Agent in [AIP Chatbot Studio](/docs/foundry/chatbot-studio/overview/).\n",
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
                    "name": "parameterType",
                    "description": "Details of the types of values accepted and defaults for this variable.",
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
                    "example": "",
                    "children": [
                      {
                        "name": "string",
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
                            "name": "defaultValue",
                            "description": "The default value to use for this variable.",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": "unknown",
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
                            "name": "expectedObjectTypes",
                            "description": "The types of objects that are expected in ObjectSet values passed for this variable.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "ObjectTypeId",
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
                                "name": "ObjectTypeId",
                                "description": "The unique identifier (ID) for an object type. This can be viewed in [Ontology Manager](/docs/foundry/ontology-manager/overview/).",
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
                    "name": "access",
                    "description": "The access mode controls how the Chatbot Studio Agent is able to interact with the variable.",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "READ_ONLY",
                          "READ_WRITE"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "READ_ONLY",
                    "children": []
                  },
                  {
                    "name": "description",
                    "description": "A description to explain the use of this variable.\nThis description is injected into the Chatbot Studio Agent's prompt to provide context for when to use the variable.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "The name of the customer to answer supply chain-related questions for.",
                    "children": []
                  }
                ]
              }
            ]
          }
        ]
      },
      "example": "{\"metadata\":{\"displayName\":\"Supply Chain Support Agent\",\"suggestedPrompts\":[\"What is the status of my order?\",\"How do I track my shipment?\"],\"description\":\"An intelligent assistant to help answer questions about supply chain operations.\",\"inputPlaceholder\":\"Ask about supply chain operations...\"},\"rid\":\"ri.aip-agents..agent.732cd5b4-7ca7-4219-aabb-6e976faf63b1\",\"version\":\"1.0\",\"parameters\":{\"customerName\":{\"access\":\"READ_ONLY\",\"description\":\"The name of the customer to answer supply chain-related questions for.\"}}}"
    },
    "errorResponses": [
      {
        "name": "NoPublishedAgentVersion",
        "errorCode": "INVALID_ARGUMENT",
        "description": "Failed to retrieve the latest published version of the Chatbot Studio Agent because the Chatbot Studio Agent has no published versions.\nTry publishing the Chatbot Studio Agent in AIP Chatbot Studio to use the latest published version, or specify the version of the Chatbot Studio Agent to use.\n",
        "parameters": [
          "agentRid"
        ]
      },
      {
        "name": "InvalidAgentVersion",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The provided version string is not a valid format for a Chatbot Studio Agent version.\n",
        "parameters": [
          "agentRid",
          "version"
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
        "name": "AgentVersionNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given AgentVersion could not be found.",
        "parameters": [
          "agentRid",
          "agentVersionString"
        ]
      }
    ]
  }
}
```
