---
title: "Delete Session"
source_url: "https://www.palantir.com/docs/foundry/api/v2/aip-agents-v2-resources/sessions/delete-session/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Delete Session

`DELETE /api/v2/aipAgents/agents/{agentRid}/sessions/{sessionRid}`

Operation: `v2.deleteSession`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Delete a conversation session between the calling user and a Chatbot Studio Agent.
Once deleted, the session can no longer be accessed and will not appear in session lists.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.deleteSession",
    "path": "/api/v2/aipAgents/agents/{agentRid}/sessions/{sessionRid}",
    "operationType": {
      "type": "delete",
      "delete": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nDelete a conversation session between the calling user and a Chatbot Studio Agent.\nOnce deleted, the session can no longer be accessed and will not appear in session lists.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-write`.\n",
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
    "request": null,
    "response": null,
    "errorResponses": [
      {
        "name": "DeleteSessionPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not delete the Session.",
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
