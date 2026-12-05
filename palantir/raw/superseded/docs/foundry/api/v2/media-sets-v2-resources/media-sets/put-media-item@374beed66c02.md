---
title: "Put Media Item"
source_url: "https://www.palantir.com/docs/foundry/api/v2/media-sets-v2-resources/media-sets/put-media-item/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Put Media Item

`POST /api/v2/mediasets/{mediaSetRid}/items`

Operation: `v2.putMediaItem`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Uploads a media item to an existing media set.
The body of the request must contain the binary content of the file and the `Content-Type` header must be `application/octet-stream`.
A branch name, or branch rid, or view rid may optionally be specified.  If none is specified, the item will be uploaded to the default branch. If more than one is specified, an error is thrown.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.putMediaItem",
    "path": "/api/v2/mediasets/{mediaSetRid}/items",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nUploads a media item to an existing media set.\nThe body of the request must contain the binary content of the file and the `Content-Type` header must be `application/octet-stream`.\nA branch name, or branch rid, or view rid may optionally be specified.  If none is specified, the item will be uploaded to the default branch. If more than one is specified, an error is thrown.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-write`.\n",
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
        "name": "mediaItemPath",
        "description": "An identifier for a media item within a media set. Necessary if the backing media set requires paths.",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": false,
        "format": null,
        "example": "q3-data%2fmy-file.png",
        "children": []
      },
      {
        "name": "branchName",
        "description": "Specifies the specific branch by name to which this media item will be uploaded. May not be provided if branch rid or view rid are provided.",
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
        "name": "branchRid",
        "description": "Specifies the specific branch by rid to which this media item will be uploaded. May not be provided if branch name or view rid are provided.",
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
        "name": "viewRid",
        "description": "Specifies the specific view by rid to which this media item will be uploaded. May not be provided if branch name or branch rid are provided.",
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
        "description": "The id of the transaction associated with this request.  Required if this is a transactional media set.\n",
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
        "name": "mediaItemRid",
        "description": "An optional RID to use for the media item to create. If omitted, the server will automatically generate a\nRID. In most cases, the server-generated RID should be preferred; only specify a custom RID if your\nworkflow strictly requires deterministic or client-controlled identifiers.\nThe RID must be in the format of `ri.mio.<instance>.media-item.<UUID>`, where `<instance>` is the same as \nthe instance part of the media set RID, and `<UUID>` is a UUID.\nAn `InvalidMediaItemRid` error will be thrown if the RID is not in the expected format.\nA `MediaItemRidAlreadyExists` error will be thrown if the media set already contains a media item with the same RID.\n",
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
        "description": "A boolean flag that, when set to true, enables the use of beta features in preview mode.\n",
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
        "name": "body",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": {
          "type": "binaryFormat",
          "binaryFormat": {}
        },
        "example": null,
        "children": []
      },
      "example": null
    },
    "response": {
      "body": {
        "name": "PutMediaItemResponse",
        "description": null,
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
            "name": "mediaSetViewRid",
            "description": "The Resource Identifier (RID) of a single View of a Media Set. A Media Set View is an independent collection of Media Items.",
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
      "example": ""
    },
    "errorResponses": []
  }
}
```
