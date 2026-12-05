---
title: "Get Media Set"
source_url: "https://www.palantir.com/docs/foundry/api/v2/media-sets-v2-resources/media-sets/get-media-set/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Media Set

`GET /api/v2/mediasets/{mediaSetRid}`

Operation: `v2.getMediaSet`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Gets information about the media set.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getMediaSet",
    "path": "/api/v2/mediasets/{mediaSetRid}",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nGets information about the media set.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-read`.\n",
    "scopes": [
      {
        "name": "api:mediasets-read"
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
    "request": null,
    "response": {
      "body": {
        "name": "GetMediaSetResponse",
        "description": "Information about a media set.",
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
            "name": "rid",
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
          },
          {
            "name": "mediaSchema",
            "description": "The schema type of a media set, indicating what type of media items it can contain.",
            "generalDescription": null,
            "type": {
              "type": "enumType",
              "enumType": {
                "items": [
                  "AUDIO",
                  "CAD",
                  "DICOM",
                  "DOCUMENT",
                  "IMAGERY",
                  "MODEL_3D",
                  "MULTIMODAL",
                  "SPREADSHEET",
                  "STREAMING_VIDEO",
                  "TILED_FORMAT",
                  "VIDEO",
                  "EMAIL"
                ]
              }
            },
            "required": true,
            "format": null,
            "example": "",
            "children": []
          },
          {
            "name": "defaultBranchName",
            "description": "A name for a media set branch. Valid branch names must be (a) non-empty, (b) less than 256 characters, and \n(c) not a valid ResourceIdentifier.\n",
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
            "name": "transactionPolicy",
            "description": "The transaction policy for a media set, determining how writes are handled.\n",
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "batchTransactions": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "noTransactions": {
                    "type": "objectType",
                    "objectType": {}
                  }
                }
              }
            },
            "required": true,
            "format": null,
            "example": "",
            "children": [
              {
                "name": "batchTransactions",
                "description": "All writes must be part of a transaction. Transactions are branch-scoped and created by calling\ncreate transaction. Writes are not visible until commit transaction is called.\n",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": []
              },
              {
                "name": "noTransactions",
                "description": "Writes are not part of a transaction and are immediately visible.\nCalls to create transaction or commit transaction will error.\n",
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
          },
          {
            "name": "pathsRequired",
            "description": "Whether media items in this media set require paths.",
            "generalDescription": null,
            "type": {
              "type": "booleanType",
              "booleanType": {}
            },
            "required": true,
            "format": null,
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
