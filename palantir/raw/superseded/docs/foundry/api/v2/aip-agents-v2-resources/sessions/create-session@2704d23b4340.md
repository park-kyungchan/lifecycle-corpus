---
title: "Create Session"
source_url: "https://www.palantir.com/docs/foundry/api/v2/aip-agents-v2-resources/sessions/create-session/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Session

`POST /api/v2/aipAgents/agents/{agentRid}/sessions`

Operation: `v2.createSession`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Create a new conversation session between the calling user and a Chatbot Studio Agent.
Use `blockingContinue` or `streamingContinue` to start adding exchanges to the session.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.createSession",
    "path": "/api/v2/aipAgents/agents/{agentRid}/sessions",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nCreate a new conversation session between the calling user and a Chatbot Studio Agent.\nUse `blockingContinue` or `streamingContinue` to start adding exchanges to the session.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:aip-agents-write`.\n",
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
        "name": "CreateSessionRequest",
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
            "name": "agentVersion",
            "description": "The version of the Chatbot Studio Agent associated with the session.\nThis can be set by clients on session creation.\nIf not specified, defaults to use the latest published version of the Chatbot Studio Agent at session creation time.\n",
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
      "example": "{\"agentVersion\":\"1.0\"}"
    },
    "response": {
      "body": {
        "name": "Session",
        "description": "The created Session",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"metadata\":{\"updatedTime\":\"2024-10-01T22:04:24.962583055Z\",\"estimatedExpiresTime\":\"2024-10-02T22:04:24.962583055Z\",\"messageCount\":6,\"createdTime\":\"2024-10-01T20:04:24.962583055Z\",\"title\":\"What is the status of my order?\"},\"agentRid\":\"ri.aip-agents..agent.732cd5b4-7ca7-4219-aabb-6e976faf63b1\",\"agentVersion\":\"1.0\",\"rid\":\"ri.aip-agents..session.292db3b2-b653-4de6-971c-7e97a7b881d6\"}",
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
      },
      "example": "{\"metadata\":{\"updatedTime\":\"2024-10-01T22:04:24.962583055Z\",\"estimatedExpiresTime\":\"2024-10-02T22:04:24.962583055Z\",\"messageCount\":6,\"createdTime\":\"2024-10-01T20:04:24.962583055Z\",\"title\":\"What is the status of my order?\"},\"agentRid\":\"ri.aip-agents..agent.732cd5b4-7ca7-4219-aabb-6e976faf63b1\",\"agentVersion\":\"1.0\",\"rid\":\"ri.aip-agents..session.292db3b2-b653-4de6-971c-7e97a7b881d6\"}"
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
        "name": "ObjectTypeIdsNotFound",
        "errorCode": "NOT_FOUND",
        "description": "Some object types are configured for use by the Chatbot Studio Agent but could not be found.\nThe object types either do not exist or the client token does not have access.\nObject types can be checked by listing available object types through the API, or searching in [Ontology Manager](/docs/foundry/ontology-manager/overview/).\n",
        "parameters": [
          "agentRid",
          "sessionRid",
          "objectTypeIds"
        ]
      },
      {
        "name": "ObjectTypeRidsNotFound",
        "errorCode": "NOT_FOUND",
        "description": "Some object types are configured for use by the Chatbot Studio Agent but could not be found.\nThe object types either do not exist or the client token does not have access.\nObject types can be checked by listing available object types through the API, or searching in [Ontology Manager](/docs/foundry/ontology-manager/overview/).\n",
        "parameters": [
          "agentRid",
          "sessionRid",
          "objectTypeRids"
        ]
      },
      {
        "name": "FunctionLocatorNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The specified function locator is configured for use by the Chatbot Studio Agent but could not be found.\nThe function type or version may not exist or the client token does not have access.\n",
        "parameters": [
          "agentRid",
          "sessionRid",
          "functionRid",
          "functionVersion"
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
        "name": "OntologyEntitiesNotFound",
        "errorCode": "NOT_FOUND",
        "description": "Some ontology types are configured for use by the Chatbot Studio Agent but could not be found.\nThe types either do not exist or the client token does not have access.\nObject types and their link types can be checked by listing available object/link types through the API, or searching in [Ontology Manager](/docs/foundry/ontology-manager/overview/).\n",
        "parameters": [
          "agentRid",
          "sessionRid",
          "objectTypeRids",
          "linkTypeRids"
        ]
      },
      {
        "name": "UnsupportedLanguageModelRid",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The Chatbot Studio Agent is configured with a language model that is not supported or could not be resolved.\nThis can surface at runtime if the model was deprecated or is not accessible to the calling token.\nUpdate the Chatbot Studio Agent's language model in AIP Chatbot Studio.\n",
        "parameters": [
          "agentRid",
          "sessionRid",
          "languageModelRid",
          "modelPurpose"
        ]
      },
      {
        "name": "ActionTypeNotFound",
        "errorCode": "INVALID_ARGUMENT",
        "description": "An action tool configured on the Chatbot Studio Agent references an action type that could not be found.\nThis can surface at runtime if the action type was deleted or is not accessible to the calling token.\nVerify the action type exists and is accessible, then review the Chatbot Studio Agent's tools in AIP Chatbot Studio.\n",
        "parameters": [
          "agentRid",
          "sessionRid",
          "actionRid"
        ]
      },
      {
        "name": "CreateSessionPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not create the Session.",
        "parameters": [
          "agentRid"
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
      },
      {
        "name": "SessionNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Session could not be found.",
        "parameters": [
          "agentRid",
          "sessionRid"
        ]
      }
    ]
  }
}
```
