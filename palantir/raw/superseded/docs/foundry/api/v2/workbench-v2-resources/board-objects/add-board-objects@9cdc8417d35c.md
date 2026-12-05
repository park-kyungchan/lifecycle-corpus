---
title: "Add Board Objects"
source_url: "https://www.palantir.com/docs/foundry/api/v2/workbench-v2-resources/board-objects/add-board-objects/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Add Board Objects

`PUT /api/v2/workbench/boards/{boardRid}/objects/add`

Operation: `v2.addBoardObjects`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Adds Foundry Objects to a Workbench Board. This operation links the objects to the board,
allowing them to be tracked within the board's workflow. If no state is specified, the objects
will be placed in the board's default state (first column).


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:workbench-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.addBoardObjects",
    "path": "/api/v2/workbench/boards/{boardRid}/objects/add",
    "operationType": {
      "type": "put",
      "put": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nAdds Foundry Objects to a Workbench Board. This operation links the objects to the board,\nallowing them to be tracked within the board's workflow. If no state is specified, the objects\nwill be placed in the board's default state (first column).\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:workbench-write`.\n",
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
        "name": "AddBoardObjectsRequest",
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
            "description": "The RIDs of the Foundry Objects to add to the board",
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
            "description": "Optional state (column) to place the objects in. If not specified, the objects will be\nplaced in the board's default state (the first state in the board's configured order).\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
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
        "name": "ObjectAlreadyOnBoard",
        "errorCode": "CONFLICT",
        "description": "One or more objects are already on the specified board and cannot be added again.\n",
        "parameters": [
          "objectRids"
        ]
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
        "name": "BoardHasNoDefaultState",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The board has no default state configured and no state was specified in the request.\n",
        "parameters": []
      },
      {
        "name": "ObjectNotFound",
        "errorCode": "NOT_FOUND",
        "description": "One or more Foundry Objects could not be found or accessed.\n",
        "parameters": [
          "objectRids"
        ]
      },
      {
        "name": "ObjectTypeNotSupported",
        "errorCode": "INVALID_ARGUMENT",
        "description": "One or more objects do not implement the interface type or object type required by the board.\n",
        "parameters": [
          "objectRids"
        ]
      },
      {
        "name": "BoardInterfaceTypeNotSet",
        "errorCode": "FAILED_PRECONDITION",
        "description": "The board requires an interface type to be configured before objects can be added.\n",
        "parameters": []
      },
      {
        "name": "ObjectSecurityNotSatisfied",
        "errorCode": "INVALID_ARGUMENT",
        "description": "One or more objects do not satisfy the security requirements of the board.\n",
        "parameters": [
          "objectRids"
        ]
      },
      {
        "name": "BoardExceededItemLimit",
        "errorCode": "INVALID_ARGUMENT",
        "description": "Adding the requested objects would exceed the maximum number of items allowed on the board.\n",
        "parameters": [
          "currentItems",
          "maxItems"
        ]
      },
      {
        "name": "BoardOperationNotSupported",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The requested operation cannot be performed on this board.\n",
        "parameters": []
      },
      {
        "name": "AddBoardObjectsPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not add the BoardObject.",
        "parameters": [
          "boardRid"
        ]
      }
    ]
  }
}
```
