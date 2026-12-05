---
title: "Json Experiment Artifact Table"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/artifact-tables/json-experiment-artifact-table/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Json Experiment Artifact Table

`GET /api/v2/models/{modelRid}/experiments/{experimentRid}/artifactTables/{experimentArtifactTableName}/json`

Operation: `v2.jsonExperimentArtifactTable`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Read table data from an experiment artifact as a streamed binary response containing JSON.
The response body is a JSON array of row objects, where each object maps column names to values.
Results are paginated by row count with a default page size of 10 and a maximum of 100.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.jsonExperimentArtifactTable",
    "path": "/api/v2/models/{modelRid}/experiments/{experimentRid}/artifactTables/{experimentArtifactTableName}/json",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nRead table data from an experiment artifact as a streamed binary response containing JSON.\nThe response body is a JSON array of row objects, where each object maps column names to values.\nResults are paginated by row count with a default page size of 10 and a maximum of 100.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.\n",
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
        "name": "pageSize",
        "description": "Maximum number of rows to return. Default is 10, maximum is 100.",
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
        "name": "offset",
        "description": "Number of rows to skip from the beginning. Defaults to 0.",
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
        "name": "JsonExperimentArtifactTablePermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not json the ExperimentArtifactTable.",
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
