---
title: "Parquet Experiment Series"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/experiment-series-list/parquet-experiment-series/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Parquet Experiment Series

`GET /api/v2/models/{modelRid}/experiments/{experimentRid}/series/{experimentSeriesName}/parquet`

Operation: `v2.parquetExperimentSeries`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Retrieve raw time-series data for a single series as a streamed binary response in Apache Parquet format.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.parquetExperimentSeries",
    "path": "/api/v2/models/{modelRid}/experiments/{experimentRid}/series/{experimentSeriesName}/parquet",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nRetrieve raw time-series data for a single series as a streamed binary response in Apache Parquet format.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.\n",
    "scopes": [
      {
        "name": "api:models-read"
      }
    ],
    "pathParameters": [
      {
        "name": "modelRid",
        "description": "The Resource Identifier (RID) of a Model.",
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
        "example": "ri.models.main.model.f351c142-0e4c-4b12-adc2-6e1539737ae9",
        "children": []
      },
      {
        "name": "experimentRid",
        "description": "The Resource Identifier (RID) of an Experiment.",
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
        "example": "ri.models.main.experiment.abc123",
        "children": []
      },
      {
        "name": "experimentSeriesName",
        "description": "The name of a series (metrics tracked over time).",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "loss",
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
        "name": "ExperimentSeriesNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested series was not found in the experiment.",
        "parameters": [
          "modelRid",
          "experimentRid",
          "seriesName"
        ]
      },
      {
        "name": "ModelExperimentNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested experiment was not found or the user lacks permission to access it.",
        "parameters": [
          "modelRid",
          "experimentRid"
        ]
      },
      {
        "name": "ParquetExperimentSeriesPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not parquet the ExperimentSeries.",
        "parameters": [
          "experimentSeriesName",
          "experimentRid",
          "modelRid"
        ]
      }
    ]
  }
}
```
