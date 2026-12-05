---
title: "Create Media Transaction"
source_url: "https://www.palantir.com/docs/foundry/api/v2/media-sets-v2-resources/media-sets/create-media-transaction/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Media Transaction

`POST /api/v2/mediasets/{mediaSetRid}/transactions`

Operation: `v2.createMediaTransaction`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Creates a new transaction. Items uploaded to the media set while this transaction is open will not be reflected until the transaction is committed.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.createMediaTransaction",
    "path": "/api/v2/mediasets/{mediaSetRid}/transactions",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nCreates a new transaction. Items uploaded to the media set while this transaction is open will not be reflected until the transaction is committed.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-write`.\n",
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
        "description": "The branch on which to open the transaction. Defaults to `master` for most enrollments.\n",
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
        "name": "TransactionId",
        "description": "An identifier which represents a transaction on a media set.\n",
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
        "example": "{\"transactionId\":\"550e8400-e29b-41d4-a716-446655440000\"}",
        "children": []
      },
      "example": "{\"transactionId\":\"550e8400-e29b-41d4-a716-446655440000\"}"
    },
    "errorResponses": []
  }
}
```
