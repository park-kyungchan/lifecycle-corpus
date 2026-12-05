---
title: "List Runs Of Schedule"
source_url: "https://www.palantir.com/docs/foundry/api/v2/orchestration-v2-resources/schedules/list-runs-of-schedule/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Runs Of Schedule

`GET /api/v2/orchestration/schedules/{scheduleRid}/runs`

Operation: `v2.listRunsOfSchedule`

Get the most recent runs of a Schedule. If no page size is provided, a page size of 100 will be used.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:orchestration-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listRunsOfSchedule",
    "path": "/api/v2/orchestration/schedules/{scheduleRid}/runs",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Get the most recent runs of a Schedule. If no page size is provided, a page size of 100 will be used.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:orchestration-read`.\n",
    "scopes": [
      {
        "name": "api:orchestration-read"
      }
    ],
    "pathParameters": [
      {
        "name": "scheduleRid",
        "description": "The RID of a Schedule.",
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
        "example": "ri.scheduler.main.schedule.5ad5c340-59f3-4a60-9fc6-161bb984f871",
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
        "name": "ListRunsOfScheduleResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"scheduleVersionRid\":\"ri.scheduler.main.schedule-version.4d1eb55f-6c13-411c-a911-5d84e08d8017\",\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"scheduleRid\":\"ri.scheduler.main.schedule.5ad5c340-59f3-4a60-9fc6-161bb984f871\",\"createdTime\":\"2003-05-06T12:34:56.789Z\",\"rid\":\"ri.scheduler.main.run.d2a5e9c6-298d-4788-a71d-42885d7bebb3\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "ScheduleRun",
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
                "name": "ScheduleRun",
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
                    "description": "The RID of a schedule run",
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
                    "example": "ri.scheduler.main.run.d2a5e9c6-298d-4788-a71d-42885d7bebb3",
                    "children": []
                  },
                  {
                    "name": "scheduleRid",
                    "description": "The RID of a Schedule.",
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
                    "example": "ri.scheduler.main.schedule.5ad5c340-59f3-4a60-9fc6-161bb984f871",
                    "children": []
                  },
                  {
                    "name": "scheduleVersionRid",
                    "description": "The RID of a schedule version",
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
                    "name": "createdTime",
                    "description": "The time at which the schedule run was created.",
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
                    "description": "The Foundry user who manually invoked this schedule run. Automatic trigger runs have this field set to\nempty.\n",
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
                    "example": "f05f8da4-b84c-4fca-9c77-8af0b13d11de",
                    "children": []
                  },
                  {
                    "name": "result",
                    "description": "The result of triggering the schedule. If empty, it means the service\nis still working on triggering the schedule.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "ignored": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "submitted": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "error": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "ignored",
                        "description": "The schedule is not running as all targets are up-to-date.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "submitted",
                        "description": "The schedule has been successfully triggered.",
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
                        ]
                      },
                      {
                        "name": "error",
                        "description": "An error occurred attempting to run the schedule.",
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
                            "name": "errorName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "TARGETRESOLUTIONFAILURE",
                                  "CYCLICDEPENDENCY",
                                  "INCOMPATIBLETARGETS",
                                  "PERMISSIONDENIED",
                                  "JOBSPECNOTFOUND",
                                  "SCHEDULEOWNERNOTFOUND",
                                  "INTERNAL"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "TARGETRESOLUTIONFAILURE",
                            "children": []
                          },
                          {
                            "name": "description",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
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
      "example": "{\"data\":[{\"scheduleVersionRid\":\"ri.scheduler.main.schedule-version.4d1eb55f-6c13-411c-a911-5d84e08d8017\",\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"scheduleRid\":\"ri.scheduler.main.schedule.5ad5c340-59f3-4a60-9fc6-161bb984f871\",\"createdTime\":\"2003-05-06T12:34:56.789Z\",\"rid\":\"ri.scheduler.main.run.d2a5e9c6-298d-4788-a71d-42885d7bebb3\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}"
    },
    "errorResponses": []
  }
}
```
