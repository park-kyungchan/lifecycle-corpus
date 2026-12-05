---
title: "Json Experiment Series"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/experiment-series-list/json-experiment-series/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Json Experiment Series

`GET /api/v2/models/{modelRid}/experiments/{experimentRid}/series/{experimentSeriesName}/json`

Operation: `v2.jsonExperimentSeries`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Retrieve raw time-series data for a single series in JSON format.
Results are paginated with a default page size of 200 and a maximum of 1000.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.jsonExperimentSeries",
    "path": "/api/v2/models/{modelRid}/experiments/{experimentRid}/series/{experimentSeriesName}/json",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nRetrieve raw time-series data for a single series in JSON format.\nResults are paginated with a default page size of 200 and a maximum of 1000.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.\n",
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
        "name": "pageSize",
        "description": "Maximum number of values to return per page. Default is 200, maximum is 1000.",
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
        "description": "Number of values to skip from the beginning. Defaults to 0.",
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
        "name": "Series",
        "description": "A series of values logged over time.",
        "generalDescription": null,
        "type": {
          "type": "unionType",
          "unionType": {
            "subTypes": {
              "doubleV1": {
                "type": "objectType",
                "objectType": {}
              }
            }
          }
        },
        "required": true,
        "format": null,
        "example": "{\"type\":\"doubleV1\",\"series\":[{\"value\":0.42,\"timestamp\":1715212800000,\"step\":1}]}",
        "children": [
          {
            "name": "doubleV1",
            "description": "A series of double values.",
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": false,
            "format": null,
            "example": null,
            "children": [
              {
                "name": "series",
                "description": null,
                "generalDescription": null,
                "type": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "DoubleSeriesValueV1",
                    "listItemType": {
                      "type": "objectType",
                      "objectType": {}
                    }
                  }
                },
                "required": false,
                "format": null,
                "example": "",
                "children": [
                  {
                    "name": "DoubleSeriesValueV1",
                    "description": "A single double value in a series.",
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
                        "name": "value",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "numberType",
                          "numberType": {}
                        },
                        "required": true,
                        "format": {
                          "type": "doubleFormat",
                          "doubleFormat": {}
                        },
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "timestamp",
                        "description": "Milliseconds since unix time zero",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": {
                          "type": "longFormat",
                          "longFormat": {}
                        },
                        "example": "1715212800000",
                        "children": []
                      },
                      {
                        "name": "step",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": {
                          "type": "longFormat",
                          "longFormat": {}
                        },
                        "example": "",
                        "children": []
                      }
                    ]
                  }
                ]
              }
            ]
          }
        ]
      },
      "example": "{\"type\":\"doubleV1\",\"series\":[{\"value\":0.42,\"timestamp\":1715212800000,\"step\":1}]}"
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
        "name": "JsonExperimentSeriesPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not json the ExperimentSeries.",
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
