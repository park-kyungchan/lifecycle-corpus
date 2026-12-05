---
title: "Get Chatbot Studio Agent Version"
source_url: "https://www.palantir.com/docs/foundry/api/v2/aip-agents-v2-resources/agent-versions/get-agent-version/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Chatbot Studio Agent Version

`GET /api/v2/aipAgents/agents/{agentRid}/agentVersions/{agentVersionString}`

Operation: `v2.getAgentVersion`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Get version details for a Chatbot Studio Agent.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getAgentVersion",
    "path": "/api/v2/aipAgents/agents/{agentRid}/agentVersions/{agentVersionString}",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nGet version details for a Chatbot Studio Agent.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-read`.\n",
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
        "name": "agentVersionString",
        "description": "The semantic version of the Chatbot Studio Agent, formatted as \"majorVersion.minorVersion\".",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "1.0",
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
        "name": "AgentVersion",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"string\":\"1.0\",\"version\":{\"major\":1,\"minor\":2}}",
        "children": [
          {
            "name": "string",
            "description": "The semantic version of the Chatbot Studio Agent, formatted as \"majorVersion.minorVersion\".",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "1.0",
            "children": []
          },
          {
            "name": "version",
            "description": "Semantic version details of the Chatbot Studio Agent.",
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": true,
            "format": null,
            "example": "{\"major\":1,\"minor\":2}",
            "children": [
              {
                "name": "major",
                "description": "The major version of the Chatbot Studio Agent. Incremented every time the Chatbot Studio Agent is published.",
                "generalDescription": null,
                "type": {
                  "type": "integerType",
                  "integerType": {}
                },
                "required": true,
                "format": null,
                "example": "1",
                "children": []
              },
              {
                "name": "minor",
                "description": "The minor version of the Chatbot Studio Agent. Incremented every time the Chatbot Studio Agent is saved.",
                "generalDescription": null,
                "type": {
                  "type": "integerType",
                  "integerType": {}
                },
                "required": true,
                "format": null,
                "example": "2",
                "children": []
              }
            ]
          }
        ]
      },
      "example": "{\"string\":\"1.0\",\"version\":{\"major\":1,\"minor\":2}}"
    },
    "errorResponses": [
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
        "name": "NoPublishedAgentVersion",
        "errorCode": "INVALID_ARGUMENT",
        "description": "Failed to retrieve the latest published version of the Chatbot Studio Agent because the Chatbot Studio Agent has no published versions.\nTry publishing the Chatbot Studio Agent in AIP Chatbot Studio to use the latest published version, or specify the version of the Chatbot Studio Agent to use.\n",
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
