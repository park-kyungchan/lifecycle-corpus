---
title: "Read Original Media Item"
source_url: "https://www.palantir.com/docs/foundry/api/v2/media-sets-v2-resources/media-sets/read-original-media-item/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Read Original Media Item

`GET /api/v2/mediasets/{mediaSetRid}/items/{mediaItemRid}/original`

Operation: `v2.readOriginalMediaItem`

Gets the content of an original file uploaded to the media item, even if it was transformed on upload due to being an additional input format.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.readOriginalMediaItem",
    "path": "/api/v2/mediasets/{mediaSetRid}/items/{mediaItemRid}/original",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Gets the content of an original file uploaded to the media item, even if it was transformed on upload due to being an additional input format.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-read`.\n",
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
      },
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
      }
    ],
    "queryParameters": [],
    "request": null,
    "response": {
      "body": {
        "name": "body",
        "description": "The content stream.",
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
      "example": ""
    },
    "errorResponses": []
  }
}
```
