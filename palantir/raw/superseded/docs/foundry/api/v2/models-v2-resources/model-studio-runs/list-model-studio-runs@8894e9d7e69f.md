---
title: "List Model Studio Runs"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/model-studio-runs/list-model-studio-runs/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Model Studio Runs

`GET /api/v2/models/modelStudios/{modelStudioRid}/runs`

Operation: `v2.listModelStudioRuns`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Lists all runs for a Model Studio.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listModelStudioRuns",
    "path": "/api/v2/models/modelStudios/{modelStudioRid}/runs",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nLists all runs for a Model Studio.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.\n",
    "scopes": [
      {
        "name": "api:models-read"
      }
    ],
    "pathParameters": [
      {
        "name": "modelStudioRid",
        "description": "The Resource Identifier (RID) of a Model Studio.",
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
        "example": "ri.models.main.model-studio.a1b2c3d4-e5f6-7890-abcd-ef1234567890",
        "children": []
      }
    ],
    "queryParameters": [
      {
        "name": "branch",
        "description": "The Foundry branch to list runs from, specified as either its RID or dataset branch identifier.\nThe value must identify a global branch. Non-global branch names, including `main` and `master`,\nare rejected with `FoundryBranchNotFound`.\nIf omitted, lists runs from the default branch.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": false,
        "format": null,
        "example": "ri.branch..branch.d827184f-ee0e-4351-8b70-efbe51e07252",
        "children": []
      },
      {
        "name": "configVersion",
        "description": "Filter runs by configuration version.",
        "generalDescription": null,
        "type": {
          "type": "integerType",
          "integerType": {}
        },
        "required": false,
        "format": null,
        "example": "1",
        "children": []
      },
      {
        "name": "pageSize",
        "description": "The page size to use for the endpoint.",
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
        "name": "pageToken",
        "description": "The page token indicates where to start paging. This should be omitted from the first page's request.\nTo fetch the next page, clients should take the value from the `nextPageToken` field of the previous response\nand use it to populate the `pageToken` field of the next request.",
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
        "name": "ListModelStudioRunsResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"startedTime\":\"2003-05-06T12:34:56.789Z\",\"configVersion\":1,\"startedBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"buildRid\":\"ri.foundry-build.main.build.a1b2c3d4-e5f6-7890-abcd-ef1234567890\",\"resolvedOutputs\":{\"model\":{\"type\":\"model\",\"modelRid\":\"ri.models.main.model.a1b2c3d4-e5f6-7890-abcd-ef1234567890\",\"modelVersionRid\":\"ri.models.main.model-version.a1b2c3d4-e5f6-7890-abcd-ef1234567890\"}},\"runId\":\"a1b2c3d4e5f6\",\"jobRid\":\"ri.foundry-build.main.job.a1b2c3d4-e5f6-7890-abcd-ef1234567890\",\"buildStatus\":\"RUNNING\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "ModelStudioRun",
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
                "name": "ModelStudioRun",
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
                    "name": "runId",
                    "description": "A unique identifier for this run, derived from the studio, config, and build.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "a1b2c3d4e5f6",
                    "children": []
                  },
                  {
                    "name": "buildRid",
                    "description": "The RID of the build associated with this run.",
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
                    "example": "ri.foundry-build.main.build.a1b2c3d4-e5f6-7890-abcd-ef1234567890",
                    "children": []
                  },
                  {
                    "name": "jobRid",
                    "description": "The RID of the job associated with this run.",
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
                    "example": "ri.foundry-build.main.job.a1b2c3d4-e5f6-7890-abcd-ef1234567890",
                    "children": []
                  },
                  {
                    "name": "configVersion",
                    "description": "The configuration version used for this run.",
                    "generalDescription": null,
                    "type": {
                      "type": "integerType",
                      "integerType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "1",
                    "children": []
                  },
                  {
                    "name": "startedBy",
                    "description": "The user who started this run.",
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
                    "example": "f05f8da4-b84c-4fca-9c77-8af0b13d11de",
                    "children": []
                  },
                  {
                    "name": "startedTime",
                    "description": "When this run was started.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": {
                      "type": "dateTimeFormat",
                      "dateTimeFormat": {}
                    },
                    "example": "2003-05-06T12:34:56.789Z",
                    "children": []
                  },
                  {
                    "name": "buildStatus",
                    "description": "Status of the build.",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "RUNNING",
                          "SUCCEEDED",
                          "FAILED",
                          "CANCELED"
                        ]
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "RUNNING",
                    "children": []
                  },
                  {
                    "name": "resolvedOutputs",
                    "description": "Map of alias to resolved output details (e.g., for models, contains the version RID and experiment).",
                    "generalDescription": null,
                    "type": {
                      "type": "mapType",
                      "mapType": {
                        "mapKeyAlias": "OutputAlias",
                        "mapKeyType": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "mapValueAlias": "ModelStudioRunOutput",
                        "mapValueType": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "model": {
                                "type": "objectType",
                                "objectType": {}
                              }
                            }
                          }
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "OutputAlias",
                        "description": "A string alias used to identify outputs in a Model Studio configuration.",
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
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "ModelStudioRunOutput",
                        "description": "Resolved output details for a Model Studio run.",
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "model": {
                                "type": "objectType",
                                "objectType": {}
                              }
                            }
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "model",
                            "description": "Resolved model output details for a Model Studio run.",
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
                                "name": "modelRid",
                                "description": "The RID of the model.",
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
                                "description": "The RID of the model version created by this run.",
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
                              },
                              {
                                "name": "experimentRid",
                                "description": "The RID of the experiment associated with this run, if any.",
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
                                "example": "ri.models.main.experiment.abc123",
                                "children": []
                              }
                            ]
                          }
                        ]
                      }
                    ]
                  }
                ]
              }
            ]
          },
          {
            "name": "nextPageToken",
            "description": "The page token indicates where to start paging. This should be omitted from the first page's request.\nTo fetch the next page, clients should take the value from the `nextPageToken` field of the previous response\nand use it to populate the `pageToken` field of the next request.\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": null,
            "example": "",
            "children": []
          }
        ]
      },
      "example": "{\"data\":[{\"startedTime\":\"2003-05-06T12:34:56.789Z\",\"configVersion\":1,\"startedBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"buildRid\":\"ri.foundry-build.main.build.a1b2c3d4-e5f6-7890-abcd-ef1234567890\",\"resolvedOutputs\":{\"model\":{\"type\":\"model\",\"modelRid\":\"ri.models.main.model.a1b2c3d4-e5f6-7890-abcd-ef1234567890\",\"modelVersionRid\":\"ri.models.main.model-version.a1b2c3d4-e5f6-7890-abcd-ef1234567890\"}},\"runId\":\"a1b2c3d4e5f6\",\"jobRid\":\"ri.foundry-build.main.job.a1b2c3d4-e5f6-7890-abcd-ef1234567890\",\"buildStatus\":\"RUNNING\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}"
    },
    "errorResponses": [
      {
        "name": "ModelStudioNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested Model Studio was not found.",
        "parameters": [
          "studioRid"
        ]
      },
      {
        "name": "ModelStudioConfigVersionNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested Model Studio configuration version was not found.",
        "parameters": [
          "studioRid",
          "configVersion"
        ]
      }
    ]
  }
}
```
