---
title: "Generic Symbol"
source_url: "https://www.palantir.com/docs/foundry/api/v2/map-rendering-v2-resources/symbols/generic-symbol/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Generic Symbol

`GET /api/v2/mapRendering/symbols/{symbolId}/generic`

Operation: `v2.genericSymbol`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:map-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.genericSymbol",
    "path": "/api/v2/mapRendering/symbols/{symbolId}/generic",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:map-read`.\n",
    "scopes": [
      {
        "name": "api:map-read"
      }
    ],
    "pathParameters": [
      {
        "name": "symbolId",
        "description": "Unique identifier for a symbol that can be used to fetch the symbol as a PNG using loadGenericSymbol endpoint.\nThe ID is opaque and not meant to be parsed in any way.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "temp",
        "children": []
      }
    ],
    "queryParameters": [
      {
        "name": "size",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "integerType",
          "integerType": {}
        },
        "required": true,
        "format": null,
        "example": "1",
        "children": []
      },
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
    "request": null,
    "response": {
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
      "example": ""
    },
    "errorResponses": [
      {
        "name": "GenericSymbolPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not generic the Symbol.",
        "parameters": [
          "symbolId"
        ]
      }
    ]
  }
}
```
