---
title: "Transform Json Live Deployment"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/live-deployments/transform-json-live-deployment/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Transform Json Live Deployment

`POST /api/v2/models/liveDeployments/{liveDeploymentRid}/transformJson`

Operation: `v2.transformJsonLiveDeployment`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Performs inference on the live deployment.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-execute`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.transformJsonLiveDeployment",
    "path": "/api/v2/models/liveDeployments/{liveDeploymentRid}/transformJson",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nPerforms inference on the live deployment.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-execute`.\n",
    "scopes": [
      {
        "name": "api:models-execute"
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
    "request": {
      "body": {
        "name": "TransformJsonLiveDeploymentRequest",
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
            "name": "input",
            "description": "The input data for the model inference. The structure should match the model's transform API specification, where each key is an input name and the value is the corresponding input data.\n",
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "string",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "any",
                "mapValueType": {
                  "type": "anyType",
                  "anyType": {}
                }
              }
            },
            "required": false,
            "format": null,
            "example": "{\"input_df\":[{\"feature_1\":1.0,\"feature_2\":2}]}",
            "children": []
          }
        ]
      },
      "example": "{\"input\":{\"input_df\":[{\"feature_1\":1.0,\"feature_2\":2}]}}"
    },
    "response": {
      "body": {
        "name": "TransformLiveDeploymentResponse",
        "description": "The response from transforming input data using a live deployment.",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "",
        "children": [
          {
            "name": "output",
            "description": "The output data from the model inference. The structure depends on the model's defined API specification, where each key is an output name and the value is the corresponding output data.\n",
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "string",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "any",
                "mapValueType": {
                  "type": "anyType",
                  "anyType": {}
                }
              }
            },
            "required": false,
            "format": null,
            "example": "",
            "children": []
          }
        ]
      },
      "example": ""
    },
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
        "name": "InferenceTimeout",
        "errorCode": "TIMEOUT",
        "description": "The live deployment took longer than 5 minutes to respond to the inference request.\nThis typically indicates the model execution is taking too long or the deployment is under heavy load.\n",
        "parameters": [
          "liveDeploymentRid"
        ]
      },
      {
        "name": "InferenceInvalidInput",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The inference request contains invalid input data that does not match the model's API specification.\nCheck the error type for specific validation failure details.\n",
        "parameters": [
          "liveDeploymentRid",
          "errorType"
        ]
      },
      {
        "name": "InferenceFailure",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The inference request failed due to a model execution error or unexpected internal issue.\nThis typically indicates a problem with the model itself rather than the input data.\n",
        "parameters": [
          "liveDeploymentRid",
          "errorMessage"
        ]
      },
      {
        "name": "TransformJsonLiveDeploymentPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not transformJson the LiveDeployment.",
        "parameters": [
          "liveDeploymentRid"
        ]
      }
    ]
  }
}
```
