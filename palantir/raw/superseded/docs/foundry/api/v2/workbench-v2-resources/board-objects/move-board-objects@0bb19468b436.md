---
title: "Move Board Objects"
source_url: "https://www.palantir.com/docs/foundry/api/v2/workbench-v2-resources/board-objects/move-board-objects/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Move Board Objects

`PUT /api/v2/workbench/boards/{boardRid}/objects/move`

Operation: `v2.moveBoardObjects`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Moves Foundry Objects from their current state to a different state on a Workbench Board.
This operation preserves the objects' board item identifiers and edit history, allowing users
to track the objects' progression through workflow states.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:workbench-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.moveBoardObjects",
    "path": "/api/v2/workbench/boards/{boardRid}/objects/move",
    "operationType": {
      "type": "put",
      "put": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nMoves Foundry Objects from their current state to a different state on a Workbench Board.\nThis operation preserves the objects' board item identifiers and edit history, allowing users\nto track the objects' progression through workflow states.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:workbench-write`.\n",
    "scopes": [
      {
        "name": "api:workbench-write"
      }
    ],
    "pathParameters": [
      {
        "name": "boardRid",
        "description": "The unique identifier for a Workbench Board",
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
        "example": "ri.gotham-artifact.0-0.workbench-board.example",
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
        "name": "MoveBoardObjectsRequest",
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
            "name": "objectRids",
            "description": "The RIDs of the Foundry Objects to move",
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "FoundryObjectRid",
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
                "name": "FoundryObjectRid",
                "description": "The unique identifier for a Foundry Object",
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
          },
          {
            "name": "stateId",
            "description": "The destination state (column) to move the objects to",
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
          }
        ]
      },
      "example": "{\"objectRids\":[\"ri.phonograph2-objects.main.object.48668bf6-8878-48d2-b8f8-f0017593feb5\"],\"stateId\":\"3fa85f64-5717-4562-b3fc-2c963f66afa6\"}"
    },
    "response": {
      "body": {
        "name": "EmptySuccessResponse",
        "description": "An empty response object indicating the request was successful",
        "generalDescription": null,
        "type": {
          "type": "anyType",
          "anyType": {}
        },
        "required": true,
        "format": null,
        "example": "",
        "children": []
      },
      "example": ""
    },
    "errorResponses": [
      {
        "name": "ObjectNotOnBoard",
        "errorCode": "NOT_FOUND",
        "description": "One or more objects are not on the specified board and cannot be moved.\n",
        "parameters": []
      },
      {
        "name": "BoardStateNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The specified state does not exist on the board.\n",
        "parameters": [
          "stateId"
        ]
      },
      {
        "name": "BoardOperationNotSupported",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The requested operation cannot be performed on this board.\n",
        "parameters": []
      },
      {
        "name": "MoveBoardObjectsPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not move the BoardObject.",
        "parameters": [
          "boardRid"
        ]
      }
    ]
  }
}
```
