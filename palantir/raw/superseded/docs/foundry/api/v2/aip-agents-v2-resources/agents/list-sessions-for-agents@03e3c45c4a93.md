---
title: "List Sessions For Chatbot Studio Agents"
source_url: "https://www.palantir.com/docs/foundry/api/v2/aip-agents-v2-resources/agents/list-sessions-for-agents/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Sessions For Chatbot Studio Agents

`GET /api/v2/aipAgents/agents/allSessions`

Operation: `v2.listSessionsForAgents`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

List all conversation sessions between the calling user and all accessible Chatbot Studio Agents that were created by this client.
Sessions are returned in order of most recently updated first.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listSessionsForAgents",
    "path": "/api/v2/aipAgents/agents/allSessions",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nList all conversation sessions between the calling user and all accessible Chatbot Studio Agents that were created by this client.\nSessions are returned in order of most recently updated first.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-write`.\n",
    "scopes": [
      {
        "name": "api:aip-agents-write"
      }
    ],
    "pathParameters": [],
    "queryParameters": [
      {
        "name": "pageSize",
        "description": "The maximum number of sessions to return in a single page. The maximum allowed value is 100.\nDefaults to 100 if not specified.\n",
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
        "name": "AgentsSessionsPage",
        "description": "A page of results for sessions across all accessible Chatbot Studio Agents for the calling user.\nSessions are returned in order of most recently updated first.\n",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"metadata\":{\"updatedTime\":\"2024-10-01T22:04:24.962583055Z\",\"estimatedExpiresTime\":\"2024-10-02T22:04:24.962583055Z\",\"messageCount\":6,\"createdTime\":\"2024-10-01T20:04:24.962583055Z\",\"title\":\"What is the status of my order?\"},\"agentRid\":\"ri.aip-agents..agent.732cd5b4-7ca7-4219-aabb-6e976faf63b1\",\"agentVersion\":\"1.0\",\"rid\":\"ri.aip-agents..session.292db3b2-b653-4de6-971c-7e97a7b881d6\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}",
        "children": [
          {
            "name": "nextPageToken",
            "description": "The page token that should be used when requesting the next page of results.\nEmpty if there are no more results to retrieve.\n",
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
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "Session",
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
                "name": "Session",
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
                    "name": "rid",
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
                    "name": "metadata",
                    "description": "Metadata about the session.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"updatedTime\":\"2024-10-01T22:04:24.962583055Z\",\"estimatedExpiresTime\":\"2024-10-02T22:04:24.962583055Z\",\"messageCount\":6,\"createdTime\":\"2024-10-01T20:04:24.962583055Z\",\"title\":\"What is the status of my order?\"}",
                    "children": [
                      {
                        "name": "title",
                        "description": "The title of the session.",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "What is the status of my order?",
                        "children": []
                      },
                      {
                        "name": "createdTime",
                        "description": "The time the session was created.",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": {
                          "type": "dateTimeFormat",
                          "dateTimeFormat": {}
                        },
                        "example": "2024-10-01T20:04:24.962583055Z",
                        "children": []
                      },
                      {
                        "name": "updatedTime",
                        "description": "The time the session was last updated.",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": {
                          "type": "dateTimeFormat",
                          "dateTimeFormat": {}
                        },
                        "example": "2024-10-01T22:04:24.962583055Z",
                        "children": []
                      },
                      {
                        "name": "messageCount",
                        "description": "The count of messages in the session.\nIncludes both user messages and Chatbot Studio Agent replies, so each complete exchange counts as two messages.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "integerType",
                          "integerType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "6",
                        "children": []
                      },
                      {
                        "name": "estimatedExpiresTime",
                        "description": "The estimated time at which the session is due to expire.\nOnce a session has expired, it can no longer be accessed and a new session must be created.\nThe expiry time is automatically extended when new exchanges are added to the session.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": {
                          "type": "dateTimeFormat",
                          "dateTimeFormat": {}
                        },
                        "example": "2024-10-02T22:04:24.962583055Z",
                        "children": []
                      }
                    ]
                  },
                  {
                    "name": "agentRid",
                    "description": "The Resource Identifier (RID) of the Chatbot Studio Agent associated with the session.",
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
                  },
                  {
                    "name": "agentVersion",
                    "description": "The version of the Chatbot Studio Agent associated with the session.\nThis can be set by clients on session creation.\nIf not specified, defaults to use the latest published version of the Chatbot Studio Agent at session creation time.\n",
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
      "example": "{\"data\":[{\"metadata\":{\"updatedTime\":\"2024-10-01T22:04:24.962583055Z\",\"estimatedExpiresTime\":\"2024-10-02T22:04:24.962583055Z\",\"messageCount\":6,\"createdTime\":\"2024-10-01T20:04:24.962583055Z\",\"title\":\"What is the status of my order?\"},\"agentRid\":\"ri.aip-agents..agent.732cd5b4-7ca7-4219-aabb-6e976faf63b1\",\"agentVersion\":\"1.0\",\"rid\":\"ri.aip-agents..session.292db3b2-b653-4de6-971c-7e97a7b881d6\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}"
    },
    "errorResponses": [
      {
        "name": "GetAllSessionsAgentsPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The calling user does not have permission to list all sessions across all Chatbot Studio Agents.\nListing all sessions across all Chatbot Studio Agents requires the `api:aip-agents-write` scope.\n",
        "parameters": []
      },
      {
        "name": "ListSessionsForAgentsPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not allSessions the Agent.",
        "parameters": []
      }
    ]
  }
}
```
