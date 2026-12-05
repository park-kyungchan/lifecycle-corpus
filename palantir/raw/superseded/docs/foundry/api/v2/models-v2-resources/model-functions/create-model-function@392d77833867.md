---
title: "Create Model Function"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/model-functions/create-model-function/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Model Function

`POST /api/v2/models/{modelRid}/function`

Operation: `v2.createModelFunction`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Creates a function for the model. If a function already exists for the model, the existing function is updated.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.createModelFunction",
    "path": "/api/v2/models/{modelRid}/function",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nCreates a function for the model. If a function already exists for the model, the existing function is updated.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-write`.\n",
    "scopes": [
      {
        "name": "api:models-write"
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
    "request": {
      "body": {
        "name": "CreateModelFunctionRequest",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": null,
        "children": [
          {
            "name": "apiName",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "myModelFunction",
            "children": []
          },
          {
            "name": "ontologyBinding",
            "description": "The unique Resource Identifier (RID) of the Ontology. To look up your Ontology RID, please use the\n`List ontologies` endpoint or check the **Ontology Manager**.\n",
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
            "example": "ri.ontology.main.ontology.a1b2c3d4-e5f6-7890-abcd-ef1234567890",
            "children": []
          },
          {
            "name": "isRowWise",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "booleanType",
              "booleanType": {}
            },
            "required": true,
            "format": null,
            "example": "false",
            "children": []
          },
          {
            "name": "displayName",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "Core.DisplayName",
            "children": []
          }
        ]
      },
      "example": "{\"apiName\":\"myModelFunction\",\"ontologyBinding\":\"ri.ontology.main.ontology.a1b2c3d4-e5f6-7890-abcd-ef1234567890\",\"isRowWise\":false,\"displayName\":\"Core.DisplayName\"}"
    },
    "response": {
      "body": {
        "name": "ModelFunction",
        "description": "The created ModelFunction",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"apiName\":\"myModelFunction\",\"ontologyBinding\":\"ri.ontology.main.ontology.a1b2c3d4-e5f6-7890-abcd-ef1234567890\",\"isRowWise\":false,\"functionVersion\":\"0.0.1\",\"displayName\":\"Core.DisplayName\",\"functionRid\":\"ri.function-registry.main.function.a1b2c3d4-e5f6-7890-abcd-ef1234567890\"}",
        "children": [
          {
            "name": "functionRid",
            "description": null,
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
            "example": "ri.function-registry.main.function.a1b2c3d4-e5f6-7890-abcd-ef1234567890",
            "children": []
          },
          {
            "name": "functionVersion",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "0.0.1",
            "children": []
          },
          {
            "name": "displayName",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "Core.DisplayName",
            "children": []
          },
          {
            "name": "apiName",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "myModelFunction",
            "children": []
          },
          {
            "name": "isRowWise",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "booleanType",
              "booleanType": {}
            },
            "required": true,
            "format": null,
            "example": "false",
            "children": []
          },
          {
            "name": "ontologyBinding",
            "description": "The unique Resource Identifier (RID) of the Ontology. To look up your Ontology RID, please use the\n`List ontologies` endpoint or check the **Ontology Manager**.\n",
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
            "example": "ri.ontology.main.ontology.a1b2c3d4-e5f6-7890-abcd-ef1234567890",
            "children": []
          }
        ]
      },
      "example": "{\"apiName\":\"myModelFunction\",\"ontologyBinding\":\"ri.ontology.main.ontology.a1b2c3d4-e5f6-7890-abcd-ef1234567890\",\"isRowWise\":false,\"functionVersion\":\"0.0.1\",\"displayName\":\"Core.DisplayName\",\"functionRid\":\"ri.function-registry.main.function.a1b2c3d4-e5f6-7890-abcd-ef1234567890\"}"
    },
    "errorResponses": [
      {
        "name": "ModelApiTypeUnsupportedForFunction",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The model API contains a data type that is not supported for Ontology function creation.\n",
        "parameters": [
          "fieldName",
          "unsupportedType"
        ]
      },
      {
        "name": "InvalidFunctionApiName",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The provided API name for the function is invalid.\n",
        "parameters": [
          "apiName"
        ]
      },
      {
        "name": "OntologyBindingRequired",
        "errorCode": "INVALID_ARGUMENT",
        "description": "An ontologyBinding is required when creating or replacing a model function.\n",
        "parameters": []
      },
      {
        "name": "OntologyNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The specified ontology was not found.",
        "parameters": [
          "ontologyRid"
        ]
      },
      {
        "name": "CreateModelFunctionPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not create the ModelFunction.",
        "parameters": [
          "modelRid"
        ]
      },
      {
        "name": "ModelNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Model could not be found.",
        "parameters": [
          "modelRid"
        ]
      }
    ]
  }
}
```
