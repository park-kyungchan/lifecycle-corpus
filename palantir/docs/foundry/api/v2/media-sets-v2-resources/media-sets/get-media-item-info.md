---
title: "Get Media Item Info"
source_url: "https://www.palantir.com/docs/foundry/api/v2/media-sets-v2-resources/media-sets/get-media-item-info/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Media Item Info

`GET /api/v2/mediasets/{mediaSetRid}/items/{mediaItemRid}`

Operation: `v2.getMediaItemInfo`

Gets information about the media item.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getMediaItemInfo",
    "path": "/api/v2/mediasets/{mediaSetRid}/items/{mediaItemRid}",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Gets information about the media item.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-read`.\n",
    "scopes": [
      {
        "name": "api:mediasets-read"
      }
    ],
    "pathParameters": [
      {
        "name": "mediaSetRid",
        "description": "The RID of the media set.\n",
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
        "name": "mediaItemRid",
        "description": "The RID of the media item.\n",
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
    "queryParameters": [],
    "request": null,
    "response": {
      "body": {
        "name": "GetMediaItemInfoResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"viewRid\":\"ri.mio.main.view.1\",\"logicalTimestamp\":12345,\"path\":\"example.png\",\"attribution\":{\"creatorId\":1,\"creationTimestamp\":\"2020-07-10 15:00:00.000\"},\"originallyUploadedFileMimeType\":\"image/png\"}",
        "children": [
          {
            "name": "viewRid",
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
          },
          {
            "name": "path",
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
          },
          {
            "name": "logicalTimestamp",
            "description": "A number representing a logical ordering to be used for transactions, etc.\nThis can be interpreted as a timestamp in microseconds, but may differ slightly from system clock time due \nto clock drift and slight adjustments for the sake of ordering.\n\nOnly positive timestamps (representing times after epoch) are supported.\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": {
              "type": "longFormat",
              "longFormat": {}
            },
            "example": "",
            "children": []
          },
          {
            "name": "attribution",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": false,
            "format": null,
            "example": "",
            "children": [
              {
                "name": "creatorId",
                "description": "A Foundry User ID.\n",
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
                "example": "dd05feb8-662a-445d-8f4c-ce92d46bedeb",
                "children": []
              },
              {
                "name": "creationTimestamp",
                "description": "The timestamp when the media item was created, in ISO 8601 timestamp format.",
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
                "example": "",
                "children": []
              }
            ]
          },
          {
            "name": "originallyUploadedFileMimeType",
            "description": "The [media type](https://www.iana.org/assignments/media-types/media-types.xhtml) of the file or attachment.\nExamples: `application/json`, `application/pdf`, `application/octet-stream`, `image/jpeg`\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": null,
            "example": "application/pdf",
            "children": []
          },
          {
            "name": "mimeType",
            "description": "The [media type](https://www.iana.org/assignments/media-types/media-types.xhtml) of the file or attachment.\nExamples: `application/json`, `application/pdf`, `application/octet-stream`, `image/jpeg`\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": null,
            "example": "application/pdf",
            "children": []
          },
          {
            "name": "sizeBytes",
            "description": "Deprecated: use `sizeBytesLong`. Omitted for items of 2 GiB or larger.\n",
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
            "name": "sizeBytesLong",
            "description": "The size of the media item in bytes.",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": {
              "type": "longFormat",
              "longFormat": {}
            },
            "example": "72526847",
            "children": []
          }
        ]
      },
      "example": "{\"viewRid\":\"ri.mio.main.view.1\",\"logicalTimestamp\":12345,\"path\":\"example.png\",\"attribution\":{\"creatorId\":1,\"creationTimestamp\":\"2020-07-10 15:00:00.000\"},\"originallyUploadedFileMimeType\":\"image/png\"}"
    },
    "errorResponses": []
  }
}
```
