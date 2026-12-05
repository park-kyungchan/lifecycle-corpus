---
title: "List Chatbot Studio Agent Versions"
source_url: "https://www.palantir.com/docs/foundry/api/v2/aip-agents-v2-resources/agent-versions/list-agent-versions/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Chatbot Studio Agent Versions

`GET /api/v2/aipAgents/agents/{agentRid}/agentVersions`

Operation: `v2.listAgentVersions`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

List all versions for a Chatbot Studio Agent.
Versions are returned in descending order, by most recent versions first.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listAgentVersions",
    "path": "/api/v2/aipAgents/agents/{agentRid}/agentVersions",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nList all versions for a Chatbot Studio Agent.\nVersions are returned in descending order, by most recent versions first.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-read`.\n",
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
        "name": "pageSize",
        "description": "The page size to use for the endpoint.",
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
        "description": "The page token indicates where to start paging. This should be omitted from the first page's request.\nTo fetch the next page, clients should take the value from the `nextPageToken` field of the previous response\nand use it to populate the `pageToken` field of the next request.",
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
        "name": "ListAgentVersionsResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"string\":\"1.0\",\"version\":{\"major\":1,\"minor\":2}}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "AgentVersion",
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
                "name": "AgentVersion",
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
      "example": "{\"data\":[{\"string\":\"1.0\",\"version\":{\"major\":1,\"minor\":2}}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}"
    },
    "errorResponses": [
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
