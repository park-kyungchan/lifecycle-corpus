---
title: "Update Session Title"
source_url: "https://www.palantir.com/docs/foundry/api/v2/aip-agents-v2-resources/sessions/update-session-title/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Update Session Title

`PUT /api/v2/aipAgents/agents/{agentRid}/sessions/{sessionRid}/updateTitle`

Operation: `v2.updateSessionTitle`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Update the title for a session.
Use this to set a custom title for a session to help identify it in the list of sessions with a Chatbot Studio Agent.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.updateSessionTitle",
    "path": "/api/v2/aipAgents/agents/{agentRid}/sessions/{sessionRid}/updateTitle",
    "operationType": {
      "type": "put",
      "put": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nUpdate the title for a session.\nUse this to set a custom title for a session to help identify it in the list of sessions with a Chatbot Studio Agent.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-write`.\n",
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
        "name": "UpdateSessionTitleRequest",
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
            "name": "title",
            "description": "The new title for the session.\nThe maximum title length is 200 characters. Titles are truncated if they exceed this length.\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "Order status 02/01",
            "children": []
          }
        ]
      },
      "example": "{\"title\":\"Order status 02/01\"}"
    },
    "response": null,
    "errorResponses": [
      {
        "name": "UpdateSessionTitlePermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not updateTitle the Session.",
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
