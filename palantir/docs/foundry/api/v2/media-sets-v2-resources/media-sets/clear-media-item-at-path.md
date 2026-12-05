---
title: "Clear Media Item At Path"
source_url: "https://www.palantir.com/docs/foundry/api/v2/media-sets-v2-resources/media-sets/clear-media-item-at-path/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Clear Media Item At Path

`DELETE /api/v2/mediasets/{mediaSetRid}/items/clearAtPath`

Operation: `v2.clearMediaItemAtPath`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Clears (soft-deletes) the media item at the specified path within a media set, making it and all older
media items at that path un-retrievable.

A branch name, branch RID, or view RID may optionally be specified. If none is specified,
the item will be cleared from the default branch. If more than one is specified, an error is thrown.

For transactional media sets, a transaction ID must be provided. The deletion will not be
visible until the transaction is committed.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.clearMediaItemAtPath",
    "path": "/api/v2/mediasets/{mediaSetRid}/items/clearAtPath",
    "operationType": {
      "type": "delete",
      "delete": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nClears (soft-deletes) the media item at the specified path within a media set, making it and all older\nmedia items at that path un-retrievable.\n\nA branch name, branch RID, or view RID may optionally be specified. If none is specified,\nthe item will be cleared from the default branch. If more than one is specified, an error is thrown.\n\nFor transactional media sets, a transaction ID must be provided. The deletion will not be\nvisible until the transaction is committed.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-write`.\n",
    "scopes": [
      {
        "name": "api:mediasets-write"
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
      }
    ],
    "queryParameters": [
      {
        "name": "mediaItemPath",
        "description": "The path of the media item to clear.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "q3-data%2fmy-file.png",
        "children": []
      },
      {
        "name": "branchName",
        "description": "Specifies the specific branch by name from which this media item will be cleared. May not be provided if branch rid or view rid are provided.",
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
        "description": "Specifies the specific branch by rid from which this media item will be cleared. May not be provided if branch name or view rid are provided.",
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
        "description": "Specifies the specific view by rid from which this media item will be cleared. May not be provided if branch name or branch rid are provided.",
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
        "description": "The ID of the transaction associated with this request. Required if this is a transactional media set.\n",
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
    "request": null,
    "response": null,
    "errorResponses": []
  }
}
```
