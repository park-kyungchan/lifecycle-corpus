---
title: "Get Outgoing Link Types By Object Type Rid Batch"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/object-types/get-outgoing-link-types-by-object-type-rid-batch/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Outgoing Link Types By Object Type Rid Batch

`POST /api/v2/ontologies/{ontology}/outgoingLinkTypes/getByRidBatch`

Operation: `v2.getOutgoingLinkTypesByObjectTypeRidBatch`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Gets outgoing link types for a batch of object types, identified by their RIDs.

For each requested object type, returns the list of outgoing link types visible to the
requesting token. Optionally, results can be filtered to only include specific link type RIDs.

Object types that don't exist or that the requesting token lacks permissions for are
silently omitted from the response.

The maximum batch size for this endpoint is 100.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getOutgoingLinkTypesByObjectTypeRidBatch",
    "path": "/api/v2/ontologies/{ontology}/outgoingLinkTypes/getByRidBatch",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nGets outgoing link types for a batch of object types, identified by their RIDs.\n\nFor each requested object type, returns the list of outgoing link types visible to the\nrequesting token. Optionally, results can be filtered to only include specific link type RIDs.\n\nObject types that don't exist or that the requesting token lacks permissions for are\nsilently omitted from the response.\n\nThe maximum batch size for this endpoint is 100.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.\n",
    "scopes": [
      {
        "name": "api:ontologies-read"
      }
    ],
    "pathParameters": [
      {
        "name": "ontology",
        "description": "The API name or RID of the Ontology. To find the API name or RID, use the **List Ontologies** endpoint or\ncheck the **Ontology Manager**.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "palantir",
        "children": []
      }
    ],
    "queryParameters": [
      {
        "name": "branch",
        "description": "The Foundry branch to load the outgoing link type definitions from. If not specified, the default branch will be used.\nBranches are an experimental feature and not all workflows are supported.\n",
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
        "name": "preview",
        "description": "A boolean flag that, when set to true, enables the use of beta features in preview mode.\n",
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
        "name": "GetOutgoingLinkTypesByObjectTypeRidBatchRequest",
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
            "name": "requests",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "GetOutgoingLinkTypesByObjectTypeRidBatchRequestElement",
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
                "name": "GetOutgoingLinkTypesByObjectTypeRidBatchRequestElement",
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
                    "name": "objectTypeRid",
                    "description": "The unique resource identifier of an object type, useful for interacting with other Foundry APIs.",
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
          },
          {
            "name": "filterLinkTypeRids",
            "description": "If the list is nonempty, only return outgoing link types with RIDs in the list.\nIf the list is omitted or empty, return all outgoing link types for each requested object type.\n",
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "LinkTypeRid",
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
                "name": "LinkTypeRid",
                "description": null,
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
      "example": "{\"requests\":[{\"objectTypeRid\":\"ri.ontology.main.object-type.401ac022-89eb-4591-8b7e-0a912b9efb44\"}],\"filterLinkTypeRids\":[]}"
    },
    "response": {
      "body": {
        "name": "GetOutgoingLinkTypesByObjectTypeRidBatchResponse",
        "description": "Success response.",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "ObjectTypeRid",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "array",
                "mapValueType": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "LinkTypeSideV2",
                    "listItemType": {
                      "type": "objectType",
                      "objectType": {}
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
                "name": "ObjectTypeRid",
                "description": "The unique resource identifier of an object type, useful for interacting with other Foundry APIs.",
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
                "name": "array",
                "description": null,
                "generalDescription": null,
                "type": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "LinkTypeSideV2",
                    "listItemType": {
                      "type": "objectType",
                      "objectType": {}
                    }
                  }
                },
                "required": true,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "LinkTypeSideV2",
                    "description": "`foreignKeyPropertyApiName` is the API name of the foreign key on this object type. If absent, the link is\neither a m2m link or the linked object has the foreign key and this object type has the primary key.\n",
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
                        "name": "apiName",
                        "description": "The name of the link type in the API. To find the API name for your Link Type, check the **Ontology Manager**\napplication.\n",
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
                        "name": "displayName",
                        "description": "The display name of the entity.",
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
                        "name": "status",
                        "description": "The release status of the entity.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "ACTIVE",
                              "ENDORSED",
                              "EXPERIMENTAL",
                              "DEPRECATED"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "ACTIVE",
                        "children": []
                      },
                      {
                        "name": "objectTypeApiName",
                        "description": "The name of the object type in the API in camelCase format. To find the API name for your Object Type, use the\n`List object types` endpoint or check the **Ontology Manager**.\n",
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
                        "name": "cardinality",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "ONE",
                              "MANY"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "foreignKeyPropertyApiName",
                        "description": "The name of the property in the API. To find the API name for your property, use the `Get object type`\nendpoint or check the **Ontology Manager**.\n",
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
                        "name": "forward",
                        "description": "Distinguishes the two sides of a link type: exactly one side is `true` and the other is `false`. This\nholds even for links between an object type and itself, where both sides belong to the same object type.\n\nFor one-to-many and one-to-one links, the forward side is the object type whose primary key is\nreferenced. The other side holds the foreign key and returns `foreignKeyPropertyApiName`. For\nmany-to-many links, one side is designated as forward.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "booleanType",
                          "booleanType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "linkTypeRid",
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
      },
      "example": ""
    },
    "errorResponses": []
  }
}
```
