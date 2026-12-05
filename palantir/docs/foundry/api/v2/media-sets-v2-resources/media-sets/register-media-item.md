---
title: "Register Media Item"
source_url: "https://www.palantir.com/docs/foundry/api/v2/media-sets-v2-resources/media-sets/register-media-item/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Register Media Item

`POST /api/v2/mediasets/{mediaSetRid}/items/register`

Operation: `v2.registerMediaItem`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Registers a media item that currently resides in a federated media store. Registration will validate the item
against the media set's schema and perform initial metadata extraction.
This endpoint is only applicable for federated media sets.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.registerMediaItem",
    "path": "/api/v2/mediasets/{mediaSetRid}/items/register",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nRegisters a media item that currently resides in a federated media store. Registration will validate the item\nagainst the media set's schema and perform initial metadata extraction.\nThis endpoint is only applicable for federated media sets.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-write`.\n",
    "scopes": [
      {
        "name": "api:mediasets-write"
      }
    ],
    "pathParameters": [
      {
        "name": "mediaSetRid",
        "description": "The Resource Identifier (RID) of a Media Set in Foundry.",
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
    ],
    "queryParameters": [
      {
        "name": "branchName",
        "description": "Specifies the specific branch by name to which this media item will be registered.",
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
        "name": "viewRid",
        "description": "Specifies the specific view by rid to which this media item will be registered.",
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
      },
      {
        "name": "transactionId",
        "description": "The id of the transaction associated with this request. Required for transactional media sets.",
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
      },
      {
        "name": "preview",
        "description": "A boolean flag that, when set to true, enables the use of beta features in preview mode.",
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
        "name": "RegisterMediaItemRequest",
        "description": "Request to register a media item from a federated store.",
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
            "name": "physicalItemName",
            "description": "The relative path within the federated media store where the media item exists.",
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
            "name": "mediaItemPath",
            "description": "A user-specified identifier for a media item within a media set.\nPaths must be less than 256 characters long.\nIf multiple items are written to the same media set at the same path, then when retrieving by path the media\nitem which was written last is returned.\n",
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
      "example": ""
    },
    "response": {
      "body": {
        "name": "RegisterMediaItemResponse",
        "description": "Response after successfully registering a media item.",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "",
        "children": [
          {
            "name": "mediaItemRid",
            "description": "The Resource Identifier (RID) of an individual Media Item within a Media Set in Foundry.",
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
            "name": "mediaType",
            "description": "The [media type](https://www.iana.org/assignments/media-types/media-types.xhtml) of the file or attachment.\nExamples: `application/json`, `application/pdf`, `application/octet-stream`, `image/jpeg`\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "application/pdf",
            "children": []
          }
        ]
      },
      "example": ""
    },
    "errorResponses": []
  }
}
```
