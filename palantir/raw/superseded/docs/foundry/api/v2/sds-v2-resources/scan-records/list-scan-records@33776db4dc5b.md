---
title: "List Scan Records"
source_url: "https://www.palantir.com/docs/foundry/api/v2/sds-v2-resources/scan-records/list-scan-records/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Scan Records

`GET /api/v2/sds/scanConfigurations/{scanConfigurationId}/records`

Operation: `v2.listScanRecords`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Retrieve a page of scan records for a specific ScanConfigurationId.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:sds-records-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listScanRecords",
    "path": "/api/v2/sds/scanConfigurations/{scanConfigurationId}/records",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nRetrieve a page of scan records for a specific ScanConfigurationId.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:sds-records-read`.\n",
    "scopes": [
      {
        "name": "api:sds-records-read"
      }
    ],
    "pathParameters": [
      {
        "name": "scanConfigurationId",
        "description": "Identifier of a ScanConfiguration. Can refer to a recurring scan or a one-time scan.",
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
        "example": "ri.foundry-inference.main.auto-inference-config.7f99a5a0-7692-420f-a79c-53756c3e9259",
        "children": []
      }
    ],
    "queryParameters": [
      {
        "name": "scopeRid",
        "description": "The space containing the scanned resources.\n",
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
        "example": "ri.compass.main.folder.833bc64a-f8fb-4ade-834e-6814242613ae",
        "children": []
      },
      {
        "name": "scanRecordIsActiveFilter",
        "description": "If no value is provided, active as well as completed scans will be returned.\n",
        "generalDescription": null,
        "type": {
          "type": "enumType",
          "enumType": {
            "items": [
              "ALL_SCANS",
              "ACTIVE_SCANS",
              "COMPLETED_SCANS"
            ]
          }
        },
        "required": false,
        "format": null,
        "example": "ALL_SCANS",
        "children": []
      },
      {
        "name": "scanResultStatusFilter",
        "description": "If no value is provided, all scan records regardless of ScanResultStatus will be returned.\n",
        "generalDescription": null,
        "type": {
          "type": "enumType",
          "enumType": {
            "items": [
              "RUNNING",
              "FAILED",
              "SUCCEEDED_WITH_MATCHES",
              "SUCCEEDED_WITHOUT_MATCHES",
              "CANCELLED",
              "UNPROCESSABLE_SKIPPED",
              "NO_PERMISSION_SKIPPED",
              "NO_NEW_DATA_SKIPPED"
            ]
          }
        },
        "required": false,
        "format": null,
        "example": "SUCCEEDED_WITH_MATCHES",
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
        "name": "ListScanRecordsResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"branchId\":\"master\",\"matchActionRids\":[\"ri.foundry-inference.main.inference-action.a3cff674-6303-4900-a0f6-3d3ea44bcdcc\"],\"completedTime\":\"2026-03-16T18:51:04.218Z\",\"matchConditionRids\":[\"ri.foundry-inference.main.match-condition.c12f6d47-197a-3f9a-ba1e-e1331133fa9e\"],\"startTime\":\"2026-03-16T18:51:00.527Z\",\"id\":\"a5621a18-0412-4304-8eb8-22de9bbeeffe\",\"scanResult\":[{\"matchConditionRid\":\"ri.foundry-inference.main.match-condition.c12f6d47-197a-3f9a-ba1e-e1331133fa9e\",\"numberOfScannedRows\":15000,\"result\":{\"type\":\"datasetMatch\",\"matchedColumns\":[{\"columnName\":\"email_address\",\"numberOfMatchedRows\":120},{\"columnName\":\"phone_number\",\"numberOfMatchedRows\":45}]}},{\"matchConditionRid\":\"ri.foundry-inference.main.match-condition.a1b2c3d4-5678-9abc-def0-1234567890ab\",\"numberOfScannedRows\":15000,\"result\":{\"type\":\"noMatch\"}}],\"scannedResource\":\"ri.foundry.main.dataset.437313ac-11dc-4e23-8c4c-3d510f1b10be\",\"scanConfigurationId\":\"ri.foundry-inference.main.auto-inference-config.7f99a5a0-7692-420f-a79c-53756c3e9259\",\"status\":\"SUCCEEDED_WITH_MATCHES\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "ScanRecord",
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
                "name": "ScanRecord",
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
                    "name": "id",
                    "description": "Identifier of a ScanRecord.",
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
                    "example": "a5621a18-0412-4304-8eb8-22de9bbeeffe",
                    "children": []
                  },
                  {
                    "name": "scanConfigurationId",
                    "description": "Identifier of a ScanConfiguration. Can refer to a recurring scan or a one-time scan.",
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
                    "example": "ri.foundry-inference.main.auto-inference-config.7f99a5a0-7692-420f-a79c-53756c3e9259",
                    "children": []
                  },
                  {
                    "name": "scannedResource",
                    "description": "The scanned resource.",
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
                    "example": "ri.foundry.main.dataset.437313ac-11dc-4e23-8c4c-3d510f1b10be",
                    "children": []
                  },
                  {
                    "name": "branchId",
                    "description": "The scanned branch.",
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
                    "name": "transactionRid",
                    "description": null,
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
                    "example": "",
                    "children": []
                  },
                  {
                    "name": "startTime",
                    "description": "The start timestamp of the scan.",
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
                    "example": "2026-03-16T18:51:00.527Z",
                    "children": []
                  },
                  {
                    "name": "completedTime",
                    "description": "The completion timestamp of the scan.",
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
                    "example": "2026-03-16T18:51:04.218Z",
                    "children": []
                  },
                  {
                    "name": "matchConditionRids",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "MatchConditionRid",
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
                        "name": "MatchConditionRid",
                        "description": "Resource Identifier of a MatchCondition.",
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
                    "name": "matchActionRids",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "MatchActionRid",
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
                        "name": "MatchActionRid",
                        "description": "Resource Identifier of a MatchAction.",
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
                    "name": "buildRid",
                    "description": null,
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
                    "example": "",
                    "children": []
                  },
                  {
                    "name": "status",
                    "description": "The result status of a sensitive data scan.",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "RUNNING",
                          "FAILED",
                          "SUCCEEDED_WITH_MATCHES",
                          "SUCCEEDED_WITHOUT_MATCHES",
                          "CANCELLED",
                          "UNPROCESSABLE_SKIPPED",
                          "NO_PERMISSION_SKIPPED",
                          "NO_NEW_DATA_SKIPPED"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "SUCCEEDED_WITH_MATCHES",
                    "children": []
                  },
                  {
                    "name": "scanResult",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "MatchConditionOutcome",
                        "listItemType": {
                          "type": "objectType",
                          "objectType": {}
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "[{\"matchConditionRid\":\"ri.foundry-inference.main.match-condition.c12f6d47-197a-3f9a-ba1e-e1331133fa9e\",\"numberOfScannedRows\":15000,\"result\":{\"type\":\"datasetMatch\",\"matchedColumns\":[{\"columnName\":\"email_address\",\"numberOfMatchedRows\":120},{\"columnName\":\"phone_number\",\"numberOfMatchedRows\":45}]}},{\"matchConditionRid\":\"ri.foundry-inference.main.match-condition.a1b2c3d4-5678-9abc-def0-1234567890ab\",\"numberOfScannedRows\":15000,\"result\":{\"type\":\"noMatch\"}}]",
                    "children": [
                      {
                        "name": "MatchConditionOutcome",
                        "description": "Represents the outcome of the evaluation of a specific MatchCondition. Includes the number of scanned rows and the scan result.",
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
                            "name": "matchConditionRid",
                            "description": "Resource Identifier of a MatchCondition.",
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
                            "example": "ri.foundry-inference.main.match-condition.c12f6d47-197a-3f9a-ba1e-e1331133fa9e",
                            "children": []
                          },
                          {
                            "name": "numberOfScannedRows",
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
                          },
                          {
                            "name": "result",
                            "description": "Represents the scan result for a specific MatchCondition.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "noMatch": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "datasetMatch": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "mediasetMatch": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "",
                            "children": [
                              {
                                "name": "noMatch",
                                "description": "Indicates that the scanned MatchCondition was not detected in the scanned data.",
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
                                "name": "datasetMatch",
                                "description": "Indicates that matches were found for the scanned MatchCondition.",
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
                                    "name": "matchedColumns",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "ColumnMatch",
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
                                        "name": "ColumnMatch",
                                        "description": "Represents a column that contains rows that matched a scanned MatchCondition.",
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
                                            "name": "columnName",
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
                                          },
                                          {
                                            "name": "numberOfMatchedRows",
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
                              },
                              {
                                "name": "mediasetMatch",
                                "description": "Represents a media set that contains media items that matched a scanned MatchCondition.",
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
                                    "name": "numberOfMatchedMediaItems",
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
                                  },
                                  {
                                    "name": "examples",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "MediaMatchExample",
                                        "listItemType": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "mediaItemExample": {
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
                                        "name": "MediaMatchExample",
                                        "description": "Represents an example of a media item that matched a scanned MatchCondition.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "mediaItemExample": {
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
                                            "name": "mediaItemExample",
                                            "description": "Represents an example of a media item that matched a scanned MatchCondition.",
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
                                                "name": "mediaItemRid",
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
      "example": "{\"data\":[{\"branchId\":\"master\",\"matchActionRids\":[\"ri.foundry-inference.main.inference-action.a3cff674-6303-4900-a0f6-3d3ea44bcdcc\"],\"completedTime\":\"2026-03-16T18:51:04.218Z\",\"matchConditionRids\":[\"ri.foundry-inference.main.match-condition.c12f6d47-197a-3f9a-ba1e-e1331133fa9e\"],\"startTime\":\"2026-03-16T18:51:00.527Z\",\"id\":\"a5621a18-0412-4304-8eb8-22de9bbeeffe\",\"scanResult\":[{\"matchConditionRid\":\"ri.foundry-inference.main.match-condition.c12f6d47-197a-3f9a-ba1e-e1331133fa9e\",\"numberOfScannedRows\":15000,\"result\":{\"type\":\"datasetMatch\",\"matchedColumns\":[{\"columnName\":\"email_address\",\"numberOfMatchedRows\":120},{\"columnName\":\"phone_number\",\"numberOfMatchedRows\":45}]}},{\"matchConditionRid\":\"ri.foundry-inference.main.match-condition.a1b2c3d4-5678-9abc-def0-1234567890ab\",\"numberOfScannedRows\":15000,\"result\":{\"type\":\"noMatch\"}}],\"scannedResource\":\"ri.foundry.main.dataset.437313ac-11dc-4e23-8c4c-3d510f1b10be\",\"scanConfigurationId\":\"ri.foundry-inference.main.auto-inference-config.7f99a5a0-7692-420f-a79c-53756c3e9259\",\"status\":\"SUCCEEDED_WITH_MATCHES\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}"
    },
    "errorResponses": [
      {
        "name": "ScanConfigurationNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The ScanConfiguration could not be found.",
        "parameters": [
          "scanConfigurationId"
        ]
      }
    ]
  }
}
```
