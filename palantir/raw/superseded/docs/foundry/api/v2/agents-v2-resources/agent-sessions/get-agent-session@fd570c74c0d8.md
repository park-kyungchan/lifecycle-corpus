---
title: "Get Agent Session"
source_url: "https://www.palantir.com/docs/foundry/api/v2/agents-v2-resources/agent-sessions/get-agent-session/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Agent Session

`GET /api/v2/agents/agentSessions/{agentSessionId}`

Operation: `v2.getAgentSession`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Get the metadata of an Agent session.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:agents-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getAgentSession",
    "path": "/api/v2/agents/agentSessions/{agentSessionId}",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nGet the metadata of an Agent session.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:agents-read`.\n",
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
        "name": "AgentSession",
        "description": null,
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
        "name": "UnsupportedAgent",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The Agent is not supported by this API.",
        "parameters": []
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
