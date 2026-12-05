---
title: "Replace Schedule"
source_url: "https://www.palantir.com/docs/foundry/api/v2/orchestration-v2-resources/schedules/replace-schedule/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Replace Schedule

`PUT /api/v2/orchestration/schedules/{scheduleRid}`

Operation: `v2.replaceSchedule`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Replaces the Schedule with the specified rid.

:::callout{theme=warning title=Warning}
If the schedule is configured in user-scoped mode, outputs to build will be discovered based on resources
that the user has access to. If the user's permissions change later, this could change the outputs that
will be built or cause builds to fail. Consider using a project-scoped schedule instead.
:::


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:orchestration-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.replaceSchedule",
    "path": "/api/v2/orchestration/schedules/{scheduleRid}",
    "operationType": {
      "type": "put",
      "put": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nReplaces the Schedule with the specified rid.\n\n:::callout{theme=warning title=Warning}\nIf the schedule is configured in user-scoped mode, outputs to build will be discovered based on resources\nthat the user has access to. If the user's permissions change later, this could change the outputs that\nwill be built or cause builds to fail. Consider using a project-scoped schedule instead.\n:::\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:orchestration-write`.\n",
    "scopes": [
      {
        "name": "api:orchestration-write"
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
        "name": "ReplaceScheduleRequest",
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
            "name": "displayName",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": null,
            "example": "My Daily Schedule",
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
            "required": false,
            "format": null,
            "example": "Run all the transforms at midnight",
            "children": []
          },
          {
            "name": "action",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": true,
            "format": null,
            "example": "{\"abortOnFailure\":false,\"forceBuild\":false,\"retryBackoffDuration\":{\"unit\":\"SECONDS\",\"value\":30},\"retryCount\":1,\"fallbackBranches\":[],\"branchName\":\"master\",\"notificationsEnabled\":false,\"target\":{\"type\":\"manual\",\"targetRids\":[\"ri.foundry.main.dataset.b737e24d-6b19-43aa-93d5-da9fc4073f6e\",\"ri.foundry.main.dataset.d2452a94-a755-4778-8bfc-a315ab52fc43\"]}}",
            "children": [
              {
                "name": "abortOnFailure",
                "description": "If any job in the build is unsuccessful, immediately finish the\nbuild by cancelling all other jobs.\n",
                "generalDescription": null,
                "type": {
                  "type": "booleanType",
                  "booleanType": {}
                },
                "required": false,
                "format": null,
                "example": "false",
                "children": []
              },
              {
                "name": "forceBuild",
                "description": "Whether to ignore staleness information when running the build.",
                "generalDescription": null,
                "type": {
                  "type": "booleanType",
                  "booleanType": {}
                },
                "required": false,
                "format": null,
                "example": "false",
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
                "required": false,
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
                "name": "retryCount",
                "description": "The number of retry attempts for failed Jobs within the Build. A Job's failure is not considered final until\nall retries have been attempted or an error occurs indicating that retries cannot be performed. Be aware,\nnot all types of failures can be retried.\n",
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
                "name": "branchName",
                "description": "The target branch the schedule should run on.",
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
                "name": "notificationsEnabled",
                "description": "Whether to receive a notification at the end of the build.\nThe notification will be sent to the user that has most recently edited the schedule.\nNo notification will be sent if the schedule has `scopeMode` set to `ProjectScope`.",
                "generalDescription": null,
                "type": {
                  "type": "booleanType",
                  "booleanType": {}
                },
                "required": false,
                "format": null,
                "example": "false",
                "children": []
              },
              {
                "name": "target",
                "description": "The targets of the build.",
                "generalDescription": null,
                "type": {
                  "type": "unionType",
                  "unionType": {
                    "subTypes": {
                      "upstream": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "manual": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "connecting": {
                        "type": "objectType",
                        "objectType": {}
                      }
                    }
                  }
                },
                "required": true,
                "format": null,
                "example": "{\"type\":\"manual\",\"targetRids\":[\"ri.foundry.main.dataset.b737e24d-6b19-43aa-93d5-da9fc4073f6e\",\"ri.foundry.main.dataset.d2452a94-a755-4778-8bfc-a315ab52fc43\"]}",
                "children": [
                  {
                    "name": "upstream",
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
                        "name": "ignoredRids",
                        "description": "The datasets to ignore when calculating the final set of dataset to build.",
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "BuildableRid",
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
                            "name": "BuildableRid",
                            "description": "The Resource Identifier (RID) of a Resource that can be built. For example, this is a Dataset RID, Media Set\nRID or Restricted View RID.\n",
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
                        "name": "targetRids",
                        "description": "The target datasets.",
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "BuildableRid",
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
                            "name": "BuildableRid",
                            "description": "The Resource Identifier (RID) of a Resource that can be built. For example, this is a Dataset RID, Media Set\nRID or Restricted View RID.\n",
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
                      }
                    ]
                  },
                  {
                    "name": "manual",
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
                        "name": "targetRids",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "BuildableRid",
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
                            "name": "BuildableRid",
                            "description": "The Resource Identifier (RID) of a Resource that can be built. For example, this is a Dataset RID, Media Set\nRID or Restricted View RID.\n",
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
                      }
                    ]
                  },
                  {
                    "name": "connecting",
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
                        "name": "ignoredRids",
                        "description": "The datasets between the input datasets and target datasets to exclude.",
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "BuildableRid",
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
                            "name": "BuildableRid",
                            "description": "The Resource Identifier (RID) of a Resource that can be built. For example, this is a Dataset RID, Media Set\nRID or Restricted View RID.\n",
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
                        "name": "targetRids",
                        "description": "The downstream target datasets (inclusive).",
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "BuildableRid",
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
                            "name": "BuildableRid",
                            "description": "The Resource Identifier (RID) of a Resource that can be built. For example, this is a Dataset RID, Media Set\nRID or Restricted View RID.\n",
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
                        "name": "inputRids",
                        "description": "The upstream input datasets (exclusive).",
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "BuildableRid",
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
                            "name": "BuildableRid",
                            "description": "The Resource Identifier (RID) of a Resource that can be built. For example, this is a Dataset RID, Media Set\nRID or Restricted View RID.\n",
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
                      }
                    ]
                  }
                ]
              }
            ]
          },
          {
            "name": "trigger",
            "description": "The schedule trigger. If the requesting user does not have\npermission to see the trigger, this will be empty.\n",
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "jobSucceeded": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "or": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "newLogic": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "tableUpdated": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "and": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "datasetUpdated": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "scheduleSucceeded": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "mediaSetUpdated": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "time": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "manual": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "scheduleFailed": {
                    "type": "objectType",
                    "objectType": {}
                  }
                }
              }
            },
            "required": false,
            "format": null,
            "example": "{\"type\":\"time\",\"cronExpression\":\"0 0 * * *\",\"timeZone\":\"UTC\"}",
            "children": [
              {
                "name": "jobSucceeded",
                "description": "Trigger whenever a job succeeds on the dataset and on the target\nbranch.\n",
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
                    "name": "branchName",
                    "description": "The name of a Branch.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "master",
                    "children": []
                  }
                ]
              },
              {
                "name": "or",
                "description": "Trigger whenever any of the given triggers emit an event.",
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
                    "name": "triggers",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "Trigger",
                        "listItemType": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "jobSucceeded": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "or": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "newLogic": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "tableUpdated": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "and": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "datasetUpdated": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "scheduleSucceeded": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "mediaSetUpdated": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "time": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "manual": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "scheduleFailed": {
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
                        "name": "Trigger",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "jobSucceeded": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "or": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "newLogic": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "tableUpdated": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "and": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "datasetUpdated": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "scheduleSucceeded": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "mediaSetUpdated": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "time": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "manual": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "scheduleFailed": {
                                "type": "objectType",
                                "objectType": {}
                              }
                            }
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": null,
                        "children": []
                      }
                    ]
                  }
                ]
              },
              {
                "name": "newLogic",
                "description": "Trigger whenever a new JobSpec is put on the dataset and on\nthat branch.\n",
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
                    "name": "branchName",
                    "description": "The name of a Branch.\n",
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
                  }
                ]
              },
              {
                "name": "tableUpdated",
                "description": "Trigger whenever a new transaction is committed to the\ntable on the target branch.\n",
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
                    "name": "tableRid",
                    "description": "The Resource Identifier (RID) of a Table.",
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
                    "example": "ri.tables.main.table.beb574f7-019c-4a01-abd1-ff3c97bfaec8",
                    "children": []
                  },
                  {
                    "name": "branchName",
                    "description": "The name of a Branch.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "master",
                    "children": []
                  }
                ]
              },
              {
                "name": "and",
                "description": "Trigger after all of the given triggers emit an event.",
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
                    "name": "triggers",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "Trigger",
                        "listItemType": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "jobSucceeded": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "or": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "newLogic": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "tableUpdated": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "and": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "datasetUpdated": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "scheduleSucceeded": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "mediaSetUpdated": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "time": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "manual": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "scheduleFailed": {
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
                        "name": "Trigger",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "jobSucceeded": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "or": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "newLogic": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "tableUpdated": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "and": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "datasetUpdated": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "scheduleSucceeded": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "mediaSetUpdated": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "time": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "manual": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "scheduleFailed": {
                                "type": "objectType",
                                "objectType": {}
                              }
                            }
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": null,
                        "children": []
                      }
                    ]
                  }
                ]
              },
              {
                "name": "datasetUpdated",
                "description": "Trigger whenever a new transaction is committed to the\ndataset on the target branch.\n",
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
                    "name": "branchName",
                    "description": "The name of a Branch.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "master",
                    "children": []
                  }
                ]
              },
              {
                "name": "scheduleSucceeded",
                "description": "Trigger whenever the specified schedule completes its action\nsuccessfully.\n",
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
                ]
              },
              {
                "name": "mediaSetUpdated",
                "description": "Trigger whenever an update is made to a media set on the target\nbranch. For transactional media sets, this happens when a transaction\nis committed. For non-transactional media sets, this event happens\neventually (but not necessary immediately) after an update.\n",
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
                    "name": "branchName",
                    "description": "The name of a Branch.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "master",
                    "children": []
                  }
                ]
              },
              {
                "name": "time",
                "description": "Trigger on a time based schedule.",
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
                    "name": "cronExpression",
                    "description": "A standard CRON expression with minute, hour, day, month\nand day of week.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "0 0 * * 1-5",
                    "children": []
                  },
                  {
                    "name": "timeZone",
                    "description": "A string representation of a java.time.ZoneId",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "Europe/Paris",
                    "children": []
                  }
                ]
              },
              {
                "name": "manual",
                "description": "Only trigger the Schedule manually. If placed in an AND or OR condition, this Trigger will be ignored.\n",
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
                "name": "scheduleFailed",
                "description": "Trigger whenever the specified schedule fails to complete its\naction.\n",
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
                ]
              }
            ]
          },
          {
            "name": "scopeMode",
            "description": "The boundaries for the schedule build.",
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "project": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "user": {
                    "type": "objectType",
                    "objectType": {}
                  }
                }
              }
            },
            "required": false,
            "format": null,
            "example": "{\"type\":\"user\"}",
            "children": [
              {
                "name": "project",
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
                    "name": "projectRids",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "ProjectRid",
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
                        "name": "ProjectRid",
                        "description": "The unique resource identifier (RID) of a Project.",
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
                  }
                ]
              },
              {
                "name": "user",
                "description": null,
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": []
              }
            ]
          }
        ]
      },
      "example": "{\"displayName\":\"My Daily Schedule\",\"description\":\"Run all the transforms at midnight\",\"action\":{\"abortOnFailure\":false,\"forceBuild\":false,\"retryBackoffDuration\":{\"unit\":\"SECONDS\",\"value\":30},\"retryCount\":1,\"fallbackBranches\":[],\"branchName\":\"master\",\"notificationsEnabled\":false,\"target\":{\"type\":\"manual\",\"targetRids\":[\"ri.foundry.main.dataset.b737e24d-6b19-43aa-93d5-da9fc4073f6e\",\"ri.foundry.main.dataset.d2452a94-a755-4778-8bfc-a315ab52fc43\"]}},\"trigger\":{\"type\":\"time\",\"cronExpression\":\"0 0 * * *\",\"timeZone\":\"UTC\"},\"scopeMode\":{\"type\":\"user\"}}"
    },
    "response": {
      "body": {
        "name": "Schedule",
        "description": "The replaced Schedule",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"updatedTime\":\"2024-09-25T17:29:35.974Z\",\"paused\":false,\"updatedBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"displayName\":\"My Daily Schedule\",\"currentVersionRid\":\"ri.scheduler.main.schedule-version.4d1eb55f-6c13-411c-a911-5d84e08d8017\",\"description\":\"Run all the transforms at midnight\",\"createdTime\":\"2024-09-25T17:29:35.974Z\",\"action\":{\"abortOnFailure\":false,\"forceBuild\":false,\"retryBackoffDuration\":{\"unit\":\"SECONDS\",\"value\":30},\"retryCount\":1,\"fallbackBranches\":[],\"branchName\":\"master\",\"notificationsEnabled\":false,\"target\":{\"type\":\"manual\",\"targetRids\":[\"ri.foundry.main.dataset.b737e24d-6b19-43aa-93d5-da9fc4073f6e\",\"ri.foundry.main.dataset.d2452a94-a755-4778-8bfc-a315ab52fc43\"]}},\"trigger\":{\"type\":\"time\",\"cronExpression\":\"0 0 * * *\",\"timeZone\":\"UTC\"},\"rid\":\"ri.scheduler.main.schedule.5ad5c340-59f3-4a60-9fc6-161bb984f871\",\"scopeMode\":{\"type\":\"user\"}}",
        "children": [
          {
            "name": "rid",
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
            "name": "displayName",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": null,
            "example": "My Daily Schedule",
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
            "required": false,
            "format": null,
            "example": "Run all the transforms at midnight",
            "children": []
          },
          {
            "name": "currentVersionRid",
            "description": "The RID of the current schedule version",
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
            "description": "The time at which the resource was created.\n",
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
            "example": "2024-09-25T17:29:35.974Z",
            "children": []
          },
          {
            "name": "createdBy",
            "description": "The Foundry user who created this resource",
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
            "name": "updatedTime",
            "description": "The time at which the resource was most recently updated.\n",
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
            "example": "2024-09-25T17:29:35.974Z",
            "children": []
          },
          {
            "name": "updatedBy",
            "description": "The Foundry user who last updated this resource",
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
            "name": "paused",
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
            "name": "trigger",
            "description": "The schedule trigger. If the requesting user does not have\npermission to see the trigger, this will be empty.\n",
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "jobSucceeded": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "or": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "newLogic": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "tableUpdated": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "and": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "datasetUpdated": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "scheduleSucceeded": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "mediaSetUpdated": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "time": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "manual": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "scheduleFailed": {
                    "type": "objectType",
                    "objectType": {}
                  }
                }
              }
            },
            "required": false,
            "format": null,
            "example": "{\"type\":\"time\",\"cronExpression\":\"0 0 * * *\",\"timeZone\":\"UTC\"}",
            "children": [
              {
                "name": "jobSucceeded",
                "description": "Trigger whenever a job succeeds on the dataset and on the target\nbranch.\n",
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
                    "name": "branchName",
                    "description": "The name of a Branch.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "master",
                    "children": []
                  }
                ]
              },
              {
                "name": "or",
                "description": "Trigger whenever any of the given triggers emit an event.",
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
                    "name": "triggers",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "Trigger",
                        "listItemType": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "jobSucceeded": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "or": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "newLogic": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "tableUpdated": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "and": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "datasetUpdated": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "scheduleSucceeded": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "mediaSetUpdated": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "time": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "manual": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "scheduleFailed": {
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
                        "name": "Trigger",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "jobSucceeded": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "or": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "newLogic": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "tableUpdated": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "and": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "datasetUpdated": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "scheduleSucceeded": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "mediaSetUpdated": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "time": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "manual": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "scheduleFailed": {
                                "type": "objectType",
                                "objectType": {}
                              }
                            }
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": null,
                        "children": []
                      }
                    ]
                  }
                ]
              },
              {
                "name": "newLogic",
                "description": "Trigger whenever a new JobSpec is put on the dataset and on\nthat branch.\n",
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
                    "name": "branchName",
                    "description": "The name of a Branch.\n",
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
                  }
                ]
              },
              {
                "name": "tableUpdated",
                "description": "Trigger whenever a new transaction is committed to the\ntable on the target branch.\n",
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
                    "name": "tableRid",
                    "description": "The Resource Identifier (RID) of a Table.",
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
                    "example": "ri.tables.main.table.beb574f7-019c-4a01-abd1-ff3c97bfaec8",
                    "children": []
                  },
                  {
                    "name": "branchName",
                    "description": "The name of a Branch.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "master",
                    "children": []
                  }
                ]
              },
              {
                "name": "and",
                "description": "Trigger after all of the given triggers emit an event.",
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
                    "name": "triggers",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "Trigger",
                        "listItemType": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "jobSucceeded": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "or": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "newLogic": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "tableUpdated": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "and": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "datasetUpdated": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "scheduleSucceeded": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "mediaSetUpdated": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "time": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "manual": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "scheduleFailed": {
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
                        "name": "Trigger",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "jobSucceeded": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "or": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "newLogic": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "tableUpdated": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "and": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "datasetUpdated": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "scheduleSucceeded": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "mediaSetUpdated": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "time": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "manual": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "scheduleFailed": {
                                "type": "objectType",
                                "objectType": {}
                              }
                            }
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": null,
                        "children": []
                      }
                    ]
                  }
                ]
              },
              {
                "name": "datasetUpdated",
                "description": "Trigger whenever a new transaction is committed to the\ndataset on the target branch.\n",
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
                    "name": "branchName",
                    "description": "The name of a Branch.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "master",
                    "children": []
                  }
                ]
              },
              {
                "name": "scheduleSucceeded",
                "description": "Trigger whenever the specified schedule completes its action\nsuccessfully.\n",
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
                ]
              },
              {
                "name": "mediaSetUpdated",
                "description": "Trigger whenever an update is made to a media set on the target\nbranch. For transactional media sets, this happens when a transaction\nis committed. For non-transactional media sets, this event happens\neventually (but not necessary immediately) after an update.\n",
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
                    "name": "branchName",
                    "description": "The name of a Branch.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "master",
                    "children": []
                  }
                ]
              },
              {
                "name": "time",
                "description": "Trigger on a time based schedule.",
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
                    "name": "cronExpression",
                    "description": "A standard CRON expression with minute, hour, day, month\nand day of week.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "0 0 * * 1-5",
                    "children": []
                  },
                  {
                    "name": "timeZone",
                    "description": "A string representation of a java.time.ZoneId",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "Europe/Paris",
                    "children": []
                  }
                ]
              },
              {
                "name": "manual",
                "description": "Only trigger the Schedule manually. If placed in an AND or OR condition, this Trigger will be ignored.\n",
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
                "name": "scheduleFailed",
                "description": "Trigger whenever the specified schedule fails to complete its\naction.\n",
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
                ]
              }
            ]
          },
          {
            "name": "action",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": true,
            "format": null,
            "example": "{\"abortOnFailure\":false,\"forceBuild\":false,\"retryBackoffDuration\":{\"unit\":\"SECONDS\",\"value\":30},\"retryCount\":1,\"fallbackBranches\":[],\"branchName\":\"master\",\"notificationsEnabled\":false,\"target\":{\"type\":\"manual\",\"targetRids\":[\"ri.foundry.main.dataset.b737e24d-6b19-43aa-93d5-da9fc4073f6e\",\"ri.foundry.main.dataset.d2452a94-a755-4778-8bfc-a315ab52fc43\"]}}",
            "children": [
              {
                "name": "target",
                "description": "The targets of the build.",
                "generalDescription": null,
                "type": {
                  "type": "unionType",
                  "unionType": {
                    "subTypes": {
                      "upstream": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "manual": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "connecting": {
                        "type": "objectType",
                        "objectType": {}
                      }
                    }
                  }
                },
                "required": true,
                "format": null,
                "example": "{\"type\":\"manual\",\"targetRids\":[\"ri.foundry.main.dataset.b737e24d-6b19-43aa-93d5-da9fc4073f6e\",\"ri.foundry.main.dataset.d2452a94-a755-4778-8bfc-a315ab52fc43\"]}",
                "children": [
                  {
                    "name": "upstream",
                    "description": "Target the specified datasets along with all upstream datasets except the ignored datasets.",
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
                        "name": "targetRids",
                        "description": "The target datasets.",
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "BuildableRid",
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
                            "name": "BuildableRid",
                            "description": "The Resource Identifier (RID) of a Resource that can be built. For example, this is a Dataset RID, Media Set\nRID or Restricted View RID.\n",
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
                        "name": "ignoredRids",
                        "description": "The datasets to ignore when calculating the final set of dataset to build.",
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "BuildableRid",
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
                            "name": "BuildableRid",
                            "description": "The Resource Identifier (RID) of a Resource that can be built. For example, this is a Dataset RID, Media Set\nRID or Restricted View RID.\n",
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
                      }
                    ]
                  },
                  {
                    "name": "manual",
                    "description": "Manually specify all datasets to build.",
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
                        "name": "targetRids",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "BuildableRid",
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
                            "name": "BuildableRid",
                            "description": "The Resource Identifier (RID) of a Resource that can be built. For example, this is a Dataset RID, Media Set\nRID or Restricted View RID.\n",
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
                      }
                    ]
                  },
                  {
                    "name": "connecting",
                    "description": "All datasets between the input datasets (exclusive) and the\ntarget datasets (inclusive) except for the datasets to ignore.\n",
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
                        "name": "inputRids",
                        "description": "The upstream input datasets (exclusive).",
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "BuildableRid",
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
                            "name": "BuildableRid",
                            "description": "The Resource Identifier (RID) of a Resource that can be built. For example, this is a Dataset RID, Media Set\nRID or Restricted View RID.\n",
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
                        "name": "targetRids",
                        "description": "The downstream target datasets (inclusive).",
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "BuildableRid",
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
                            "name": "BuildableRid",
                            "description": "The Resource Identifier (RID) of a Resource that can be built. For example, this is a Dataset RID, Media Set\nRID or Restricted View RID.\n",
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
                        "name": "ignoredRids",
                        "description": "The datasets between the input datasets and target datasets to exclude.",
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "BuildableRid",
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
                            "name": "BuildableRid",
                            "description": "The Resource Identifier (RID) of a Resource that can be built. For example, this is a Dataset RID, Media Set\nRID or Restricted View RID.\n",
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
                      }
                    ]
                  }
                ]
              },
              {
                "name": "branchName",
                "description": "The target branch the schedule should run on.",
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
                "name": "forceBuild",
                "description": "Whether to ignore staleness information when running the build.",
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
                "name": "retryCount",
                "description": "The number of retry attempts for failed Jobs within the Build. A Job's failure is not considered final until\nall retries have been attempted or an error occurs indicating that retries cannot be performed. Be aware,\nnot all types of failures can be retried.\n",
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
                "name": "retryBackoffDuration",
                "description": "The duration to wait before retrying after a Job fails.\n",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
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
                "name": "notificationsEnabled",
                "description": "Whether to receive a notification at the end of the build.\nThe notification will be sent to the user that has most recently edited the schedule.\nNo notification will be sent if the schedule has `scopeMode` set to `ProjectScope`.",
                "generalDescription": null,
                "type": {
                  "type": "booleanType",
                  "booleanType": {}
                },
                "required": true,
                "format": null,
                "example": "false",
                "children": []
              }
            ]
          },
          {
            "name": "scopeMode",
            "description": "The boundaries for the schedule build.",
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "project": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "user": {
                    "type": "objectType",
                    "objectType": {}
                  }
                }
              }
            },
            "required": true,
            "format": null,
            "example": "{\"type\":\"user\"}",
            "children": [
              {
                "name": "project",
                "description": "The schedule will only build resources in the following projects.\n",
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
                    "name": "projectRids",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "ProjectRid",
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
                        "name": "ProjectRid",
                        "description": "The unique resource identifier (RID) of a Project.",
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
                  }
                ]
              },
              {
                "name": "user",
                "description": "When triggered, the schedule will build all resources that the\nassociated user is permitted to build.\n",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": []
              }
            ]
          }
        ]
      },
      "example": "{\"updatedTime\":\"2024-09-25T17:29:35.974Z\",\"paused\":false,\"updatedBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"displayName\":\"My Daily Schedule\",\"currentVersionRid\":\"ri.scheduler.main.schedule-version.4d1eb55f-6c13-411c-a911-5d84e08d8017\",\"description\":\"Run all the transforms at midnight\",\"createdTime\":\"2024-09-25T17:29:35.974Z\",\"action\":{\"abortOnFailure\":false,\"forceBuild\":false,\"retryBackoffDuration\":{\"unit\":\"SECONDS\",\"value\":30},\"retryCount\":1,\"fallbackBranches\":[],\"branchName\":\"master\",\"notificationsEnabled\":false,\"target\":{\"type\":\"manual\",\"targetRids\":[\"ri.foundry.main.dataset.b737e24d-6b19-43aa-93d5-da9fc4073f6e\",\"ri.foundry.main.dataset.d2452a94-a755-4778-8bfc-a315ab52fc43\"]}},\"trigger\":{\"type\":\"time\",\"cronExpression\":\"0 0 * * *\",\"timeZone\":\"UTC\"},\"rid\":\"ri.scheduler.main.schedule.5ad5c340-59f3-4a60-9fc6-161bb984f871\",\"scopeMode\":{\"type\":\"user\"}}"
    },
    "errorResponses": [
      {
        "name": "ReplaceSchedulePermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not replace the Schedule.",
        "parameters": [
          "scheduleRid"
        ]
      }
    ]
  }
}
```
