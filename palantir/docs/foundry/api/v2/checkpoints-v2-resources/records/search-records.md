---
title: "Search Records"
source_url: "https://www.palantir.com/docs/foundry/api/v2/checkpoints-v2-resources/records/search-records/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Search Records

`POST /api/v2/checkpoints/records/search`

Operation: `v2.searchRecords`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Search for checkpoint records.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:checkpoints-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.searchRecords",
    "path": "/api/v2/checkpoints/records/search",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nSearch for checkpoint records.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:checkpoints-read`.\n",
    "scopes": [
      {
        "name": "api:checkpoints-read"
      }
    ],
    "pathParameters": [],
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
        "name": "SearchRecordsRequest",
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
            "name": "where",
            "description": "Request payload for searching checkpoint records.",
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": true,
            "format": null,
            "example": "{\"filter\":{\"type\":\"eq\",\"field\":\"checkpointType\",\"value\":\"CONTOUR_EXPORT\"}}",
            "children": [
              {
                "name": "filter",
                "description": "Search criteria for checkpoint records.",
                "generalDescription": null,
                "type": {
                  "type": "unionType",
                  "unionType": {
                    "subTypes": {
                      "not": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "or": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "textSearch": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "and": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "lt": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "gte": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "eq": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "checkpointedItemId": {
                        "type": "objectType",
                        "objectType": {}
                      }
                    }
                  }
                },
                "required": true,
                "format": null,
                "example": "{\"type\":\"eq\",\"field\":\"checkpointType\",\"value\":\"CONTOUR_EXPORT\"}",
                "children": [
                  {
                    "name": "not",
                    "description": "Logical negation of a checkpoint record filter.",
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
                        "name": "filter",
                        "description": "Search criteria for checkpoint records.",
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "not": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "or": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "textSearch": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "and": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "lt": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "gte": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "eq": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedItemId": {
                                "type": "objectType",
                                "objectType": {}
                              }
                            }
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "{\"type\":\"eq\",\"field\":\"checkpointType\",\"value\":\"CONTOUR_EXPORT\"}",
                        "children": []
                      }
                    ]
                  },
                  {
                    "name": "or",
                    "description": "Logical disjunction of checkpoint record filters.",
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
                        "name": "filters",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "SearchCheckpointRecordsFilter",
                            "listItemType": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "not": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "or": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "textSearch": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "and": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "lt": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "gte": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "eq": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "checkpointedItemId": {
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
                            "name": "SearchCheckpointRecordsFilter",
                            "description": "Search criteria for checkpoint records.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "not": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "or": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "textSearch": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "and": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "lt": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "gte": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "eq": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "checkpointedItemId": {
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
                    "name": "textSearch",
                    "description": "Filter for text search on justification fields.",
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
                        "name": "field",
                        "description": "Fields that support text search filtering.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "justificationResponse",
                              "justificationSelectedOption",
                              "justificationAdditionalResponse"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "justificationResponse",
                        "children": []
                      },
                      {
                        "name": "query",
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
                        "name": "matchType",
                        "description": "Determines how free-text justification input should be matched.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "EXACT",
                              "CONTAINS"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "EXACT",
                        "children": []
                      }
                    ]
                  },
                  {
                    "name": "and",
                    "description": "Logical conjunction of checkpoint record filters.",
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
                        "name": "filters",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "SearchCheckpointRecordsFilter",
                            "listItemType": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "not": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "or": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "textSearch": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "and": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "lt": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "gte": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "eq": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "checkpointedItemId": {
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
                            "name": "SearchCheckpointRecordsFilter",
                            "description": "Search criteria for checkpoint records.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "not": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "or": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "textSearch": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "and": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "lt": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "gte": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "eq": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "checkpointedItemId": {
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
                    "name": "lt",
                    "description": "Filter for less-than comparisons.",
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
                        "name": "field",
                        "description": "Fields that support less-than filtering.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "createdAt"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "createdAt",
                        "children": []
                      },
                      {
                        "name": "value",
                        "description": null,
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
                        "example": "",
                        "children": []
                      }
                    ]
                  },
                  {
                    "name": "gte",
                    "description": "Filter for greater-than-or-equal comparisons.",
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
                        "name": "field",
                        "description": "Fields that support greater-than-or-equal filtering.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "createdAt"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "createdAt",
                        "children": []
                      },
                      {
                        "name": "value",
                        "description": null,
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
                        "example": "",
                        "children": []
                      }
                    ]
                  },
                  {
                    "name": "eq",
                    "description": "Filter for exact field value matches.",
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
                        "name": "field",
                        "description": "Fields that support equality filtering.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "recordRid",
                              "configRid",
                              "checkpointType",
                              "actingUserId",
                              "delegateUserId",
                              "organizationRid",
                              "namespaceRid",
                              "interactionRid",
                              "checkpointedItemType"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "checkpointType",
                        "children": []
                      },
                      {
                        "name": "value",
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
                  },
                  {
                    "name": "checkpointedItemId",
                    "description": "Filter for checkpointed item identifier matches.",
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
                        "name": "checkpointedItemId",
                        "description": "Identifier for a checkpointed item. This union type explicitly identifies the type of item\nbeing referenced, eliminating ambiguity between RIDs and string IDs.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "checkpointedJobRid": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedMarkingId": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedTokenId": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedGroupId": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedObjectSetVersionedRid": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedObjectSetTypesProxyRids": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedResourceRid": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedPeeringJobId": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedIssueRid": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedInterventionRid": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedJobSpecRid": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedActionTypeRid": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedScheduleRid": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedRoleId": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedUserIntakeFormInputId": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedMarketplaceProductId": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedLanguageModelRid": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedPrincipalId": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedLanguageModelSessionRid": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedUserIntakeSubmissionRid": {
                                "type": "objectType",
                                "objectType": {}
                              }
                            }
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "{\"type\":\"checkpointedResourceRid\",\"rid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\"}",
                        "children": [
                          {
                            "name": "checkpointedJobRid",
                            "description": "Job identifier for a checkpointed job.",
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
                                "name": "rid",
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
                          },
                          {
                            "name": "checkpointedMarkingId",
                            "description": "Marking identifier for a checkpointed marking.",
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
                                "name": "id",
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
                          },
                          {
                            "name": "checkpointedTokenId",
                            "description": "Token identifier for a checkpointed token.",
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
                                "name": "id",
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
                          },
                          {
                            "name": "checkpointedGroupId",
                            "description": "Group identifier for a checkpointed group.",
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
                                "name": "id",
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
                          },
                          {
                            "name": "checkpointedObjectSetVersionedRid",
                            "description": "Versioned object set RID for a checkpointed object set.",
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
                                "name": "rid",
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
                          },
                          {
                            "name": "checkpointedObjectSetTypesProxyRids",
                            "description": "Object type RIDs for a types proxy object set.",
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
                                "name": "rids",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "rid",
                                    "listItemType": {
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
                            "name": "checkpointedResourceRid",
                            "description": "Resource identifier for a checkpointed resource.",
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
                                "name": "rid",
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
                          },
                          {
                            "name": "checkpointedPeeringJobId",
                            "description": "Peering job identifier for a checkpointed peering job.",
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
                                "name": "id",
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
                                "name": "relationshipRid",
                                "description": "Resource identifier of the peering relationship.",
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
                          },
                          {
                            "name": "checkpointedIssueRid",
                            "description": "Issue identifier for a checkpointed issue.",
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
                                "name": "rid",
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
                          },
                          {
                            "name": "checkpointedInterventionRid",
                            "description": "Intervention identifier for a checkpointed intervention.",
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
                                "name": "rid",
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
                          },
                          {
                            "name": "checkpointedJobSpecRid",
                            "description": "Job specification identifier for a checkpointed job spec.",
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
                                "name": "rid",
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
                          },
                          {
                            "name": "checkpointedActionTypeRid",
                            "description": "Action type identifier for a checkpointed action type.",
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
                                "name": "rid",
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
                          },
                          {
                            "name": "checkpointedScheduleRid",
                            "description": "Schedule identifier for a checkpointed schedule.",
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
                                "name": "rid",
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
                          },
                          {
                            "name": "checkpointedRoleId",
                            "description": "Role identifier for a checkpointed role.",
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
                                "name": "id",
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
                          },
                          {
                            "name": "checkpointedUserIntakeFormInputId",
                            "description": "User intake form input identifier for a checkpointed form input.",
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
                                "name": "id",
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
                          },
                          {
                            "name": "checkpointedMarketplaceProductId",
                            "description": "Marketplace product identifier for a checkpointed product.",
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
                                "name": "id",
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
                          },
                          {
                            "name": "checkpointedLanguageModelRid",
                            "description": "Language model identifier for a checkpointed language model.",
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
                                "name": "rid",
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
                          },
                          {
                            "name": "checkpointedPrincipalId",
                            "description": "Principal identifier for a checkpointed principal.",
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
                                "name": "id",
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
                          },
                          {
                            "name": "checkpointedLanguageModelSessionRid",
                            "description": "Language model session identifier for a checkpointed session.",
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
                                "name": "rid",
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
                          },
                          {
                            "name": "checkpointedUserIntakeSubmissionRid",
                            "description": "User intake submission identifier for a checkpointed submission.",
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
                                "name": "rid",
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
          },
          {
            "name": "pageToken",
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
          },
          {
            "name": "pageSize",
            "description": "The page size for the search request. If no value is provided, a default of `100` will be used.\n",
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
            "name": "sortDirection",
            "description": "Chronological order of creation time for records to be returned in. Defaults to reverse chronological order (DESC).\n",
            "generalDescription": null,
            "type": {
              "type": "enumType",
              "enumType": {
                "items": [
                  "ASC",
                  "DESC"
                ]
              }
            },
            "required": false,
            "format": null,
            "example": "DESC",
            "children": []
          }
        ]
      },
      "example": "{\"sortDirection\":\"DESC\",\"pageSize\":100,\"where\":{\"filter\":{\"type\":\"eq\",\"field\":\"checkpointType\",\"value\":\"CONTOUR_EXPORT\"}},\"pageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}"
    },
    "response": {
      "body": {
        "name": "SearchCheckpointRecordsResponse",
        "description": "Response payload for searching checkpoint records.",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"rid\":\"ri.checkpoints.main.checkpoint.a1b2c3d4-e5f6-7890-abcd-ef1234567890\",\"type\":\"CONTOUR_EXPORT\",\"scope\":\"USER_SCOPED\",\"actingUser\":{\"userId\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"username\":{\"value\":\"admin\"}},\"createdAt\":\"2023-11-14T09:30:00.000Z\",\"checkpointedItems\":[{\"type\":\"checkpointedResource\",\"rid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"resourceType\":\"DATASET\",\"compassPath\":{\"value\":\"/My Project/My Dataset\"},\"orgMarkings\":[]}],\"justification\":{\"type\":\"acknowledgementJustification\",\"prompt\":\"I acknowledge this action\",\"title\":\"Export Confirmation\"}}],\"nextPageToken\":\"{\\\"token\\\":\\\"1771291126611\\\",\\\"recordRid\\\":\\\"ri.checkpoints.main.checkpoint.01932cec-a44d-41fc-8066-bfc15c1c4a4c\\\"}\"}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "Record",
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
                "name": "Record",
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
                    "description": "Identifier of a checkpoint record.",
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
                    "example": "ri.checkpoints.main.checkpoint.a1b2c3d4-e5f6-7890-abcd-ef1234567890",
                    "children": []
                  },
                  {
                    "name": "configRid",
                    "description": "Identifier of the checkpoint configuration that produced a record.",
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
                    "example": "ri.checkpoints.main.config.b2c3d4e5-f6a7-8901-bcde-f12345678901",
                    "children": []
                  },
                  {
                    "name": "type",
                    "description": "Checkpoint type identifier. See the [Checkpoints documentation](/docs/foundry/checkpoints/overview)\nfor more details.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "CONTOUR_CREATE",
                          "CONTOUR_EXPORT",
                          "HUBBLE_EXPORT",
                          "COMPASS_IMPORT",
                          "COMPASS_EXPORT",
                          "COMPASS_ADD_REFERENCE",
                          "COMPASS_AUTHORIZE_MARKING_ON_PROJECT",
                          "COMPASS_ADD_ROLE_GRANT",
                          "COMPASS_REMOVE_REFERENCE",
                          "COMPASS_REMOVE_AUTHORIZED_MARKING_FROM_PROJECT",
                          "COMPASS_REMOVE_ROLE_GRANT",
                          "DATA_CONNECTION_SYNC_CREATE",
                          "DATA_CONNECTION_SYNC_BULK_CREATE",
                          "DATA_CONNECTION_SYNC_EDIT",
                          "DATA_CONNECTION_SOURCE_SHARE",
                          "LOGIN",
                          "REPORT_EXPORT",
                          "CIPHER_ENCRYPT",
                          "CIPHER_DECRYPT",
                          "ATTACHMENT_IMPORT",
                          "ATTACHMENT_EXPORT",
                          "SLATE_EXPORT",
                          "NOTEPAD_EXPORT",
                          "QUIVER_EXPORT",
                          "DATA_LIFETIME_APPLY_RETENTION_POLICY",
                          "FRONTEND_EXPORT",
                          "BUILD_LOG_EXPORT",
                          "CODE_REPOSITORY_LOG_EXPORT",
                          "CODE_REPOSITORY_MODIFY_APPROVAL_POLICY",
                          "CODE_REPOSITORY_MERGE_PULL_REQUEST",
                          "CODE_REPOSITORY_BUILD",
                          "CODE_WORKBOOK_BUILD",
                          "SCHEDULE_CREATE",
                          "SCHEDULE_MODIFY",
                          "SCHEDULE_RUN",
                          "SCHEDULE_DELETE",
                          "RUN_BUILD",
                          "MULTIPASS_TOKEN_CREATE",
                          "MULTIPASS_ADD_GROUP_MEMBER",
                          "MULTIPASS_ADD_MARKING_MEMBER",
                          "MULTIPASS_REMOVE_GROUP_MEMBER",
                          "MULTIPASS_REMOVE_MARKING_MEMBER",
                          "MULTIPASS_UPDATE_GROUP_MEMBERSHIP_EXPIRATION_CONFIG",
                          "MULTIPASS_UPDATE_GROUP_MEMBER_EXPIRY",
                          "SCOPED_SESSION_SELECT",
                          "CODE_WORKSPACE_LOG_EXPORT",
                          "CODE_WORKSPACE_MOVE_DATA_FROM_FOUNDRY",
                          "CODE_WORKSPACE_MOVE_DATA_TO_FOUNDRY",
                          "MANAGE_CODE_WORKSPACE_DASHBOARD_DOWNLOADS",
                          "NOTEPAD_MEDIA_IMPORT",
                          "CONTOUR_DASHBOARD_EXPORT",
                          "PACKAGE_PRODUCT",
                          "NOTEPAD_WIDGET_SNAPSHOT",
                          "MEDIA_SET_IMPORT",
                          "MEDIA_SET_EXPORT",
                          "UPGRADE_ASSISTANT_SUMMARY_EXPORT",
                          "TABLES_REGISTRATION_AUTOMATIC",
                          "TABLES_REGISTRATION_MANUAL",
                          "DEV_CONSOLE_OPENAPI_SPECIFICATION_EXPORT",
                          "DEV_CONSOLE_USAGE_EXPORT",
                          "DEPLOY_PIPELINE",
                          "PIPELINE_BUILDER_MERGE_PROPOSAL",
                          "PIPELINE_BUILDER_MODIFY_APPROVAL_POLICY",
                          "PIPELINE_BUILDER_ARCHIVE_BRANCHES",
                          "PIPELINE_BUILDER_MODIFY_FALLBACK_BRANCHES",
                          "MODEL_EXPORT",
                          "THREADS_SESSION_EXPORT",
                          "AGENT_SESSION_EXPORT",
                          "USER_INTAKE_SUBMISSION_EXPORT",
                          "FUNCTION_BACKED_EXPORT",
                          "SUBMIT_ACTION",
                          "START_WALKTHROUGH",
                          "OBJECT_SET_EXPORT",
                          "RESET_MFA_METHOD",
                          "ISSUE_CREATE",
                          "RECORD_FLOW_CAPTURE",
                          "UPLOAD_DATA_TO_FLOW_CAPTURE",
                          "EXPORT_FLOW_CAPTURE_ZIP",
                          "INSIGHT_LOAD",
                          "AIP_ANALYST_APP_LOAD",
                          "PEER_MANAGER_CDS_PAYLOAD_EXPORT",
                          "PEER_MANAGER_OBJECT_TYPE_SCHEMAS_EXPORT",
                          "AIP_ANALYST_EXPORT",
                          "OBJECT_EXPLORER_SEARCH"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "CONTOUR_EXPORT",
                    "children": []
                  },
                  {
                    "name": "scope",
                    "description": "Indicates whether the checkpoint was scoped to a user or resource.",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "USER_SCOPED",
                          "RESOURCE_SCOPED"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "USER_SCOPED",
                    "children": []
                  },
                  {
                    "name": "actingUser",
                    "description": "User that performed the checkpoint action.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"userId\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"username\":{\"value\":\"admin\"}}",
                    "children": [
                      {
                        "name": "userId",
                        "description": "A Foundry User ID.\n",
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
                        "example": "dd05feb8-662a-445d-8f4c-ce92d46bedeb",
                        "children": []
                      },
                      {
                        "name": "username",
                        "description": "A string value that may be redacted for privacy reasons.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "{\"value\":\"My Dataset\"}",
                        "children": [
                          {
                            "name": "value",
                            "description": null,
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
                            "name": "redactionType",
                            "description": "Indicates why a string value was redacted.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "USER_REDACTED",
                                  "RESOURCE_REDACTED"
                                ]
                              }
                            },
                            "required": false,
                            "format": null,
                            "example": "USER_REDACTED",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "organizationRid",
                        "description": "Identifier of the organization associated with a checkpoint.",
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
                        "example": "ri.multipass..organization.e5f6a7b8-c9d0-1234-efab-345678901234",
                        "children": []
                      }
                    ]
                  },
                  {
                    "name": "delegateUserId",
                    "description": "A Foundry User ID.\n",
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
                    "example": "dd05feb8-662a-445d-8f4c-ce92d46bedeb",
                    "children": []
                  },
                  {
                    "name": "createdAt",
                    "description": "The time at which the checkpoint record was created.",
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
                    "example": "2023-11-14T09:30:00.000Z",
                    "children": []
                  },
                  {
                    "name": "checkpointedItems",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "CheckpointedItem",
                        "listItemType": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "checkpointedIssue": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedJob": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedSchedule": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedResource": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedJobSpecification": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedLanguageModel": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedGroup": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedUserIntakeSubmission": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedObjectSet": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedMarking": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedMarketplaceProduct": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedPeeringJob": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedRole": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedIntervention": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedLanguageModelSession": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedToken": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedUserIntakeFormInput": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedPrincipal": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedActionType": {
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
                        "name": "CheckpointedItem",
                        "description": "Snapshot of the entity that was captured in a checkpoint.",
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "checkpointedIssue": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedJob": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedSchedule": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedResource": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedJobSpecification": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedLanguageModel": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedGroup": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedUserIntakeSubmission": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedObjectSet": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedMarking": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedMarketplaceProduct": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedPeeringJob": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedRole": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedIntervention": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedLanguageModelSession": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedToken": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedUserIntakeFormInput": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedPrincipal": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "checkpointedActionType": {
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
                            "name": "checkpointedIssue",
                            "description": "An issue that was captured as part of a checkpoint.",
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
                                "name": "issueRid",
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
                          },
                          {
                            "name": "checkpointedJob",
                            "description": "A build job that was captured as part of a checkpoint.",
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
                                "name": "jobRid",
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
                          },
                          {
                            "name": "checkpointedSchedule",
                            "description": "A schedule that was captured as part of a checkpoint.",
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
                          },
                          {
                            "name": "checkpointedResource",
                            "description": "A Foundry resource that was captured as part of a checkpoint.",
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
                                "name": "rid",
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
                              },
                              {
                                "name": "resourceType",
                                "description": "Type of resource that was captured.",
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "CONTOUR_ANALYSIS",
                                      "CONTOUR_SOURCE_DATASET",
                                      "DATA_CONNECTION_SYNC",
                                      "DATA_CONNECTION_SOURCE",
                                      "DATA_CONNECTION_SYNC_TARGET_DATASET",
                                      "HUBBLE_OBJECT_TYPE",
                                      "EXPORTED_RESOURCE",
                                      "IMPORTED_RESOURCE",
                                      "REPORT",
                                      "CIPHER_CHANNEL",
                                      "CIPHER_LICENSE",
                                      "PARENT_RESOURCE",
                                      "ATTACHMENT",
                                      "SLATE_APPLICATION",
                                      "NOTEPAD",
                                      "DATASET",
                                      "MEDIA_SET",
                                      "CODE_REPOSITORY",
                                      "CODE_WORKBOOK",
                                      "CODE_WORKSPACE",
                                      "TELEMETRY_CONTAINER",
                                      "REFERENCED_RESOURCE",
                                      "ROLE_GRANT_RESOURCE",
                                      "PROJECT",
                                      "STORE",
                                      "THIRD_PARTY_APPLICATION",
                                      "BUILDER_PIPELINE",
                                      "MODEL",
                                      "MODEL_VERSION",
                                      "AGENT",
                                      "WORKSHOP_MODULE",
                                      "WALKTHROUGH",
                                      "FLOW_CAPTURE",
                                      "PEERING_CONNECTION"
                                    ]
                                  }
                                },
                                "required": true,
                                "format": null,
                                "example": "DATASET",
                                "children": []
                              },
                              {
                                "name": "name",
                                "description": "A string value that may be redacted for privacy reasons.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": "{\"value\":\"My Dataset\"}",
                                "children": [
                                  {
                                    "name": "value",
                                    "description": null,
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
                                    "name": "redactionType",
                                    "description": "Indicates why a string value was redacted.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "USER_REDACTED",
                                          "RESOURCE_REDACTED"
                                        ]
                                      }
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "USER_REDACTED",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "projectRid",
                                "description": "Identifier of the project that scoped a checkpoint.",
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
                                "example": "ri.compass.main.folder.d4e5f6a7-b8c9-0123-defa-234567890123",
                                "children": []
                              },
                              {
                                "name": "namespaceRid",
                                "description": "Identifier of the namespace associated with a checkpoint.",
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
                                "example": "ri.compass.main.folder.f6a7b8c9-d0e1-2345-fabc-456789012345",
                                "children": []
                              },
                              {
                                "name": "compassPath",
                                "description": "A string value that may be redacted for privacy reasons.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "{\"value\":\"My Dataset\"}",
                                "children": [
                                  {
                                    "name": "value",
                                    "description": null,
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
                                    "name": "redactionType",
                                    "description": "Indicates why a string value was redacted.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "USER_REDACTED",
                                          "RESOURCE_REDACTED"
                                        ]
                                      }
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "USER_REDACTED",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "orgMarkings",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "string",
                                    "listItemType": {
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
                            "name": "checkpointedJobSpecification",
                            "description": "A job specification that was captured as part of a checkpoint.",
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
                                "name": "jobSpecRid",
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
                          },
                          {
                            "name": "checkpointedLanguageModel",
                            "description": "A language model that was captured as part of a checkpoint.",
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
                          },
                          {
                            "name": "checkpointedGroup",
                            "description": "A group that was captured as part of a checkpoint.",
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
                                "name": "groupId",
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
                          },
                          {
                            "name": "checkpointedUserIntakeSubmission",
                            "description": "A user intake form submission that was captured as part of a checkpoint.",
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
                                "name": "submissionRid",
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
                          },
                          {
                            "name": "checkpointedObjectSet",
                            "description": "Represents the object set that was checkpointed.",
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
                                "name": "versioned",
                                "description": "A versioned object set that was captured as part of a checkpoint.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": "{\"versionedObjectSetRid\":\"ri.object-set.main.versioned-object-set.d2e3f4a5-b6c7-8901-defa-012345678901\",\"objectSetVersion\":\"e3f4a5b6-c7d8-9012-efab-123456789012\",\"objectTypes\":[]}",
                                "children": [
                                  {
                                    "name": "versionedObjectSetRid",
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
                                  },
                                  {
                                    "name": "objectSetVersion",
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
                                  },
                                  {
                                    "name": "objectTypes",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "CheckpointedOntologyWithObjectTypes",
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
                                        "name": "CheckpointedOntologyWithObjectTypes",
                                        "description": "An ontology with its associated object types that was captured as part of a checkpoint.",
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
                                            "name": "ontology",
                                            "description": "An ontology snapshot that was captured as part of a checkpoint.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "objectType",
                                              "objectType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "{\"ontologyRid\":\"ri.ontology.main.ontology.b0c1d2e3-f4a5-6789-bcde-890123456789\",\"ontologyVersion\":\"c1d2e3f4-a5b6-7890-cdef-901234567890\"}",
                                            "children": [
                                              {
                                                "name": "ontologyRid",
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
                                              },
                                              {
                                                "name": "ontologyVersion",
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
                                              },
                                              {
                                                "name": "namespaceRid",
                                                "description": "Identifier of the namespace associated with a checkpoint.",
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
                                                "example": "ri.compass.main.folder.f6a7b8c9-d0e1-2345-fabc-456789012345",
                                                "children": []
                                              }
                                            ]
                                          },
                                          {
                                            "name": "objectTypeRids",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "listType",
                                              "listType": {
                                                "listItemAlias": "rid",
                                                "listItemType": {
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
                                      }
                                    ]
                                  }
                                ]
                              },
                              {
                                "name": "typesProxy",
                                "description": "A types proxy object set that was captured as part of a checkpoint.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": "{\"objectTypes\":[]}",
                                "children": [
                                  {
                                    "name": "objectTypes",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "CheckpointedOntologyWithObjectTypes",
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
                                        "name": "CheckpointedOntologyWithObjectTypes",
                                        "description": "An ontology with its associated object types that was captured as part of a checkpoint.",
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
                                            "name": "ontology",
                                            "description": "An ontology snapshot that was captured as part of a checkpoint.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "objectType",
                                              "objectType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "{\"ontologyRid\":\"ri.ontology.main.ontology.b0c1d2e3-f4a5-6789-bcde-890123456789\",\"ontologyVersion\":\"c1d2e3f4-a5b6-7890-cdef-901234567890\"}",
                                            "children": [
                                              {
                                                "name": "ontologyRid",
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
                                              },
                                              {
                                                "name": "ontologyVersion",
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
                                              },
                                              {
                                                "name": "namespaceRid",
                                                "description": "Identifier of the namespace associated with a checkpoint.",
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
                                                "example": "ri.compass.main.folder.f6a7b8c9-d0e1-2345-fabc-456789012345",
                                                "children": []
                                              }
                                            ]
                                          },
                                          {
                                            "name": "objectTypeRids",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "listType",
                                              "listType": {
                                                "listItemAlias": "rid",
                                                "listItemType": {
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
                                      }
                                    ]
                                  }
                                ]
                              }
                            ]
                          },
                          {
                            "name": "checkpointedMarking",
                            "description": "A marking that was captured as part of a checkpoint.",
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
                                "name": "markingId",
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
                          },
                          {
                            "name": "checkpointedMarketplaceProduct",
                            "description": "A Marketplace product that was captured as part of a checkpoint.",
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
                                "name": "productId",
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
                          },
                          {
                            "name": "checkpointedPeeringJob",
                            "description": "A peering job that was captured as part of a checkpoint.",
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
                                "name": "jobId",
                                "description": "Identifier of the peering job.",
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
                                "name": "relationshipRid",
                                "description": "Resource identifier of the peering relationship.",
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
                          },
                          {
                            "name": "checkpointedRole",
                            "description": "A role that was captured as part of a checkpoint.",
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
                                "name": "roleId",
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
                          },
                          {
                            "name": "checkpointedIntervention",
                            "description": "An intervention that was captured as part of a checkpoint.",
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
                                "name": "interventionRid",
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
                          },
                          {
                            "name": "checkpointedLanguageModelSession",
                            "description": "A language model session that was captured as part of a checkpoint.",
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
                                "name": "sessionRid",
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
                          },
                          {
                            "name": "checkpointedToken",
                            "description": "An authentication token that was captured as part of a checkpoint.",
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
                                "name": "tokenId",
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
                                "name": "tokenType",
                                "description": "The type of token that was captured as part of a checkpoint.",
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "USER_TOKEN"
                                    ]
                                  }
                                },
                                "required": true,
                                "format": null,
                                "example": "USER_TOKEN",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "checkpointedUserIntakeFormInput",
                            "description": "A user intake form input that was captured as part of a checkpoint.",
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
                                "name": "inputId",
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
                          },
                          {
                            "name": "checkpointedPrincipal",
                            "description": "A user or group principal that was captured as part of a checkpoint.",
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
                                "name": "id",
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
                                "name": "username",
                                "description": "A string value that may be redacted for privacy reasons.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "{\"value\":\"My Dataset\"}",
                                "children": [
                                  {
                                    "name": "value",
                                    "description": null,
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
                                    "name": "redactionType",
                                    "description": "Indicates why a string value was redacted.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "USER_REDACTED",
                                          "RESOURCE_REDACTED"
                                        ]
                                      }
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "USER_REDACTED",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "organizationRid",
                                "description": "Identifier of the organization associated with a checkpoint.",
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
                                "example": "ri.multipass..organization.e5f6a7b8-c9d0-1234-efab-345678901234",
                                "children": []
                              },
                              {
                                "name": "role",
                                "description": "Role the principal had relative to the checkpointed entity.",
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "SOURCE_SHARE_RECIPIENT",
                                      "TARGET_GROUP",
                                      "GROUP_MEMBER",
                                      "MARKING_MEMBER",
                                      "ROLE_GRANT_RECIPIENT",
                                      "MFA_METHOD_RESET_TARGET",
                                      "ISSUE_ASSIGNEE"
                                    ]
                                  }
                                },
                                "required": true,
                                "format": null,
                                "example": "GROUP_MEMBER",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "checkpointedActionType",
                            "description": "An ontology action type that was captured as part of a checkpoint.",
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
                                "name": "actionTypeRid",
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
                              },
                              {
                                "name": "ontology",
                                "description": "An ontology snapshot that was captured as part of a checkpoint.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "{\"ontologyRid\":\"ri.ontology.main.ontology.b0c1d2e3-f4a5-6789-bcde-890123456789\",\"ontologyVersion\":\"c1d2e3f4-a5b6-7890-cdef-901234567890\"}",
                                "children": [
                                  {
                                    "name": "ontologyRid",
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
                                  },
                                  {
                                    "name": "ontologyVersion",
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
                                  },
                                  {
                                    "name": "namespaceRid",
                                    "description": "Identifier of the namespace associated with a checkpoint.",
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
                                    "example": "ri.compass.main.folder.f6a7b8c9-d0e1-2345-fabc-456789012345",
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
                    "name": "justification",
                    "description": "Justification submitted by the user to pass a checkpoint.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "responseJustification": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "dropdownJustification": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "reauthenticationJustification": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "acknowledgementJustification": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"type\":\"acknowledgementJustification\",\"prompt\":\"I acknowledge this action\",\"title\":\"Export Confirmation\"}",
                    "children": [
                      {
                        "name": "responseJustification",
                        "description": "Checkpoint justification that requires the user to input a free-text response.",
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
                            "name": "response",
                            "description": "User-submitted free-text justification.",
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
                            "name": "prompt",
                            "description": "Prompt to which the user responds.",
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
                            "name": "description",
                            "description": "Supplemental information that helps users understand the prompt.",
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
                            "name": "title",
                            "description": "Title of the checkpoint to which the user is responding.",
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
                      },
                      {
                        "name": "dropdownJustification",
                        "description": "Checkpoint justification where the user selects one or more options from a dropdown.",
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
                            "name": "selectedOptions",
                            "description": "Options the user selected in the dropdown.",
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "DropdownSelection",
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
                                "name": "DropdownSelection",
                                "description": "A selection made within a multi-select dropdown justification.",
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
                                    "name": "selectedOption",
                                    "description": "Dropdown option the user selected.",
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
                                    "name": "additionalResponse",
                                    "description": "Extra free-text response submitted alongside the dropdown selection.",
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
                              }
                            ]
                          },
                          {
                            "name": "prompt",
                            "description": "Prompt to which the user-selected options respond.",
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
                            "name": "description",
                            "description": "Supplemental information that helps users understand the prompt.",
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
                            "name": "title",
                            "description": "Title of the checkpoint to which the user is responding.",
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
                      },
                      {
                        "name": "reauthenticationJustification",
                        "description": "Checkpoint justification that requires the user to reauthenticate with the platform.",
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
                            "name": "reauthenticationId",
                            "description": "Identifier for the reauthentication instance.",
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
                            "name": "prompt",
                            "description": "Prompt shown to the user during reauthentication.",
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
                            "name": "description",
                            "description": "Supplemental information that helps users understand the prompt.",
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
                            "name": "title",
                            "description": "Title of the checkpoint that the user is acknowledging.",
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
                      },
                      {
                        "name": "acknowledgementJustification",
                        "description": "Checkpoint justification that requires the user to mark a checkbox.",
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
                            "name": "prompt",
                            "description": "Prompt acknowledged by the user.",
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
                            "name": "description",
                            "description": "Supplemental information that helps users understand the prompt.",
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
                            "name": "title",
                            "description": "Title of the checkpoint the user is acknowledging.",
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
                  },
                  {
                    "name": "projectRid",
                    "description": "Identifier of the project that scoped a checkpoint.",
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
                    "example": "ri.compass.main.folder.d4e5f6a7-b8c9-0123-defa-234567890123",
                    "children": []
                  },
                  {
                    "name": "organizationRid",
                    "description": "Identifier of the organization associated with a checkpoint.",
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
                    "example": "ri.multipass..organization.e5f6a7b8-c9d0-1234-efab-345678901234",
                    "children": []
                  },
                  {
                    "name": "namespaceRid",
                    "description": "Identifier of the namespace associated with a checkpoint.",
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
                    "example": "ri.compass.main.folder.f6a7b8c9-d0e1-2345-fabc-456789012345",
                    "children": []
                  },
                  {
                    "name": "interactionRid",
                    "description": "Identifier of the interaction associated with a record.",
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
                    "example": "ri.checkpoints.main.checkpointable-interaction.c3d4e5f6-a7b8-9012-cdef-123456789012",
                    "children": []
                  },
                  {
                    "name": "approvalsMetadata",
                    "description": "Metadata linking a checkpoint record to an Approvals workflow.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "{\"approvalsTaskId\":\"e3f4a5b6-c7d8-9012-efab-123456789012\",\"approvalsSubtaskIds\":[\"f4a5b6c7-d8e9-0123-fabc-234567890123\"]}",
                    "children": [
                      {
                        "name": "approvalsTaskId",
                        "description": "Identifier of an Approvals task tied to the checkpoint.",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "e3f4a5b6-c7d8-9012-efab-123456789012",
                        "children": []
                      },
                      {
                        "name": "approvalsSubtaskIds",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "ApprovalsSubtaskId",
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
                            "name": "ApprovalsSubtaskId",
                            "description": "Identifier of an Approvals subtask tied to the checkpoint.",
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
      "example": "{\"data\":[{\"rid\":\"ri.checkpoints.main.checkpoint.a1b2c3d4-e5f6-7890-abcd-ef1234567890\",\"type\":\"CONTOUR_EXPORT\",\"scope\":\"USER_SCOPED\",\"actingUser\":{\"userId\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"username\":{\"value\":\"admin\"}},\"createdAt\":\"2023-11-14T09:30:00.000Z\",\"checkpointedItems\":[{\"type\":\"checkpointedResource\",\"rid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"resourceType\":\"DATASET\",\"compassPath\":{\"value\":\"/My Project/My Dataset\"},\"orgMarkings\":[]}],\"justification\":{\"type\":\"acknowledgementJustification\",\"prompt\":\"I acknowledge this action\",\"title\":\"Export Confirmation\"}}],\"nextPageToken\":\"{\\\"token\\\":\\\"1771291126611\\\",\\\"recordRid\\\":\\\"ri.checkpoints.main.checkpoint.01932cec-a44d-41fc-8066-bfc15c1c4a4c\\\"}\"}"
    },
    "errorResponses": [
      {
        "name": "SearchRecordsPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not search the Record.",
        "parameters": []
      }
    ]
  }
}
```
