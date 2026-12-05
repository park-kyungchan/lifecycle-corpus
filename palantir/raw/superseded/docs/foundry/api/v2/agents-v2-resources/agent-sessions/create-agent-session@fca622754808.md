---
title: "Create Agent Session"
source_url: "https://www.palantir.com/docs/foundry/api/v2/agents-v2-resources/agent-sessions/create-agent-session/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Agent Session

`POST /api/v2/agents/agentSessions`

Operation: `v2.createAgentSession`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Create a session for the specified Agent version. Creating a session runs Agent logic and may modify
platform data.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:agents-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.createAgentSession",
    "path": "/api/v2/agents/agentSessions",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nCreate a session for the specified Agent version. Creating a session runs Agent logic and may modify\nplatform data.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:agents-write`.\n",
    "scopes": [
      {
        "name": "api:agents-write"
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
        "name": "CreateAgentSessionRequest",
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
            "name": "agent",
            "description": "Identifies an Agent.",
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "agentApiName": {
                    "type": "objectType",
                    "objectType": {}
                  }
                }
              }
            },
            "required": true,
            "format": null,
            "example": "{\"type\":\"agentApiName\",\"ontology\":\"customer-service\",\"agentApiName\":\"customerSupportAgent\"}",
            "children": [
              {
                "name": "agentApiName",
                "description": "Identifies an Agent by its API name within an ontology.",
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
                    "name": "ontology",
                    "description": "The API name or RID of the Ontology. To find the API name or RID, use the **List Ontologies** endpoint or\ncheck the **Ontology Manager**.\n",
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
                    "name": "agentApiName",
                    "description": "The name of the Agent in the API.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "customerSupportAgent",
                    "children": []
                  }
                ]
              }
            ]
          },
          {
            "name": "arguments",
            "description": "Values for the creation arguments.\n\nA missing key is treated as as `undefined`. A present key with an empty value is treated as `null`.\n",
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
            "name": "agentVersion",
            "description": "The Agent version the session was created for.",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "1.2.0",
            "children": []
          }
        ]
      },
      "example": "{\"agent\":{\"type\":\"agentApiName\",\"ontology\":\"customer-service\",\"agentApiName\":\"customerSupportAgent\"},\"agentVersion\":\"1.2.0\",\"arguments\":{\"customer\":{\"name\":\"Alice\"}}}"
    },
    "response": {
      "body": {
        "name": "AgentSession",
        "description": "The created AgentSession",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"agentRid\":\"ri.agent-engine..agent-definition.0b1a801c-de31-4c3d-96a6-e8a1a6a0c1b2\",\"agentVersion\":\"1.2.0\",\"id\":\"3fa85f64-5717-4562-b3fc-2c963f66afa6\",\"agentApiNameIdentifier\":{\"agentApiName\":\"customerSupportAgent\",\"ontology\":\"example-ontology\"}}",
        "children": [
          {
            "name": "id",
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
          },
          {
            "name": "agentRid",
            "description": "The Agent the session was created for.",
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
            "example": "ri.agent-engine..agent-definition.0b1a801c-de31-4c3d-96a6-e8a1a6a0c1b2",
            "children": []
          },
          {
            "name": "agentApiNameIdentifier",
            "description": "The Agent API name and ontology RID for the Agent the session was created for.\nEmpty if the Agent does not have an ontology binding.\n",
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": false,
            "format": null,
            "example": "{\"agentApiName\":\"customerSupportAgent\",\"ontology\":\"example-ontology\"}",
            "children": [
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
                "example": "",
                "children": []
              },
              {
                "name": "agentApiName",
                "description": "The name of the Agent in the API.",
                "generalDescription": null,
                "type": {
                  "type": "stringType",
                  "stringType": {}
                },
                "required": true,
                "format": null,
                "example": "customerSupportAgent",
                "children": []
              }
            ]
          },
          {
            "name": "agentVersion",
            "description": "The Agent version the session was created for.",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "1.2.0",
            "children": []
          }
        ]
      },
      "example": "{\"agentRid\":\"ri.agent-engine..agent-definition.0b1a801c-de31-4c3d-96a6-e8a1a6a0c1b2\",\"agentVersion\":\"1.2.0\",\"id\":\"3fa85f64-5717-4562-b3fc-2c963f66afa6\",\"agentApiNameIdentifier\":{\"agentApiName\":\"customerSupportAgent\",\"ontology\":\"example-ontology\"}}"
    },
    "errorResponses": [
      {
        "name": "AgentDefinitionNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Agent could not be found.",
        "parameters": [
          "agentDefinitionApiName"
        ]
      },
      {
        "name": "OntologyNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested Ontology is not found, or the client token does not have access to it.",
        "parameters": [
          "ontologyRid",
          "apiName"
        ]
      },
      {
        "name": "CreateAgentSessionFailed",
        "errorCode": "INTERNAL",
        "description": "The Agent session could not be started.",
        "parameters": [
          "ontology",
          "agentApiName",
          "agentVersion"
        ]
      },
      {
        "name": "CreateAgentSessionPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not create the AgentSession.",
        "parameters": []
      },
      {
        "name": "AgentDefinitionVersionNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given AgentDefinitionVersion could not be found.",
        "parameters": [
          "agentDefinitionVersionVersion",
          "agentDefinitionApiName"
        ]
      }
    ]
  }
}
```
