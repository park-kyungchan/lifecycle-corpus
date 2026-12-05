---
title: "Send Event"
source_url: "https://www.palantir.com/docs/foundry/api/v2/agents-v2-resources/agent-sessions/send-event/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Send Event

`POST /api/v2/agents/agentSessions/{agentSessionId}/sendEvent`

Operation: `v2.sendEvent`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Send an event to the specified Agent session. Handling an event runs Agent logic and may modify platform data. An
`accepted` result confirms that the event was accepted for handling. Retry a `sessionNotReady` result after a short delay.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:agents-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.sendEvent",
    "path": "/api/v2/agents/agentSessions/{agentSessionId}/sendEvent",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nSend an event to the specified Agent session. Handling an event runs Agent logic and may modify platform data. An\n`accepted` result confirms that the event was accepted for handling. Retry a `sessionNotReady` result after a short delay.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:agents-write`.\n",
    "scopes": [
      {
        "name": "api:agents-write"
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
    "request": {
      "body": {
        "name": "SendEventRequest",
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
            "name": "event",
            "description": "An event sent to an Agent session.",
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": true,
            "format": null,
            "example": "{\"id\":\"b6d7e105-1793-47e9-a34b-72ecce7aef20\",\"eventType\":\"@platform/send-user-message\",\"payload\":{\"parts\":[{\"type\":\"text\",\"text\":\"Where is my order?\"}]}}",
            "children": [
              {
                "name": "id",
                "description": "A caller-generated key for the event. Within a session, only the first event submitted with a given identifier\nis handled. Reuse an identifier only when retrying the same event.\n",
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
                "example": "b6d7e105-1793-47e9-a34b-72ecce7aef20",
                "children": []
              },
              {
                "name": "eventType",
                "description": "Discriminator value that the Agent uses to select an event handler.",
                "generalDescription": null,
                "type": {
                  "type": "stringType",
                  "stringType": {}
                },
                "required": true,
                "format": null,
                "example": "userMessage",
                "children": []
              },
              {
                "name": "payload",
                "description": "The expected shape of this value is defined in eventDefinitions on the AgentDefinitionVersion.\nAn empty value is treated as `null`.\n",
                "generalDescription": null,
                "type": {
                  "type": "anyType",
                  "anyType": {}
                },
                "required": false,
                "format": null,
                "example": "{\"name\":\"Alice\"}",
                "children": []
              }
            ]
          }
        ]
      },
      "example": "{\"event\":{\"id\":\"b6d7e105-1793-47e9-a34b-72ecce7aef20\",\"eventType\":\"@platform/send-user-message\",\"payload\":{\"parts\":[{\"type\":\"text\",\"text\":\"Where is my order?\"}]}}}"
    },
    "response": {
      "body": {
        "name": "SendEventResponse",
        "description": "The response to sending an event.",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"result\":{\"type\":\"accepted\",\"consistencyKey\":\"cK_v1_eyJzZXF1ZW5jZU51bWJlciI6NDJ9\"}}",
        "children": [
          {
            "name": "result",
            "description": "The result of sending an event. Indicates whether the event was accepted for asynchronous handling. A\n`sessionNotReady` status means the session has not started and cannot accept events yet. Retry after a short\ndelay.\n",
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "accepted": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "sessionNotReady": {
                    "type": "objectType",
                    "objectType": {}
                  }
                }
              }
            },
            "required": true,
            "format": null,
            "example": "{\"type\":\"accepted\",\"consistencyKey\":\"cK_v1_eyJzZXF1ZW5jZU51bWJlciI6NDJ9\"}",
            "children": [
              {
                "name": "accepted",
                "description": "The event was accepted for asynchronous handling.",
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
                    "name": "consistencyKey",
                    "description": "The consistency key for the accepted event. Can be passed to the `getSessionState` endpoint to ensure that\nthe returned state includes the result of handling the event.\n",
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
              },
              {
                "name": "sessionNotReady",
                "description": "The session has not started and cannot accept events yet. Retry after a short delay.",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": []
              }
            ]
          }
        ]
      },
      "example": "{\"result\":{\"type\":\"accepted\",\"consistencyKey\":\"cK_v1_eyJzZXF1ZW5jZU51bWJlciI6NDJ9\"}}"
    },
    "errorResponses": [
      {
        "name": "SendEventPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not sendEvent the AgentSession.",
        "parameters": [
          "agentSessionId"
        ]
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
