---
title: "Disable Live Deployment"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/live-deployments/disable-live-deployment/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Disable Live Deployment

`POST /api/v2/models/liveDeployments/{liveDeploymentRid}/disable`

Operation: `v2.disableLiveDeployment`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Disables the live deployment and removes its running replicas while retaining its model and runtime configuration.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.disableLiveDeployment",
    "path": "/api/v2/models/liveDeployments/{liveDeploymentRid}/disable",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nDisables the live deployment and removes its running replicas while retaining its model and runtime configuration.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-write`.\n",
    "scopes": [
      {
        "name": "api:models-write"
      }
    ],
    "pathParameters": [
      {
        "name": "liveDeploymentRid",
        "description": "The Resource Identifier (RID) of a Live Deployment.",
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
        "example": "ri.foundry-ml-live.main.live-deployment.f351c142-0e4c-4b12-adc2-6e1539737ae9",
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
        "name": "LiveDeploymentNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The specified live deployment was not found.",
        "parameters": [
          "liveDeploymentRid"
        ]
      },
      {
        "name": "DisableLiveDeploymentPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not disable the LiveDeployment.",
        "parameters": [
          "liveDeploymentRid"
        ]
      }
    ]
  }
}
```
