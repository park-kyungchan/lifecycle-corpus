---
title: "Delete Check"
source_url: "https://www.palantir.com/docs/foundry/api/v2/data-health-v2-resources/checks/delete-check/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Delete Check

`DELETE /api/v2/dataHealth/checks/{checkRid}`

Operation: `v2.deleteCheck`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Delete the Check with the specified rid.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:data-health-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.deleteCheck",
    "path": "/api/v2/dataHealth/checks/{checkRid}",
    "operationType": {
      "type": "delete",
      "delete": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nDelete the Check with the specified rid.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:data-health-write`.\n",
    "scopes": [
      {
        "name": "api:data-health-write"
      }
    ],
    "pathParameters": [
      {
        "name": "checkRid",
        "description": "The unique resource identifier (RID) of a Data Health Check.",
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
        "example": "ri.data-health.main.check.8e27b13a-e21b-4232-ae1b-76ccf5ff42b3",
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
    "request": null,
    "response": null,
    "errorResponses": [
      {
        "name": "DeleteCheckPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not delete the Check.",
        "parameters": [
          "checkRid"
        ]
      },
      {
        "name": "CheckNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Check could not be found.",
        "parameters": [
          "checkRid"
        ]
      }
    ]
  }
}
```
