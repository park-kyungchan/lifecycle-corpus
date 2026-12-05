---
title: "Get Dataset Health Checks"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/datasets/get-dataset-health-checks/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Dataset Health Checks

`GET /api/v2/datasets/{datasetRid}/getHealthChecks`

Operation: `v2.getDatasetHealthChecks`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Get the RIDs of the Data Health Checks that are configured for the given Dataset.


Third-party applications using this endpoint via OAuth2 must request the following operation scopes: `api:data-health-read api:datasets-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getDatasetHealthChecks",
    "path": "/api/v2/datasets/{datasetRid}/getHealthChecks",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nGet the RIDs of the Data Health Checks that are configured for the given Dataset.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scopes: `api:data-health-read api:datasets-read`.\n",
    "scopes": [
      {
        "name": "api:data-health-read"
      },
      {
        "name": "api:datasets-read"
      }
    ],
    "pathParameters": [
      {
        "name": "datasetRid",
        "description": "The Resource Identifier (RID) of a Dataset.\n",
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
        "example": "ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da",
        "children": []
      }
    ],
    "queryParameters": [
      {
        "name": "branchName",
        "description": "The name of the Branch. If none is provided, the default Branch name - `master` for most enrollments - will be used.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": false,
        "format": null,
        "example": "master",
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
        "name": "ListHealthChecksResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[\"ri.data-health.main.check.8e27b13a-e21b-4232-ae1b-76ccf5ff42b3\"]}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "CheckRid",
                "listItemType": {
                  "type": "stringType",
                  "stringType": {}
                }
              }
            },
            "required": false,
            "format": null,
            "example": "",
            "children": [
              {
                "name": "CheckRid",
                "description": "The unique resource identifier (RID) of a Data Health Check.",
                "generalDescription": null,
                "type": {
                  "type": "stringType",
                  "stringType": {}
                },
                "required": true,
                "format": null,
                "example": null,
                "children": []
              }
            ]
          }
        ]
      },
      "example": "{\"data\":[\"ri.data-health.main.check.8e27b13a-e21b-4232-ae1b-76ccf5ff42b3\"]}"
    },
    "errorResponses": [
      {
        "name": "BranchNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested branch could not be found, or the client token does not have access to it.\n",
        "parameters": [
          "datasetRid",
          "branchName"
        ]
      },
      {
        "name": "DatasetNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested dataset could not be found, or the client token does not have access to it.\n",
        "parameters": [
          "datasetRid"
        ]
      },
      {
        "name": "GetDatasetHealthChecksPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not getHealthChecks the Dataset.",
        "parameters": [
          "datasetRid"
        ]
      }
    ]
  }
}
```
