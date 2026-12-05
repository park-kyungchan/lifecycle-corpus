---
title: "Parquet Experiment Artifact Table"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/artifact-tables/parquet-experiment-artifact-table/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Parquet Experiment Artifact Table

`GET /api/v2/models/{modelRid}/experiments/{experimentRid}/artifactTables/{experimentArtifactTableName}/parquet`

Operation: `v2.parquetExperimentArtifactTable`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Read raw table data from experiment artifacts in Parquet format.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.parquetExperimentArtifactTable",
    "path": "/api/v2/models/{modelRid}/experiments/{experimentRid}/artifactTables/{experimentArtifactTableName}/parquet",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nRead raw table data from experiment artifacts in Parquet format.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.\n",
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
        "name": "experimentArtifactTableName",
        "description": "The name of an experiment artifact.",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "predictions_table",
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
        "name": "ExperimentArtifactNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested artifact was not found in the experiment.",
        "parameters": [
          "modelRid",
          "experimentRid",
          "artifactName"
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
        "name": "ParquetExperimentArtifactTablePermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not parquet the ExperimentArtifactTable.",
        "parameters": [
          "experimentRid",
          "experimentArtifactTableName",
          "modelRid"
        ]
      }
    ]
  }
}
```
