---
title: "List Live Deployments"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/live-deployments/list-live-deployments/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Live Deployments

`GET /api/v2/models/liveDeployments`

Operation: `v2.listLiveDeployments`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Lists direct live deployments for the specified Model, optionally filtered by branch. Only direct deployments (those tracking the latest model version on a branch) are returned.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listLiveDeployments",
    "path": "/api/v2/models/liveDeployments",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nLists direct live deployments for the specified Model, optionally filtered by branch. Only direct deployments (those tracking the latest model version on a branch) are returned.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.\n",
    "scopes": [
      {
        "name": "api:models-read"
      }
    ],
    "pathParameters": [],
    "queryParameters": [
      {
        "name": "modelRid",
        "description": "The Resource Identifier (RID) of the Model to list live deployments for.",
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
        "name": "branch",
        "description": "If provided, only return the live deployment associated with this branch.\n",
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
        "name": "ListLiveDeploymentsResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"runtimeConfiguration\":{\"minReplicas\":1,\"maxReplicas\":3,\"cpu\":1.0,\"memory\":\"256MiB\",\"threadCount\":32,\"environmentVariables\":{\"LOG_LEVEL\":\"INFO\"}},\"modelVersion\":{\"modelRid\":\"ri.models.main.model.f351c142-0e4c-4b12-adc2-6e1539737ae9\",\"modelVersionRid\":\"ri.models.main.model-version.adf94926-c3ac-41ea-beb2-4946699d08ee\"},\"rid\":\"ri.foundry-ml-live.main.live-deployment.f351c142-0e4c-4b12-adc2-6e1539737ae9\",\"branch\":\"master\",\"status\":{\"state\":\"ACTIVE\",\"isReady\":true}}]}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "LiveDeployment",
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
                "name": "LiveDeployment",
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
                    "name": "rid",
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
                  },
                  {
                    "name": "modelVersion",
                    "description": "The currently deployed model version.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"modelRid\":\"ri.models.main.model.f351c142-0e4c-4b12-adc2-6e1539737ae9\",\"modelVersionRid\":\"ri.models.main.model-version.adf94926-c3ac-41ea-beb2-4946699d08ee\"}",
                    "children": [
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
                        "name": "modelVersionRid",
                        "description": "The Resource Identifier (RID) of a Model Version.",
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
                        "example": "ri.models.main.model-version.adf94926-c3ac-41ea-beb2-4946699d08ee",
                        "children": []
                      }
                    ]
                  },
                  {
                    "name": "branch",
                    "description": "The model branch this deployment tracks. Present for direct deployments that follow the latest model version on a branch; absent for deployment types that are not branch-scoped.\n",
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
                    "name": "runtimeConfiguration",
                    "description": "The compute resource configuration for the deployment.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"minReplicas\":1,\"maxReplicas\":3,\"cpu\":1.0,\"memory\":\"256MiB\",\"threadCount\":32,\"environmentVariables\":{\"LOG_LEVEL\":\"INFO\"}}",
                    "children": [
                      {
                        "name": "minReplicas",
                        "description": "The minimum number of replicas to keep running.",
                        "generalDescription": null,
                        "type": {
                          "type": "integerType",
                          "integerType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "maxReplicas",
                        "description": "The maximum number of replicas to scale to under load.",
                        "generalDescription": null,
                        "type": {
                          "type": "integerType",
                          "integerType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "cpu",
                        "description": "The number of CPU units requested. This is also set as the limit.",
                        "generalDescription": null,
                        "type": {
                          "type": "numberType",
                          "numberType": {}
                        },
                        "required": false,
                        "format": {
                          "type": "doubleFormat",
                          "doubleFormat": {}
                        },
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "memory",
                        "description": "The amount of memory requested in human-readable format (e.g. \"256MiB\", \"1GiB\"). This is also set as the limit.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "gpu",
                        "description": "Optional GPU resources for the deployment.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"type\":\"A100\"}",
                        "children": [
                          {
                            "name": "count",
                            "description": "The number of GPU units requested (e.g. 1).",
                            "generalDescription": null,
                            "type": {
                              "type": "integerType",
                              "integerType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "",
                            "children": []
                          },
                          {
                            "name": "type",
                            "description": "The specific type of GPU to use. Not setting a type means any type is acceptable.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "A100",
                                  "A10G",
                                  "A16",
                                  "B200",
                                  "B300",
                                  "H100",
                                  "H200",
                                  "L4",
                                  "L40S",
                                  "T4",
                                  "V100"
                                ]
                              }
                            },
                            "required": false,
                            "format": null,
                            "example": "A100",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "threadCount",
                        "description": "The number of threads used for query handling. Defaults to 32 if not specified. Also affects how many concurrent requests will be sent to a single replica.\n",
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
                        "name": "scalingConfiguration",
                        "description": "Autoscaling configuration for the deployment. Controls how the deployment scales replicas up and down based on load.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"scaleUpDelay\":{\"unit\":\"SECONDS\",\"value\":30},\"scaleDownDelay\":{\"unit\":\"SECONDS\",\"value\":30}}",
                        "children": [
                          {
                            "name": "scaleUpLoadThreshold",
                            "description": "A threshold between 0.0 and 1.0. If the ratio of running jobs to job capacity exceeds this threshold for the duration of the scale-up delay, the deployment will scale up. Job capacity is the number of running replicas multiplied by the thread count (concurrency limit).\n",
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
                            "name": "scaleUpDelay",
                            "description": "The duration that load must exceed the scale-up threshold before scaling up.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"unit\":\"SECONDS\",\"value\":30}",
                            "children": [
                              {
                                "name": "value",
                                "description": "The duration value.",
                                "generalDescription": null,
                                "type": {
                                  "type": "integerType",
                                  "integerType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "30",
                                "children": []
                              },
                              {
                                "name": "unit",
                                "description": "The unit of duration.",
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "MILLISECONDS",
                                      "SECONDS",
                                      "MINUTES",
                                      "HOURS",
                                      "DAYS",
                                      "WEEKS",
                                      "MONTHS",
                                      "YEARS"
                                    ]
                                  }
                                },
                                "required": true,
                                "format": null,
                                "example": "SECONDS",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "scaleDownDelay",
                            "description": "The duration that load must be below the scale-down threshold before scaling down.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"unit\":\"SECONDS\",\"value\":30}",
                            "children": [
                              {
                                "name": "value",
                                "description": "The duration value.",
                                "generalDescription": null,
                                "type": {
                                  "type": "integerType",
                                  "integerType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "30",
                                "children": []
                              },
                              {
                                "name": "unit",
                                "description": "The unit of duration.",
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "MILLISECONDS",
                                      "SECONDS",
                                      "MINUTES",
                                      "HOURS",
                                      "DAYS",
                                      "WEEKS",
                                      "MONTHS",
                                      "YEARS"
                                    ]
                                  }
                                },
                                "required": true,
                                "format": null,
                                "example": "SECONDS",
                                "children": []
                              }
                            ]
                          }
                        ]
                      },
                      {
                        "name": "sources",
                        "description": "The Connection (also known as source) RIDs attached to the deployment.",
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "ConnectionRid",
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
                            "name": "ConnectionRid",
                            "description": "The Resource Identifier (RID) of a Connection (also known as a source).\n",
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
                      },
                      {
                        "name": "environmentVariables",
                        "description": "User-supplied environment variables to set on the deployment container, keyed by variable name.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "mapType",
                          "mapType": {
                            "mapKeyAlias": "string",
                            "mapKeyType": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "mapValueAlias": "string",
                            "mapValueType": {
                              "type": "stringType",
                              "stringType": {}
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
                  {
                    "name": "status",
                    "description": "The current operational status of the deployment.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"state\":\"ACTIVE\",\"isReady\":true}",
                    "children": [
                      {
                        "name": "state",
                        "description": "The current operational state of the deployment.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "ACTIVE",
                              "STARTING",
                              "DEGRADED",
                              "DISABLED",
                              "FAILED"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "ACTIVE",
                        "children": []
                      },
                      {
                        "name": "isReady",
                        "description": "Whether the deployment is ready to serve inference requests. A deployment may be active but not ready if it has been autoscaled to zero replicas.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "booleanType",
                          "booleanType": {}
                        },
                        "required": true,
                        "format": null,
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
      "example": "{\"data\":[{\"runtimeConfiguration\":{\"minReplicas\":1,\"maxReplicas\":3,\"cpu\":1.0,\"memory\":\"256MiB\",\"threadCount\":32,\"environmentVariables\":{\"LOG_LEVEL\":\"INFO\"}},\"modelVersion\":{\"modelRid\":\"ri.models.main.model.f351c142-0e4c-4b12-adc2-6e1539737ae9\",\"modelVersionRid\":\"ri.models.main.model-version.adf94926-c3ac-41ea-beb2-4946699d08ee\"},\"rid\":\"ri.foundry-ml-live.main.live-deployment.f351c142-0e4c-4b12-adc2-6e1539737ae9\",\"branch\":\"master\",\"status\":{\"state\":\"ACTIVE\",\"isReady\":true}}]}"
    },
    "errorResponses": [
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
