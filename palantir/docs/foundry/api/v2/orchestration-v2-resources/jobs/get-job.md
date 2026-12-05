---
title: "Get Job"
source_url: "https://www.palantir.com/docs/foundry/api/v2/orchestration-v2-resources/jobs/get-job/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Job

`GET /api/v2/orchestration/jobs/{jobRid}`

Operation: `v2.getJob`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Get the Job with the specified rid.

Users are allowed to make a maximum of **4 requests per second** and **25 concurrent requests**.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:orchestration-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getJob",
    "path": "/api/v2/orchestration/jobs/{jobRid}",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nGet the Job with the specified rid.\n\nUsers are allowed to make a maximum of **4 requests per second** and **25 concurrent requests**.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:orchestration-read`.\n",
    "scopes": [
      {
        "name": "api:orchestration-read"
      }
    ],
    "pathParameters": [
      {
        "name": "jobRid",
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
        "name": "Job",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"startedTime\":\"2003-05-06T12:34:56.789Z\",\"jobStatus\":\"WAITING\",\"buildRid\":\"ri.foundry.main.build.a4386b7e-d546-49be-8a36-eefc355f5c58\",\"finishedTime\":\"2003-05-06T12:34:56.789Z\",\"rid\":\"ri.foundry.main.job.aaf94076-d773-4732-a1df-3b638eb50448\",\"latestAttemptStartTime\":\"2003-05-06T12:34:56.789Z\"}",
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
      },
      "example": "{\"startedTime\":\"2003-05-06T12:34:56.789Z\",\"jobStatus\":\"WAITING\",\"buildRid\":\"ri.foundry.main.build.a4386b7e-d546-49be-8a36-eefc355f5c58\",\"finishedTime\":\"2003-05-06T12:34:56.789Z\",\"rid\":\"ri.foundry.main.job.aaf94076-d773-4732-a1df-3b638eb50448\",\"latestAttemptStartTime\":\"2003-05-06T12:34:56.789Z\"}"
    },
    "errorResponses": [
      {
        "name": "InvalidJobRid",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The given RID is not a valid Job RID.",
        "parameters": [
          "jobRid"
        ]
      },
      {
        "name": "JobNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Job could not be found.",
        "parameters": [
          "jobRid"
        ]
      }
    ]
  }
}
```
