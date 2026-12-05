---
title: "List Jobs Of Build"
source_url: "https://www.palantir.com/docs/foundry/api/v2/orchestration-v2-resources/builds/list-jobs-of-build/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Jobs Of Build

`GET /api/v2/orchestration/builds/{buildRid}/jobs`

Operation: `v2.listJobsOfBuild`

Get the Jobs in the Build.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:orchestration-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listJobsOfBuild",
    "path": "/api/v2/orchestration/builds/{buildRid}/jobs",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Get the Jobs in the Build.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:orchestration-read`.\n",
    "scopes": [
      {
        "name": "api:orchestration-read"
      }
    ],
    "pathParameters": [
      {
        "name": "buildRid",
        "description": "The RID of a Build.",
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
        "example": "ri.foundry.main.build.a4386b7e-d546-49be-8a36-eefc355f5c58",
        "children": []
      }
    ],
    "queryParameters": [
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
      }
    ],
    "request": null,
    "response": {
      "body": {
        "name": "ListJobsOfBuildResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"startedTime\":\"2003-05-06T12:34:56.789Z\",\"jobStatus\":\"WAITING\",\"buildRid\":\"ri.foundry.main.build.a4386b7e-d546-49be-8a36-eefc355f5c58\",\"finishedTime\":\"2003-05-06T12:34:56.789Z\",\"rid\":\"ri.foundry.main.job.aaf94076-d773-4732-a1df-3b638eb50448\",\"latestAttemptStartTime\":\"2003-05-06T12:34:56.789Z\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "Job",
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
                "name": "Job",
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
                    "description": "The RID of a Job.",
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
                    "example": "ri.foundry.main.job.aaf94076-d773-4732-a1df-3b638eb50448",
                    "children": []
                  },
                  {
                    "name": "buildRid",
                    "description": "The RID of the Build that the Job belongs to.",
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
                    "example": "ri.foundry.main.build.a4386b7e-d546-49be-8a36-eefc355f5c58",
                    "children": []
                  },
                  {
                    "name": "startedTime",
                    "description": "The time this job started waiting for the dependencies to be resolved.",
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
                    "name": "latestAttemptStartTime",
                    "description": "The time this job's latest attempt started running. This field may be empty or outdated if the job failed to start.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": {
                      "type": "dateTimeFormat",
                      "dateTimeFormat": {}
                    },
                    "example": "2003-05-06T12:34:56.789Z",
                    "children": []
                  },
                  {
                    "name": "finishedTime",
                    "description": "The time this job was finished.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": {
                      "type": "dateTimeFormat",
                      "dateTimeFormat": {}
                    },
                    "example": "2003-05-06T12:34:56.789Z",
                    "children": []
                  },
                  {
                    "name": "jobStatus",
                    "description": "The status of the job.",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "WAITING",
                          "RUNNING",
                          "SUCCEEDED",
                          "FAILED",
                          "CANCELED",
                          "DID_NOT_RUN"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "WAITING",
                    "children": []
                  },
                  {
                    "name": "outputs",
                    "description": "Outputs of the Job. Only outputs with supported types are listed here; unsupported types are omitted.\nCurrently supported types are Dataset and Media Set outputs.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "JobOutput",
                        "listItemType": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "datasetJobOutput": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "transactionalMediaSetJobOutput": {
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
                        "name": "JobOutput",
                        "description": "Other types of Job Outputs exist in Foundry. Currently, only Dataset and Media Set are supported by the API.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "datasetJobOutput": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "transactionalMediaSetJobOutput": {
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
                            "name": "datasetJobOutput",
                            "description": null,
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
                              },
                              {
                                "name": "outputTransactionRid",
                                "description": "The Resource Identifier (RID) of a Transaction.\n",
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
                                "example": "ri.foundry.main.transaction.0a0207cb-26b7-415b-bc80-66a3aa3933f4",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "transactionalMediaSetJobOutput",
                            "description": null,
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
                                "name": "mediaSetRid",
                                "description": "The Resource Identifier (RID) of a Media Set in Foundry.",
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
                                "example": "",
                                "children": []
                              },
                              {
                                "name": "transactionId",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "stringType",
                                  "stringType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": "c24f22d9-aec4-4f55-9f5e-9316eb1c83aa",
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
      "example": "{\"data\":[{\"startedTime\":\"2003-05-06T12:34:56.789Z\",\"jobStatus\":\"WAITING\",\"buildRid\":\"ri.foundry.main.build.a4386b7e-d546-49be-8a36-eefc355f5c58\",\"finishedTime\":\"2003-05-06T12:34:56.789Z\",\"rid\":\"ri.foundry.main.job.aaf94076-d773-4732-a1df-3b638eb50448\",\"latestAttemptStartTime\":\"2003-05-06T12:34:56.789Z\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}"
    },
    "errorResponses": [
      {
        "name": "InvalidBuildRid",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The given RID is not a valid Build RID.",
        "parameters": [
          "buildRid"
        ]
      }
    ]
  }
}
```
