---
title: "Get Build"
source_url: "https://www.palantir.com/docs/foundry/api/v2/orchestration-v2-resources/builds/get-build/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Build

`GET /api/v2/orchestration/builds/{buildRid}`

Operation: `v2.getBuild`

Get the Build with the specified rid.

Users are allowed to make a maximum of **4 requests per second** and **25 concurrent requests**.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:orchestration-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getBuild",
    "path": "/api/v2/orchestration/builds/{buildRid}",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Get the Build with the specified rid.\n\nUsers are allowed to make a maximum of **4 requests per second** and **25 concurrent requests**.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:orchestration-read`.\n",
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
    "queryParameters": [],
    "request": null,
    "response": {
      "body": {
        "name": "Build",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"abortOnFailure\":false,\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"retryBackoffDuration\":{\"unit\":\"SECONDS\",\"value\":30},\"retryCount\":1,\"fallbackBranches\":[],\"scheduleRid\":\"ri.scheduler.main.schedule.5ad5c340-59f3-4a60-9fc6-161bb984f871\",\"branchName\":\"master\",\"createdTime\":\"2003-05-06T12:34:56.789Z\",\"jobRids\":[\"ri.foundry.main.job.aaf94076-d773-4732-a1df-3b638eb50448\"],\"finishedTime\":\"2003-05-06T12:34:56.789Z\",\"rid\":\"ri.foundry.main.build.a4386b7e-d546-49be-8a36-eefc355f5c58\",\"status\":\"RUNNING\"}",
        "children": [
          {
            "name": "rid",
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
          },
          {
            "name": "branchName",
            "description": "The branch that the build is running on.",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "master",
            "children": []
          },
          {
            "name": "createdTime",
            "description": "The timestamp that the build was created.",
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
            "name": "createdBy",
            "description": "The user who created the build.",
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
            "name": "fallbackBranches",
            "description": "The branches to retrieve JobSpecs from if no JobSpec is found on the\ntarget branch.\n",
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "BranchName",
                "listItemType": {
                  "type": "stringType",
                  "stringType": {}
                }
              }
            },
            "required": false,
            "format": null,
            "example": "[]",
            "children": [
              {
                "name": "BranchName",
                "description": "The name of a Branch.\n",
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
            "name": "jobRids",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "JobRid",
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
                "name": "JobRid",
                "description": "The RID of a Job.",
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
            "name": "retryCount",
            "description": "The number of retry attempts for failed Jobs within the Build. A Job's failure is not considered final until\nall retries have been attempted or an error occurs indicating that retries cannot be performed. Be aware,\nnot all types of failures can be retried.\n",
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
            "name": "retryBackoffDuration",
            "description": "The duration to wait before retrying after a Job fails.\n",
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
            "name": "abortOnFailure",
            "description": "If any job in the build is unsuccessful, immediately finish the\nbuild by cancelling all other jobs.\n",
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
            "name": "status",
            "description": "The status of the build.",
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
            "required": true,
            "format": null,
            "example": "RUNNING",
            "children": []
          },
          {
            "name": "finishedTime",
            "description": "The time the build finished processing. Will be empty while the build is still running.",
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
            "name": "scheduleRid",
            "description": "Schedule RID of the Schedule that triggered this build. If a user triggered the build, Schedule RID will be empty.",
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
            "example": "ri.scheduler.main.schedule.5ad5c340-59f3-4a60-9fc6-161bb984f871",
            "children": []
          }
        ]
      },
      "example": "{\"abortOnFailure\":false,\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"retryBackoffDuration\":{\"unit\":\"SECONDS\",\"value\":30},\"retryCount\":1,\"fallbackBranches\":[],\"scheduleRid\":\"ri.scheduler.main.schedule.5ad5c340-59f3-4a60-9fc6-161bb984f871\",\"branchName\":\"master\",\"createdTime\":\"2003-05-06T12:34:56.789Z\",\"jobRids\":[\"ri.foundry.main.job.aaf94076-d773-4732-a1df-3b638eb50448\"],\"finishedTime\":\"2003-05-06T12:34:56.789Z\",\"rid\":\"ri.foundry.main.build.a4386b7e-d546-49be-8a36-eefc355f5c58\",\"status\":\"RUNNING\"}"
    },
    "errorResponses": [
      {
        "name": "InvalidBuildRid",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The given RID is not a valid Build RID.",
        "parameters": [
          "buildRid"
        ]
      },
      {
        "name": "BuildNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Build could not be found.",
        "parameters": [
          "buildRid"
        ]
      }
    ]
  }
}
```
