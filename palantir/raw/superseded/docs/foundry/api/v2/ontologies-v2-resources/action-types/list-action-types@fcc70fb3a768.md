---
title: "List Action Types"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/action-types/list-action-types/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Action Types

`GET /api/v2/ontologies/{ontology}/actionTypes`

Operation: `v2.listActionTypesV2`

Lists the action types for the given Ontology.

Each page may be smaller than the requested page size. However, it is guaranteed that if there are more
results available, at least one result will be present in the response.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listActionTypesV2",
    "path": "/api/v2/ontologies/{ontology}/actionTypes",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Lists the action types for the given Ontology.\n\nEach page may be smaller than the requested page size. However, it is guaranteed that if there are more\nresults available, at least one result will be present in the response.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.\n",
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
        "description": "The Foundry branch to list the action types from. If not specified, the default branch will be used.\nBranches are an experimental feature and not all workflows are supported.\n",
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
        "name": "pageSize",
        "description": "The desired size of the page to be returned. Defaults to 500.\nSee [page sizes](/docs/foundry/api/general/overview/paging/#page-sizes) for details.\n",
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
    ],
    "request": null,
    "response": {
      "body": {
        "name": "ListActionTypesResponseV2",
        "description": "Success response.",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\",\"data\":[{\"apiName\":\"promote-employee\",\"description\":\"Update an employee's title and compensation\",\"parameters\":{\"employeeId\":{\"dataType\":{\"type\":\"integer\"}},\"newTitle\":{\"dataType\":{\"type\":\"string\"}},\"newCompensation\":{\"dataType\":{\"type\":\"double\"}}},\"rid\":\"ri.ontology.main.action-type.7ed72754-7491-428a-bb18-4d7296eb2167\"},{\"apiName\":\"move-office\",\"description\":\"Update an office's physical location\",\"parameters\":{\"officeId\":{\"dataType\":{\"type\":\"string\"}},\"newAddress\":{\"description\":\"The office's new physical address (not necessarily shipping address)\",\"dataType\":{\"type\":\"string\"}},\"newCapacity\":{\"description\":\"The maximum seated-at-desk capacity of the new office (maximum fire-safe capacity may be higher)\",\"dataType\":{\"type\":\"integer\"}}},\"rid\":\"ri.ontology.main.action-type.9f84017d-cf17-4fa8-84c3-8e01e5d594f2\"}]}",
        "children": [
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
          },
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "ActionTypeV2",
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
                "name": "ActionTypeV2",
                "description": "Represents an action type in the Ontology.",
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
                    "description": "The name of the action type in the API. To find the API name for your Action Type, use the `List action types`\nendpoint or check the **Ontology Manager**.\n",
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
                    "name": "displayName",
                    "description": "The display name of the entity.",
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
                    "name": "parameters",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "mapType",
                      "mapType": {
                        "mapKeyAlias": "ParameterId",
                        "mapKeyType": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "mapValueAlias": "ActionParameterV2",
                        "mapValueType": {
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
                        "name": "ParameterId",
                        "description": "The unique identifier of the parameter. Parameters are used as inputs when an action or query is applied.\nParameters can be viewed and managed in the **Ontology Manager**.\n",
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
                        "name": "ActionParameterV2",
                        "description": "Details about a parameter of an action.",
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
                            "name": "description",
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
                            "name": "dataType",
                            "description": "A union of all the types supported by Ontology Action parameters.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "date": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "interfaceObject": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "struct": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "string": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "double": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "geotimeSeriesReference": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "integer": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "geoshape": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "long": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "timeSeriesReference": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "objectType": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "boolean": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "marking": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "scenarioReference": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "attachment": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "mediaReference": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "array": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "objectSet": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "geohash": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "vector": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "decimal": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "interfaceObjectSet": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "object": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "timestamp": {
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
                                "name": "date",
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
                              },
                              {
                                "name": "interfaceObject",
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
                                    "name": "interfaceTypeApiName",
                                    "description": "The name of the interface type in the API in UpperCamelCase format. To find the API name for your interface\ntype, use the `List interface types` endpoint or check the **Ontology Manager**.\n",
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
                              {
                                "name": "struct",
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
                                    "name": "fields",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "OntologyStructField",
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
                                        "name": "OntologyStructField",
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
                                            "name": "name",
                                            "description": "The name of a field in a `Struct`.\n",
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
                                            "name": "fieldType",
                                            "description": "A union of all the primitive types used by Palantir's Ontology-based products.\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "date": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "struct": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "set": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "string": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "byte": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "double": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "integer": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "float": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "any": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "long": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "boolean": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "cipherText": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "marking": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "unsupported": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "mediaReference": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "array": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "objectSet": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "binary": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "geohash": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "short": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "decimal": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "map": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "timestamp": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "object": {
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
                                                "name": "date",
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
                                              },
                                              {
                                                "name": "struct",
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
                                              },
                                              {
                                                "name": "set",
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
                                                    "name": "itemType",
                                                    "description": "A union of all the primitive types used by Palantir's Ontology-based products.\n",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "unionType",
                                                      "unionType": {
                                                        "subTypes": {
                                                          "date": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "struct": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "set": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "string": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "byte": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "double": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "integer": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "float": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "any": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "long": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "boolean": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "cipherText": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "marking": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "unsupported": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "mediaReference": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "array": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "objectSet": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "binary": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "geohash": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "short": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "decimal": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "map": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "timestamp": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "object": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          }
                                                        }
                                                      }
                                                    },
                                                    "required": true,
                                                    "format": null,
                                                    "example": "",
                                                    "children": []
                                                  }
                                                ]
                                              },
                                              {
                                                "name": "string",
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
                                              },
                                              {
                                                "name": "byte",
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
                                              },
                                              {
                                                "name": "double",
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
                                              },
                                              {
                                                "name": "integer",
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
                                              },
                                              {
                                                "name": "float",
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
                                              },
                                              {
                                                "name": "any",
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
                                              },
                                              {
                                                "name": "long",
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
                                              },
                                              {
                                                "name": "boolean",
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
                                              },
                                              {
                                                "name": "cipherText",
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
                                                    "name": "defaultCipherChannel",
                                                    "description": "An optional Cipher Channel RID which can be used for encryption updates to empty values.\n",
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
                                                    "example": "ri.bellaso.main.cipher-channel.00000000-0000-0000-0000-000000000000",
                                                    "children": []
                                                  }
                                                ]
                                              },
                                              {
                                                "name": "marking",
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
                                                    "name": "markingType",
                                                    "description": "The kind of marking applied by a marking property type.\n- `CBAC`: Classification-based access control markings.\n- `MANDATORY`: Standard non-classification markings. Example - Organizations.\n",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "enumType",
                                                      "enumType": {
                                                        "items": [
                                                          "CBAC",
                                                          "MANDATORY"
                                                        ]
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
                                                "name": "unsupported",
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
                                                    "name": "unsupportedType",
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
                                                    "name": "params",
                                                    "description": null,
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "mapType",
                                                      "mapType": {
                                                        "mapKeyAlias": "UnsupportedTypeParamKey",
                                                        "mapKeyType": {
                                                          "type": "stringType",
                                                          "stringType": {}
                                                        },
                                                        "mapValueAlias": "UnsupportedTypeParamValue",
                                                        "mapValueType": {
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
                                                        "name": "UnsupportedTypeParamKey",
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
                                                        "example": null,
                                                        "children": []
                                                      },
                                                      {
                                                        "name": "UnsupportedTypeParamValue",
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
                                              {
                                                "name": "mediaReference",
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
                                              },
                                              {
                                                "name": "array",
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
                                                    "name": "itemType",
                                                    "description": "A union of all the primitive types used by Palantir's Ontology-based products.\n",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "unionType",
                                                      "unionType": {
                                                        "subTypes": {
                                                          "date": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "struct": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "set": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "string": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "byte": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "double": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "integer": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "float": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "any": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "long": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "boolean": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "cipherText": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "marking": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "unsupported": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "mediaReference": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "array": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "objectSet": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "binary": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "geohash": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "short": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "decimal": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "map": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "timestamp": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "object": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          }
                                                        }
                                                      }
                                                    },
                                                    "required": true,
                                                    "format": null,
                                                    "example": "",
                                                    "children": []
                                                  }
                                                ]
                                              },
                                              {
                                                "name": "objectSet",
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
                                                    "name": "objectApiName",
                                                    "description": "The name of the object type in the API in camelCase format. To find the API name for your Object Type, use the\n`List object types` endpoint or check the **Ontology Manager**.\n",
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
                                                    "name": "objectTypeApiName",
                                                    "description": "The name of the object type in the API in camelCase format. To find the API name for your Object Type, use the\n`List object types` endpoint or check the **Ontology Manager**.\n",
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
                                              {
                                                "name": "binary",
                                                "description": "Binary data represented as a base64-encoded string.",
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
                                                "name": "geohash",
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
                                              },
                                              {
                                                "name": "short",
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
                                              },
                                              {
                                                "name": "decimal",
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
                                                    "name": "precision",
                                                    "description": "The total number of digits of the Decimal type. The maximum value is 38.\n",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "integerType",
                                                      "integerType": {}
                                                    },
                                                    "required": false,
                                                    "format": null,
                                                    "example": "38",
                                                    "children": []
                                                  },
                                                  {
                                                    "name": "scale",
                                                    "description": "The number of digits to the right of the decimal point. The maximum value is 38.\n",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "integerType",
                                                      "integerType": {}
                                                    },
                                                    "required": false,
                                                    "format": null,
                                                    "example": "18",
                                                    "children": []
                                                  }
                                                ]
                                              },
                                              {
                                                "name": "map",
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
                                                    "name": "keyType",
                                                    "description": "A union of all the primitive types used by Palantir's Ontology-based products.\n",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "unionType",
                                                      "unionType": {
                                                        "subTypes": {
                                                          "date": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "struct": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "set": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "string": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "byte": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "double": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "integer": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "float": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "any": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "long": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "boolean": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "cipherText": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "marking": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "unsupported": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "mediaReference": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "array": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "objectSet": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "binary": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "geohash": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "short": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "decimal": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "map": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "timestamp": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "object": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          }
                                                        }
                                                      }
                                                    },
                                                    "required": true,
                                                    "format": null,
                                                    "example": "",
                                                    "children": []
                                                  },
                                                  {
                                                    "name": "valueType",
                                                    "description": "A union of all the primitive types used by Palantir's Ontology-based products.\n",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "unionType",
                                                      "unionType": {
                                                        "subTypes": {
                                                          "date": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "struct": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "set": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "string": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "byte": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "double": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "integer": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "float": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "any": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "long": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "boolean": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "cipherText": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "marking": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "unsupported": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "mediaReference": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "array": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "objectSet": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "binary": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "geohash": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "short": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "decimal": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "map": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "timestamp": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "object": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          }
                                                        }
                                                      }
                                                    },
                                                    "required": true,
                                                    "format": null,
                                                    "example": "",
                                                    "children": []
                                                  }
                                                ]
                                              },
                                              {
                                                "name": "timestamp",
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
                                              },
                                              {
                                                "name": "object",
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
                                                    "name": "objectApiName",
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
                                                  }
                                                ]
                                              }
                                            ]
                                          },
                                          {
                                            "name": "required",
                                            "description": null,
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
                              },
                              {
                                "name": "string",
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
                              },
                              {
                                "name": "double",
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
                              },
                              {
                                "name": "geotimeSeriesReference",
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
                              },
                              {
                                "name": "integer",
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
                              },
                              {
                                "name": "geoshape",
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
                              },
                              {
                                "name": "long",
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
                              },
                              {
                                "name": "timeSeriesReference",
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
                              },
                              {
                                "name": "objectType",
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
                              },
                              {
                                "name": "boolean",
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
                              },
                              {
                                "name": "marking",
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
                                    "name": "markingType",
                                    "description": "The kind of marking applied by a marking property type.\n- `CBAC`: Classification-based access control markings.\n- `MANDATORY`: Standard non-classification markings. Example - Organizations.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "CBAC",
                                          "MANDATORY"
                                        ]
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
                                "name": "scenarioReference",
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
                              },
                              {
                                "name": "attachment",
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
                              },
                              {
                                "name": "mediaReference",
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
                              },
                              {
                                "name": "array",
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
                                    "name": "subType",
                                    "description": "A union of all the types supported by Ontology Action parameters.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "date": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "interfaceObject": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "struct": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "string": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "double": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "geotimeSeriesReference": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "integer": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "geoshape": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "long": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "timeSeriesReference": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "objectType": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "boolean": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "marking": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "scenarioReference": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "attachment": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "mediaReference": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "array": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "objectSet": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "geohash": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "vector": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "decimal": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "interfaceObjectSet": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "object": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "timestamp": {
                                            "type": "objectType",
                                            "objectType": {}
                                          }
                                        }
                                      }
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "objectSet",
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
                                    "name": "objectApiName",
                                    "description": "The name of the object type in the API in camelCase format. To find the API name for your Object Type, use the\n`List object types` endpoint or check the **Ontology Manager**.\n",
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
                                    "name": "objectTypeApiName",
                                    "description": "The name of the object type in the API in camelCase format. To find the API name for your Object Type, use the\n`List object types` endpoint or check the **Ontology Manager**.\n",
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
                              {
                                "name": "geohash",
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
                              },
                              {
                                "name": "vector",
                                "description": "Represents a fixed size vector of floats. These can be used for vector similarity searches.",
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
                                    "name": "dimension",
                                    "description": "The dimension of the vector.",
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
                                    "name": "supportsSearchWith",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "VectorSimilarityFunction",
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
                                        "name": "VectorSimilarityFunction",
                                        "description": "The vector similarity function to support approximate nearest neighbors search. Will result in an index \nspecific for the function.\n",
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
                                            "name": "value",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "COSINE_SIMILARITY",
                                                  "DOT_PRODUCT",
                                                  "EUCLIDEAN_DISTANCE"
                                                ]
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
                                  },
                                  {
                                    "name": "embeddingModel",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "lms": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "foundryLiveDeployment": {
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
                                        "name": "lms",
                                        "description": "A model provided by Language Model Service.",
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
                                            "name": "value",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "OPENAI_TEXT_EMBEDDING_ADA_002",
                                                  "TEXT_EMBEDDING_3_LARGE",
                                                  "TEXT_EMBEDDING_3_SMALL",
                                                  "SNOWFLAKE_ARCTIC_EMBED_M",
                                                  "INSTRUCTOR_LARGE",
                                                  "BGE_BASE_EN_V1_5"
                                                ]
                                              }
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "",
                                            "children": []
                                          }
                                        ]
                                      },
                                      {
                                        "name": "foundryLiveDeployment",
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
                                            "name": "rid",
                                            "description": "The live deployment identifier. This rid is of the format 'ri.foundry-ml-live.main.live-deployment.<uuid>'.\n",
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
                                            "name": "inputParamName",
                                            "description": "The name of the input parameter to the model which should contain the query string.",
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
                                            "name": "outputParamName",
                                            "description": "The name of the output parameter to the model which should contain the computed embedding.",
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
                                  }
                                ]
                              },
                              {
                                "name": "decimal",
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
                                    "name": "precision",
                                    "description": "The total number of digits of the Decimal type. The maximum value is 38.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "integerType",
                                      "integerType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "38",
                                    "children": []
                                  },
                                  {
                                    "name": "scale",
                                    "description": "The number of digits to the right of the decimal point. The maximum value is 38.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "integerType",
                                      "integerType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "18",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "interfaceObjectSet",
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
                                    "name": "interfaceTypeApiName",
                                    "description": "The name of the interface type in the API in UpperCamelCase format. To find the API name for your interface\ntype, use the `List interface types` endpoint or check the **Ontology Manager**.\n",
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
                                "name": "object",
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
                                    "name": "objectApiName",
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
                                  }
                                ]
                              },
                              {
                                "name": "timestamp",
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
                          },
                          {
                            "name": "required",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "booleanType",
                              "booleanType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "",
                            "children": []
                          },
                          {
                            "name": "typeClasses",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "TypeClass",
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
                                "name": "TypeClass",
                                "description": "Additional metadata that can be interpreted by user applications that interact with the Ontology\n",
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
                                    "name": "kind",
                                    "description": "A namespace for the type class.",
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
                                    "name": "name",
                                    "description": "The value of the type class.",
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
                            "name": "validation",
                            "description": "Validation metadata surfaced for a parameter.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": "",
                            "children": [
                              {
                                "name": "defaultValidation",
                                "description": "Validation constraints for a parameter.",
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
                                    "name": "allowedValues",
                                    "description": "The allowed-values constraint configured on an action parameter.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "oneOf": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "datetime": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "attachment": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "valueType": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "markdown": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "range": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "mustBeEmpty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "text": {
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
                                        "name": "oneOf",
                                        "description": "The parameter value must be one of a fixed set of labelled options.",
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
                                            "name": "options",
                                            "description": "The predefined set of options.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "listType",
                                              "listType": {
                                                "listItemAlias": "ParameterAllowedValueOption",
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
                                                "name": "ParameterAllowedValueOption",
                                                "description": "A possible value for the parameter.",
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
                                                    "name": "value",
                                                    "description": "Represents the value of data in the following format. Note that these values can be nested, for example an array of structs.\n| Type                                | JSON encoding                                         | Example                                                                                                                                                       |\n|-------------------------------------|-------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|\n| Array                               | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Attachment                          | string                                                | `\"ri.attachments.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"`                                                                                       |\n| Boolean                             | boolean                                               | `true`                                                                                                                                                        |\n| Byte                                | number                                                | `31`                                                                                                                                                          |\n| CipherText                          | string                                                | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"` |\n| Date                                | ISO 8601 extended local date string                   | `\"2021-05-01\"`                                                                                                                                                |\n| Decimal                             | string                                                | `\"2.718281828\"`                                                                                                                                               |\n| Double                              | number                                                | `3.14159265`                                                                                                                                                  |\n| EntrySet                            | array of JSON objects                                 | `[{\"key\": \"EMP1234\", \"value\": \"true\"}, {\"key\": \"EMP4444\", \"value\": \"false\"}]`                                                                                 |\n| Float                               | number                                                | `3.14159265`                                                                                                                                                  |\n| Geoshape                            | GeoJSON geometry, as an object or string              | `{\"type\": \"Point\", \"coordinates\": [102.0, 0.5]}`                                                                                                              |\n| Integer                             | number                                                | `238940`                                                                                                                                                      |\n| Long                                | string                                                | `\"58319870951433\"`                                                                                                                                            |\n| Marking                             | string                                                | `\"MU\"`                                                                                                                                                        |\n| Null                                | null                                                  | `null`                                                                                                                                                        |\n| Object Set                          | string OR the object set definition                   | `ri.object-set.main.versioned-object-set.h13274m8-23f5-431c-8aee-a4554157c57z`                                                                                |\n| Ontology Object Reference           | JSON encoding of the object's primary key             | `10033123` or `\"EMP1234\"`                                                                                                                                     |\n| Ontology Interface Object Reference | JSON encoding of the object's API name and primary key| `{\"objectTypeApiName\":\"Employee\", \"primaryKeyValue\":\"EMP1234\"}`                                                                                               |\n| Ontology Object Type Reference      | string of the object type's api name                  | `\"Employee\"`                                                                                                                                                  |\n| Scenario Reference                  | string of the scenario RID                            | `\"ri.actions..scenario.cf2a8a49-8b56-446d-ab04-a6bc7fadef48\"`                                                                                                 |\n| Set                                 | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Short                               | number                                                | `8739`                                                                                                                                                        |\n| String                              | string                                                | `\"Call me Ishmael\"`                                                                                                                                           |\n| Struct                              | JSON object                                           | `{\"name\": \"John Doe\", \"age\": 42}`                                                                                                                             |\n| TwoDimensionalAggregation           | JSON object                                           | `{\"groups\": [{\"key\": \"alpha\", \"value\": 100}, {\"key\": \"beta\", \"value\": 101}]}`                                                                                 |\n| ThreeDimensionalAggregation         | JSON object                                           | `{\"groups\": [{\"key\": \"NYC\", \"groups\": [{\"key\": \"Engineer\", \"value\" : 100}]}]}`                                                                                |\n| Timestamp                           | ISO 8601 extended offset date-time string in UTC zone | `\"2021-01-04T05:00:00Z\"`                                                                                                                                      |\n| Time Series Reference               | seriesId string or JSON object                        | `\"sensor-123\"`, `{\"seriesId\": \"sensor-123\", \"syncRid\": \"ri.time-series-catalog.main.sync.2f944bae-5851-4204-8615-920c969a9f2e\"}`, or `{\"templateRid\": \"ri.time-series-catalog.main.template.2f944bae-5851-4204-8615-920c969a9f2e\", \"templateVersion\": \"1\"}` |\n",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "anyType",
                                                      "anyType": {}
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
                                            "name": "otherValuesAllowed",
                                            "description": "Whether values outside `options` are allowed.",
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
                                      },
                                      {
                                        "name": "datetime",
                                        "description": "The parameter value must fall within the specified date or timestamp range.",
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
                                            "name": "gt",
                                            "description": "A datetime bound value.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "now": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "fixed": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "relative": {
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
                                                "name": "now",
                                                "description": "The current evaluation time itself. Carries no fields.",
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
                                                "name": "fixed",
                                                "description": "An absolute datetime bound (ISO 8601 timestamp or date string).",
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
                                                    "name": "value",
                                                    "description": "The source of a constraint bound value: either a literal or a reference to another parameter that is\nresolved when the action is validated or applied.\n",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "unionType",
                                                      "unionType": {
                                                        "subTypes": {
                                                          "static": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "parameterLength": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "parameterValue": {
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
                                                        "name": "static",
                                                        "description": "A literal constraint value.",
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
                                                            "name": "value",
                                                            "description": "Represents the value of data in the following format. Note that these values can be nested, for example an array of structs.\n| Type                                | JSON encoding                                         | Example                                                                                                                                                       |\n|-------------------------------------|-------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|\n| Array                               | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Attachment                          | string                                                | `\"ri.attachments.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"`                                                                                       |\n| Boolean                             | boolean                                               | `true`                                                                                                                                                        |\n| Byte                                | number                                                | `31`                                                                                                                                                          |\n| CipherText                          | string                                                | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"` |\n| Date                                | ISO 8601 extended local date string                   | `\"2021-05-01\"`                                                                                                                                                |\n| Decimal                             | string                                                | `\"2.718281828\"`                                                                                                                                               |\n| Double                              | number                                                | `3.14159265`                                                                                                                                                  |\n| EntrySet                            | array of JSON objects                                 | `[{\"key\": \"EMP1234\", \"value\": \"true\"}, {\"key\": \"EMP4444\", \"value\": \"false\"}]`                                                                                 |\n| Float                               | number                                                | `3.14159265`                                                                                                                                                  |\n| Geoshape                            | GeoJSON geometry, as an object or string              | `{\"type\": \"Point\", \"coordinates\": [102.0, 0.5]}`                                                                                                              |\n| Integer                             | number                                                | `238940`                                                                                                                                                      |\n| Long                                | string                                                | `\"58319870951433\"`                                                                                                                                            |\n| Marking                             | string                                                | `\"MU\"`                                                                                                                                                        |\n| Null                                | null                                                  | `null`                                                                                                                                                        |\n| Object Set                          | string OR the object set definition                   | `ri.object-set.main.versioned-object-set.h13274m8-23f5-431c-8aee-a4554157c57z`                                                                                |\n| Ontology Object Reference           | JSON encoding of the object's primary key             | `10033123` or `\"EMP1234\"`                                                                                                                                     |\n| Ontology Interface Object Reference | JSON encoding of the object's API name and primary key| `{\"objectTypeApiName\":\"Employee\", \"primaryKeyValue\":\"EMP1234\"}`                                                                                               |\n| Ontology Object Type Reference      | string of the object type's api name                  | `\"Employee\"`                                                                                                                                                  |\n| Scenario Reference                  | string of the scenario RID                            | `\"ri.actions..scenario.cf2a8a49-8b56-446d-ab04-a6bc7fadef48\"`                                                                                                 |\n| Set                                 | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Short                               | number                                                | `8739`                                                                                                                                                        |\n| String                              | string                                                | `\"Call me Ishmael\"`                                                                                                                                           |\n| Struct                              | JSON object                                           | `{\"name\": \"John Doe\", \"age\": 42}`                                                                                                                             |\n| TwoDimensionalAggregation           | JSON object                                           | `{\"groups\": [{\"key\": \"alpha\", \"value\": 100}, {\"key\": \"beta\", \"value\": 101}]}`                                                                                 |\n| ThreeDimensionalAggregation         | JSON object                                           | `{\"groups\": [{\"key\": \"NYC\", \"groups\": [{\"key\": \"Engineer\", \"value\" : 100}]}]}`                                                                                |\n| Timestamp                           | ISO 8601 extended offset date-time string in UTC zone | `\"2021-01-04T05:00:00Z\"`                                                                                                                                      |\n| Time Series Reference               | seriesId string or JSON object                        | `\"sensor-123\"`, `{\"seriesId\": \"sensor-123\", \"syncRid\": \"ri.time-series-catalog.main.sync.2f944bae-5851-4204-8615-920c969a9f2e\"}`, or `{\"templateRid\": \"ri.time-series-catalog.main.template.2f944bae-5851-4204-8615-920c969a9f2e\", \"templateVersion\": \"1\"}` |\n",
                                                            "generalDescription": null,
                                                            "type": {
                                                              "type": "anyType",
                                                              "anyType": {}
                                                            },
                                                            "required": true,
                                                            "format": null,
                                                            "example": "",
                                                            "children": []
                                                          }
                                                        ]
                                                      },
                                                      {
                                                        "name": "parameterLength",
                                                        "description": "The bound is the number of elements in another list parameter's value on the same action type. Clients\nshould tolerate a reference that cannot be resolved, as the referenced parameter is not itself guaranteed\nto be surfaced.\n",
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
                                                            "name": "parameterId",
                                                            "description": "The unique identifier of the parameter. Parameters are used as inputs when an action or query is applied.\nParameters can be viewed and managed in the **Ontology Manager**.\n",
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
                                                        "name": "parameterValue",
                                                        "description": "The bound is the value of another parameter on the same action type. Clients should tolerate a reference\nthat cannot be resolved, as the referenced parameter is not itself guaranteed to be surfaced.\n",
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
                                                            "name": "parameterId",
                                                            "description": "The unique identifier of the parameter. Parameters are used as inputs when an action or query is applied.\nParameters can be viewed and managed in the **Ontology Manager**.\n",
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
                                              },
                                              {
                                                "name": "relative",
                                                "description": "A datetime expressed as an offset from the current time.",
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
                                                    "name": "duration",
                                                    "description": "The magnitude of a relative datetime offset.",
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
                                                    "name": "unit",
                                                    "description": "Time unit for relative datetime offsets.",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "enumType",
                                                      "enumType": {
                                                        "items": [
                                                          "SECOND",
                                                          "MINUTE",
                                                          "HOUR",
                                                          "DAY",
                                                          "WEEK"
                                                        ]
                                                      }
                                                    },
                                                    "required": true,
                                                    "format": null,
                                                    "example": "",
                                                    "children": []
                                                  },
                                                  {
                                                    "name": "tense",
                                                    "description": "Direction of a relative datetime offset.",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "enumType",
                                                      "enumType": {
                                                        "items": [
                                                          "FUTURE",
                                                          "PAST"
                                                        ]
                                                      }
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
                                            "name": "gte",
                                            "description": "A datetime bound value.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "now": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "fixed": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "relative": {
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
                                                "name": "now",
                                                "description": "The current evaluation time itself. Carries no fields.",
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
                                                "name": "fixed",
                                                "description": "An absolute datetime bound (ISO 8601 timestamp or date string).",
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
                                                    "name": "value",
                                                    "description": "The source of a constraint bound value: either a literal or a reference to another parameter that is\nresolved when the action is validated or applied.\n",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "unionType",
                                                      "unionType": {
                                                        "subTypes": {
                                                          "static": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "parameterLength": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "parameterValue": {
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
                                                        "name": "static",
                                                        "description": "A literal constraint value.",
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
                                                            "name": "value",
                                                            "description": "Represents the value of data in the following format. Note that these values can be nested, for example an array of structs.\n| Type                                | JSON encoding                                         | Example                                                                                                                                                       |\n|-------------------------------------|-------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|\n| Array                               | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Attachment                          | string                                                | `\"ri.attachments.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"`                                                                                       |\n| Boolean                             | boolean                                               | `true`                                                                                                                                                        |\n| Byte                                | number                                                | `31`                                                                                                                                                          |\n| CipherText                          | string                                                | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"` |\n| Date                                | ISO 8601 extended local date string                   | `\"2021-05-01\"`                                                                                                                                                |\n| Decimal                             | string                                                | `\"2.718281828\"`                                                                                                                                               |\n| Double                              | number                                                | `3.14159265`                                                                                                                                                  |\n| EntrySet                            | array of JSON objects                                 | `[{\"key\": \"EMP1234\", \"value\": \"true\"}, {\"key\": \"EMP4444\", \"value\": \"false\"}]`                                                                                 |\n| Float                               | number                                                | `3.14159265`                                                                                                                                                  |\n| Geoshape                            | GeoJSON geometry, as an object or string              | `{\"type\": \"Point\", \"coordinates\": [102.0, 0.5]}`                                                                                                              |\n| Integer                             | number                                                | `238940`                                                                                                                                                      |\n| Long                                | string                                                | `\"58319870951433\"`                                                                                                                                            |\n| Marking                             | string                                                | `\"MU\"`                                                                                                                                                        |\n| Null                                | null                                                  | `null`                                                                                                                                                        |\n| Object Set                          | string OR the object set definition                   | `ri.object-set.main.versioned-object-set.h13274m8-23f5-431c-8aee-a4554157c57z`                                                                                |\n| Ontology Object Reference           | JSON encoding of the object's primary key             | `10033123` or `\"EMP1234\"`                                                                                                                                     |\n| Ontology Interface Object Reference | JSON encoding of the object's API name and primary key| `{\"objectTypeApiName\":\"Employee\", \"primaryKeyValue\":\"EMP1234\"}`                                                                                               |\n| Ontology Object Type Reference      | string of the object type's api name                  | `\"Employee\"`                                                                                                                                                  |\n| Scenario Reference                  | string of the scenario RID                            | `\"ri.actions..scenario.cf2a8a49-8b56-446d-ab04-a6bc7fadef48\"`                                                                                                 |\n| Set                                 | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Short                               | number                                                | `8739`                                                                                                                                                        |\n| String                              | string                                                | `\"Call me Ishmael\"`                                                                                                                                           |\n| Struct                              | JSON object                                           | `{\"name\": \"John Doe\", \"age\": 42}`                                                                                                                             |\n| TwoDimensionalAggregation           | JSON object                                           | `{\"groups\": [{\"key\": \"alpha\", \"value\": 100}, {\"key\": \"beta\", \"value\": 101}]}`                                                                                 |\n| ThreeDimensionalAggregation         | JSON object                                           | `{\"groups\": [{\"key\": \"NYC\", \"groups\": [{\"key\": \"Engineer\", \"value\" : 100}]}]}`                                                                                |\n| Timestamp                           | ISO 8601 extended offset date-time string in UTC zone | `\"2021-01-04T05:00:00Z\"`                                                                                                                                      |\n| Time Series Reference               | seriesId string or JSON object                        | `\"sensor-123\"`, `{\"seriesId\": \"sensor-123\", \"syncRid\": \"ri.time-series-catalog.main.sync.2f944bae-5851-4204-8615-920c969a9f2e\"}`, or `{\"templateRid\": \"ri.time-series-catalog.main.template.2f944bae-5851-4204-8615-920c969a9f2e\", \"templateVersion\": \"1\"}` |\n",
                                                            "generalDescription": null,
                                                            "type": {
                                                              "type": "anyType",
                                                              "anyType": {}
                                                            },
                                                            "required": true,
                                                            "format": null,
                                                            "example": "",
                                                            "children": []
                                                          }
                                                        ]
                                                      },
                                                      {
                                                        "name": "parameterLength",
                                                        "description": "The bound is the number of elements in another list parameter's value on the same action type. Clients\nshould tolerate a reference that cannot be resolved, as the referenced parameter is not itself guaranteed\nto be surfaced.\n",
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
                                                            "name": "parameterId",
                                                            "description": "The unique identifier of the parameter. Parameters are used as inputs when an action or query is applied.\nParameters can be viewed and managed in the **Ontology Manager**.\n",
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
                                                        "name": "parameterValue",
                                                        "description": "The bound is the value of another parameter on the same action type. Clients should tolerate a reference\nthat cannot be resolved, as the referenced parameter is not itself guaranteed to be surfaced.\n",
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
                                                            "name": "parameterId",
                                                            "description": "The unique identifier of the parameter. Parameters are used as inputs when an action or query is applied.\nParameters can be viewed and managed in the **Ontology Manager**.\n",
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
                                              },
                                              {
                                                "name": "relative",
                                                "description": "A datetime expressed as an offset from the current time.",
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
                                                    "name": "duration",
                                                    "description": "The magnitude of a relative datetime offset.",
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
                                                    "name": "unit",
                                                    "description": "Time unit for relative datetime offsets.",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "enumType",
                                                      "enumType": {
                                                        "items": [
                                                          "SECOND",
                                                          "MINUTE",
                                                          "HOUR",
                                                          "DAY",
                                                          "WEEK"
                                                        ]
                                                      }
                                                    },
                                                    "required": true,
                                                    "format": null,
                                                    "example": "",
                                                    "children": []
                                                  },
                                                  {
                                                    "name": "tense",
                                                    "description": "Direction of a relative datetime offset.",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "enumType",
                                                      "enumType": {
                                                        "items": [
                                                          "FUTURE",
                                                          "PAST"
                                                        ]
                                                      }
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
                                            "name": "lt",
                                            "description": "A datetime bound value.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "now": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "fixed": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "relative": {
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
                                                "name": "now",
                                                "description": "The current evaluation time itself. Carries no fields.",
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
                                                "name": "fixed",
                                                "description": "An absolute datetime bound (ISO 8601 timestamp or date string).",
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
                                                    "name": "value",
                                                    "description": "The source of a constraint bound value: either a literal or a reference to another parameter that is\nresolved when the action is validated or applied.\n",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "unionType",
                                                      "unionType": {
                                                        "subTypes": {
                                                          "static": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "parameterLength": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "parameterValue": {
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
                                                        "name": "static",
                                                        "description": "A literal constraint value.",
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
                                                            "name": "value",
                                                            "description": "Represents the value of data in the following format. Note that these values can be nested, for example an array of structs.\n| Type                                | JSON encoding                                         | Example                                                                                                                                                       |\n|-------------------------------------|-------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|\n| Array                               | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Attachment                          | string                                                | `\"ri.attachments.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"`                                                                                       |\n| Boolean                             | boolean                                               | `true`                                                                                                                                                        |\n| Byte                                | number                                                | `31`                                                                                                                                                          |\n| CipherText                          | string                                                | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"` |\n| Date                                | ISO 8601 extended local date string                   | `\"2021-05-01\"`                                                                                                                                                |\n| Decimal                             | string                                                | `\"2.718281828\"`                                                                                                                                               |\n| Double                              | number                                                | `3.14159265`                                                                                                                                                  |\n| EntrySet                            | array of JSON objects                                 | `[{\"key\": \"EMP1234\", \"value\": \"true\"}, {\"key\": \"EMP4444\", \"value\": \"false\"}]`                                                                                 |\n| Float                               | number                                                | `3.14159265`                                                                                                                                                  |\n| Geoshape                            | GeoJSON geometry, as an object or string              | `{\"type\": \"Point\", \"coordinates\": [102.0, 0.5]}`                                                                                                              |\n| Integer                             | number                                                | `238940`                                                                                                                                                      |\n| Long                                | string                                                | `\"58319870951433\"`                                                                                                                                            |\n| Marking                             | string                                                | `\"MU\"`                                                                                                                                                        |\n| Null                                | null                                                  | `null`                                                                                                                                                        |\n| Object Set                          | string OR the object set definition                   | `ri.object-set.main.versioned-object-set.h13274m8-23f5-431c-8aee-a4554157c57z`                                                                                |\n| Ontology Object Reference           | JSON encoding of the object's primary key             | `10033123` or `\"EMP1234\"`                                                                                                                                     |\n| Ontology Interface Object Reference | JSON encoding of the object's API name and primary key| `{\"objectTypeApiName\":\"Employee\", \"primaryKeyValue\":\"EMP1234\"}`                                                                                               |\n| Ontology Object Type Reference      | string of the object type's api name                  | `\"Employee\"`                                                                                                                                                  |\n| Scenario Reference                  | string of the scenario RID                            | `\"ri.actions..scenario.cf2a8a49-8b56-446d-ab04-a6bc7fadef48\"`                                                                                                 |\n| Set                                 | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Short                               | number                                                | `8739`                                                                                                                                                        |\n| String                              | string                                                | `\"Call me Ishmael\"`                                                                                                                                           |\n| Struct                              | JSON object                                           | `{\"name\": \"John Doe\", \"age\": 42}`                                                                                                                             |\n| TwoDimensionalAggregation           | JSON object                                           | `{\"groups\": [{\"key\": \"alpha\", \"value\": 100}, {\"key\": \"beta\", \"value\": 101}]}`                                                                                 |\n| ThreeDimensionalAggregation         | JSON object                                           | `{\"groups\": [{\"key\": \"NYC\", \"groups\": [{\"key\": \"Engineer\", \"value\" : 100}]}]}`                                                                                |\n| Timestamp                           | ISO 8601 extended offset date-time string in UTC zone | `\"2021-01-04T05:00:00Z\"`                                                                                                                                      |\n| Time Series Reference               | seriesId string or JSON object                        | `\"sensor-123\"`, `{\"seriesId\": \"sensor-123\", \"syncRid\": \"ri.time-series-catalog.main.sync.2f944bae-5851-4204-8615-920c969a9f2e\"}`, or `{\"templateRid\": \"ri.time-series-catalog.main.template.2f944bae-5851-4204-8615-920c969a9f2e\", \"templateVersion\": \"1\"}` |\n",
                                                            "generalDescription": null,
                                                            "type": {
                                                              "type": "anyType",
                                                              "anyType": {}
                                                            },
                                                            "required": true,
                                                            "format": null,
                                                            "example": "",
                                                            "children": []
                                                          }
                                                        ]
                                                      },
                                                      {
                                                        "name": "parameterLength",
                                                        "description": "The bound is the number of elements in another list parameter's value on the same action type. Clients\nshould tolerate a reference that cannot be resolved, as the referenced parameter is not itself guaranteed\nto be surfaced.\n",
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
                                                            "name": "parameterId",
                                                            "description": "The unique identifier of the parameter. Parameters are used as inputs when an action or query is applied.\nParameters can be viewed and managed in the **Ontology Manager**.\n",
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
                                                        "name": "parameterValue",
                                                        "description": "The bound is the value of another parameter on the same action type. Clients should tolerate a reference\nthat cannot be resolved, as the referenced parameter is not itself guaranteed to be surfaced.\n",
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
                                                            "name": "parameterId",
                                                            "description": "The unique identifier of the parameter. Parameters are used as inputs when an action or query is applied.\nParameters can be viewed and managed in the **Ontology Manager**.\n",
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
                                              },
                                              {
                                                "name": "relative",
                                                "description": "A datetime expressed as an offset from the current time.",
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
                                                    "name": "duration",
                                                    "description": "The magnitude of a relative datetime offset.",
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
                                                    "name": "unit",
                                                    "description": "Time unit for relative datetime offsets.",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "enumType",
                                                      "enumType": {
                                                        "items": [
                                                          "SECOND",
                                                          "MINUTE",
                                                          "HOUR",
                                                          "DAY",
                                                          "WEEK"
                                                        ]
                                                      }
                                                    },
                                                    "required": true,
                                                    "format": null,
                                                    "example": "",
                                                    "children": []
                                                  },
                                                  {
                                                    "name": "tense",
                                                    "description": "Direction of a relative datetime offset.",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "enumType",
                                                      "enumType": {
                                                        "items": [
                                                          "FUTURE",
                                                          "PAST"
                                                        ]
                                                      }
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
                                            "name": "lte",
                                            "description": "A datetime bound value.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "now": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "fixed": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "relative": {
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
                                                "name": "now",
                                                "description": "The current evaluation time itself. Carries no fields.",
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
                                                "name": "fixed",
                                                "description": "An absolute datetime bound (ISO 8601 timestamp or date string).",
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
                                                    "name": "value",
                                                    "description": "The source of a constraint bound value: either a literal or a reference to another parameter that is\nresolved when the action is validated or applied.\n",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "unionType",
                                                      "unionType": {
                                                        "subTypes": {
                                                          "static": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "parameterLength": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "parameterValue": {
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
                                                        "name": "static",
                                                        "description": "A literal constraint value.",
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
                                                            "name": "value",
                                                            "description": "Represents the value of data in the following format. Note that these values can be nested, for example an array of structs.\n| Type                                | JSON encoding                                         | Example                                                                                                                                                       |\n|-------------------------------------|-------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|\n| Array                               | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Attachment                          | string                                                | `\"ri.attachments.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"`                                                                                       |\n| Boolean                             | boolean                                               | `true`                                                                                                                                                        |\n| Byte                                | number                                                | `31`                                                                                                                                                          |\n| CipherText                          | string                                                | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"` |\n| Date                                | ISO 8601 extended local date string                   | `\"2021-05-01\"`                                                                                                                                                |\n| Decimal                             | string                                                | `\"2.718281828\"`                                                                                                                                               |\n| Double                              | number                                                | `3.14159265`                                                                                                                                                  |\n| EntrySet                            | array of JSON objects                                 | `[{\"key\": \"EMP1234\", \"value\": \"true\"}, {\"key\": \"EMP4444\", \"value\": \"false\"}]`                                                                                 |\n| Float                               | number                                                | `3.14159265`                                                                                                                                                  |\n| Geoshape                            | GeoJSON geometry, as an object or string              | `{\"type\": \"Point\", \"coordinates\": [102.0, 0.5]}`                                                                                                              |\n| Integer                             | number                                                | `238940`                                                                                                                                                      |\n| Long                                | string                                                | `\"58319870951433\"`                                                                                                                                            |\n| Marking                             | string                                                | `\"MU\"`                                                                                                                                                        |\n| Null                                | null                                                  | `null`                                                                                                                                                        |\n| Object Set                          | string OR the object set definition                   | `ri.object-set.main.versioned-object-set.h13274m8-23f5-431c-8aee-a4554157c57z`                                                                                |\n| Ontology Object Reference           | JSON encoding of the object's primary key             | `10033123` or `\"EMP1234\"`                                                                                                                                     |\n| Ontology Interface Object Reference | JSON encoding of the object's API name and primary key| `{\"objectTypeApiName\":\"Employee\", \"primaryKeyValue\":\"EMP1234\"}`                                                                                               |\n| Ontology Object Type Reference      | string of the object type's api name                  | `\"Employee\"`                                                                                                                                                  |\n| Scenario Reference                  | string of the scenario RID                            | `\"ri.actions..scenario.cf2a8a49-8b56-446d-ab04-a6bc7fadef48\"`                                                                                                 |\n| Set                                 | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Short                               | number                                                | `8739`                                                                                                                                                        |\n| String                              | string                                                | `\"Call me Ishmael\"`                                                                                                                                           |\n| Struct                              | JSON object                                           | `{\"name\": \"John Doe\", \"age\": 42}`                                                                                                                             |\n| TwoDimensionalAggregation           | JSON object                                           | `{\"groups\": [{\"key\": \"alpha\", \"value\": 100}, {\"key\": \"beta\", \"value\": 101}]}`                                                                                 |\n| ThreeDimensionalAggregation         | JSON object                                           | `{\"groups\": [{\"key\": \"NYC\", \"groups\": [{\"key\": \"Engineer\", \"value\" : 100}]}]}`                                                                                |\n| Timestamp                           | ISO 8601 extended offset date-time string in UTC zone | `\"2021-01-04T05:00:00Z\"`                                                                                                                                      |\n| Time Series Reference               | seriesId string or JSON object                        | `\"sensor-123\"`, `{\"seriesId\": \"sensor-123\", \"syncRid\": \"ri.time-series-catalog.main.sync.2f944bae-5851-4204-8615-920c969a9f2e\"}`, or `{\"templateRid\": \"ri.time-series-catalog.main.template.2f944bae-5851-4204-8615-920c969a9f2e\", \"templateVersion\": \"1\"}` |\n",
                                                            "generalDescription": null,
                                                            "type": {
                                                              "type": "anyType",
                                                              "anyType": {}
                                                            },
                                                            "required": true,
                                                            "format": null,
                                                            "example": "",
                                                            "children": []
                                                          }
                                                        ]
                                                      },
                                                      {
                                                        "name": "parameterLength",
                                                        "description": "The bound is the number of elements in another list parameter's value on the same action type. Clients\nshould tolerate a reference that cannot be resolved, as the referenced parameter is not itself guaranteed\nto be surfaced.\n",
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
                                                            "name": "parameterId",
                                                            "description": "The unique identifier of the parameter. Parameters are used as inputs when an action or query is applied.\nParameters can be viewed and managed in the **Ontology Manager**.\n",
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
                                                        "name": "parameterValue",
                                                        "description": "The bound is the value of another parameter on the same action type. Clients should tolerate a reference\nthat cannot be resolved, as the referenced parameter is not itself guaranteed to be surfaced.\n",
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
                                                            "name": "parameterId",
                                                            "description": "The unique identifier of the parameter. Parameters are used as inputs when an action or query is applied.\nParameters can be viewed and managed in the **Ontology Manager**.\n",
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
                                              },
                                              {
                                                "name": "relative",
                                                "description": "A datetime expressed as an offset from the current time.",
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
                                                    "name": "duration",
                                                    "description": "The magnitude of a relative datetime offset.",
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
                                                    "name": "unit",
                                                    "description": "Time unit for relative datetime offsets.",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "enumType",
                                                      "enumType": {
                                                        "items": [
                                                          "SECOND",
                                                          "MINUTE",
                                                          "HOUR",
                                                          "DAY",
                                                          "WEEK"
                                                        ]
                                                      }
                                                    },
                                                    "required": true,
                                                    "format": null,
                                                    "example": "",
                                                    "children": []
                                                  },
                                                  {
                                                    "name": "tense",
                                                    "description": "Direction of a relative datetime offset.",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "enumType",
                                                      "enumType": {
                                                        "items": [
                                                          "FUTURE",
                                                          "PAST"
                                                        ]
                                                      }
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
                                      },
                                      {
                                        "name": "attachment",
                                        "description": "The parameter value (an attachment rid) must reference an attachment within the configured size limit.",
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
                                            "name": "maxSizeBytes",
                                            "description": "The size of the file or attachment in bytes.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "stringType",
                                              "stringType": {}
                                            },
                                            "required": false,
                                            "format": {
                                              "type": "longFormat",
                                              "longFormat": {}
                                            },
                                            "example": "72526847",
                                            "children": []
                                          }
                                        ]
                                      },
                                      {
                                        "name": "valueType",
                                        "description": "The parameter value must conform to the referenced value type.",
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
                                            "name": "apiName",
                                            "description": "The name of the value type in the API in camelCase format.",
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
                                            "name": "versionId",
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
                                        "name": "markdown",
                                        "description": "The parameter value (a markdown-formatted string) must satisfy the configured length bounds.",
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
                                            "name": "gte",
                                            "description": "Character length greater than or equal.",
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
                                            "name": "lte",
                                            "description": "Character length less than or equal.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "integerType",
                                              "integerType": {}
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": "",
                                            "children": []
                                          }
                                        ]
                                      },
                                      {
                                        "name": "range",
                                        "description": "The parameter value must fall within the specified numeric range.\n",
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
                                            "name": "gt",
                                            "description": "The source of a constraint bound value: either a literal or a reference to another parameter that is\nresolved when the action is validated or applied.\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "static": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "parameterLength": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "parameterValue": {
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
                                                "name": "static",
                                                "description": "A literal constraint value.",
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
                                                    "name": "value",
                                                    "description": "Represents the value of data in the following format. Note that these values can be nested, for example an array of structs.\n| Type                                | JSON encoding                                         | Example                                                                                                                                                       |\n|-------------------------------------|-------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|\n| Array                               | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Attachment                          | string                                                | `\"ri.attachments.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"`                                                                                       |\n| Boolean                             | boolean                                               | `true`                                                                                                                                                        |\n| Byte                                | number                                                | `31`                                                                                                                                                          |\n| CipherText                          | string                                                | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"` |\n| Date                                | ISO 8601 extended local date string                   | `\"2021-05-01\"`                                                                                                                                                |\n| Decimal                             | string                                                | `\"2.718281828\"`                                                                                                                                               |\n| Double                              | number                                                | `3.14159265`                                                                                                                                                  |\n| EntrySet                            | array of JSON objects                                 | `[{\"key\": \"EMP1234\", \"value\": \"true\"}, {\"key\": \"EMP4444\", \"value\": \"false\"}]`                                                                                 |\n| Float                               | number                                                | `3.14159265`                                                                                                                                                  |\n| Geoshape                            | GeoJSON geometry, as an object or string              | `{\"type\": \"Point\", \"coordinates\": [102.0, 0.5]}`                                                                                                              |\n| Integer                             | number                                                | `238940`                                                                                                                                                      |\n| Long                                | string                                                | `\"58319870951433\"`                                                                                                                                            |\n| Marking                             | string                                                | `\"MU\"`                                                                                                                                                        |\n| Null                                | null                                                  | `null`                                                                                                                                                        |\n| Object Set                          | string OR the object set definition                   | `ri.object-set.main.versioned-object-set.h13274m8-23f5-431c-8aee-a4554157c57z`                                                                                |\n| Ontology Object Reference           | JSON encoding of the object's primary key             | `10033123` or `\"EMP1234\"`                                                                                                                                     |\n| Ontology Interface Object Reference | JSON encoding of the object's API name and primary key| `{\"objectTypeApiName\":\"Employee\", \"primaryKeyValue\":\"EMP1234\"}`                                                                                               |\n| Ontology Object Type Reference      | string of the object type's api name                  | `\"Employee\"`                                                                                                                                                  |\n| Scenario Reference                  | string of the scenario RID                            | `\"ri.actions..scenario.cf2a8a49-8b56-446d-ab04-a6bc7fadef48\"`                                                                                                 |\n| Set                                 | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Short                               | number                                                | `8739`                                                                                                                                                        |\n| String                              | string                                                | `\"Call me Ishmael\"`                                                                                                                                           |\n| Struct                              | JSON object                                           | `{\"name\": \"John Doe\", \"age\": 42}`                                                                                                                             |\n| TwoDimensionalAggregation           | JSON object                                           | `{\"groups\": [{\"key\": \"alpha\", \"value\": 100}, {\"key\": \"beta\", \"value\": 101}]}`                                                                                 |\n| ThreeDimensionalAggregation         | JSON object                                           | `{\"groups\": [{\"key\": \"NYC\", \"groups\": [{\"key\": \"Engineer\", \"value\" : 100}]}]}`                                                                                |\n| Timestamp                           | ISO 8601 extended offset date-time string in UTC zone | `\"2021-01-04T05:00:00Z\"`                                                                                                                                      |\n| Time Series Reference               | seriesId string or JSON object                        | `\"sensor-123\"`, `{\"seriesId\": \"sensor-123\", \"syncRid\": \"ri.time-series-catalog.main.sync.2f944bae-5851-4204-8615-920c969a9f2e\"}`, or `{\"templateRid\": \"ri.time-series-catalog.main.template.2f944bae-5851-4204-8615-920c969a9f2e\", \"templateVersion\": \"1\"}` |\n",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "anyType",
                                                      "anyType": {}
                                                    },
                                                    "required": true,
                                                    "format": null,
                                                    "example": "",
                                                    "children": []
                                                  }
                                                ]
                                              },
                                              {
                                                "name": "parameterLength",
                                                "description": "The bound is the number of elements in another list parameter's value on the same action type. Clients\nshould tolerate a reference that cannot be resolved, as the referenced parameter is not itself guaranteed\nto be surfaced.\n",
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
                                                    "name": "parameterId",
                                                    "description": "The unique identifier of the parameter. Parameters are used as inputs when an action or query is applied.\nParameters can be viewed and managed in the **Ontology Manager**.\n",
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
                                                "name": "parameterValue",
                                                "description": "The bound is the value of another parameter on the same action type. Clients should tolerate a reference\nthat cannot be resolved, as the referenced parameter is not itself guaranteed to be surfaced.\n",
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
                                                    "name": "parameterId",
                                                    "description": "The unique identifier of the parameter. Parameters are used as inputs when an action or query is applied.\nParameters can be viewed and managed in the **Ontology Manager**.\n",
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
                                            "name": "gte",
                                            "description": "The source of a constraint bound value: either a literal or a reference to another parameter that is\nresolved when the action is validated or applied.\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "static": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "parameterLength": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "parameterValue": {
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
                                                "name": "static",
                                                "description": "A literal constraint value.",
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
                                                    "name": "value",
                                                    "description": "Represents the value of data in the following format. Note that these values can be nested, for example an array of structs.\n| Type                                | JSON encoding                                         | Example                                                                                                                                                       |\n|-------------------------------------|-------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|\n| Array                               | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Attachment                          | string                                                | `\"ri.attachments.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"`                                                                                       |\n| Boolean                             | boolean                                               | `true`                                                                                                                                                        |\n| Byte                                | number                                                | `31`                                                                                                                                                          |\n| CipherText                          | string                                                | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"` |\n| Date                                | ISO 8601 extended local date string                   | `\"2021-05-01\"`                                                                                                                                                |\n| Decimal                             | string                                                | `\"2.718281828\"`                                                                                                                                               |\n| Double                              | number                                                | `3.14159265`                                                                                                                                                  |\n| EntrySet                            | array of JSON objects                                 | `[{\"key\": \"EMP1234\", \"value\": \"true\"}, {\"key\": \"EMP4444\", \"value\": \"false\"}]`                                                                                 |\n| Float                               | number                                                | `3.14159265`                                                                                                                                                  |\n| Geoshape                            | GeoJSON geometry, as an object or string              | `{\"type\": \"Point\", \"coordinates\": [102.0, 0.5]}`                                                                                                              |\n| Integer                             | number                                                | `238940`                                                                                                                                                      |\n| Long                                | string                                                | `\"58319870951433\"`                                                                                                                                            |\n| Marking                             | string                                                | `\"MU\"`                                                                                                                                                        |\n| Null                                | null                                                  | `null`                                                                                                                                                        |\n| Object Set                          | string OR the object set definition                   | `ri.object-set.main.versioned-object-set.h13274m8-23f5-431c-8aee-a4554157c57z`                                                                                |\n| Ontology Object Reference           | JSON encoding of the object's primary key             | `10033123` or `\"EMP1234\"`                                                                                                                                     |\n| Ontology Interface Object Reference | JSON encoding of the object's API name and primary key| `{\"objectTypeApiName\":\"Employee\", \"primaryKeyValue\":\"EMP1234\"}`                                                                                               |\n| Ontology Object Type Reference      | string of the object type's api name                  | `\"Employee\"`                                                                                                                                                  |\n| Scenario Reference                  | string of the scenario RID                            | `\"ri.actions..scenario.cf2a8a49-8b56-446d-ab04-a6bc7fadef48\"`                                                                                                 |\n| Set                                 | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Short                               | number                                                | `8739`                                                                                                                                                        |\n| String                              | string                                                | `\"Call me Ishmael\"`                                                                                                                                           |\n| Struct                              | JSON object                                           | `{\"name\": \"John Doe\", \"age\": 42}`                                                                                                                             |\n| TwoDimensionalAggregation           | JSON object                                           | `{\"groups\": [{\"key\": \"alpha\", \"value\": 100}, {\"key\": \"beta\", \"value\": 101}]}`                                                                                 |\n| ThreeDimensionalAggregation         | JSON object                                           | `{\"groups\": [{\"key\": \"NYC\", \"groups\": [{\"key\": \"Engineer\", \"value\" : 100}]}]}`                                                                                |\n| Timestamp                           | ISO 8601 extended offset date-time string in UTC zone | `\"2021-01-04T05:00:00Z\"`                                                                                                                                      |\n| Time Series Reference               | seriesId string or JSON object                        | `\"sensor-123\"`, `{\"seriesId\": \"sensor-123\", \"syncRid\": \"ri.time-series-catalog.main.sync.2f944bae-5851-4204-8615-920c969a9f2e\"}`, or `{\"templateRid\": \"ri.time-series-catalog.main.template.2f944bae-5851-4204-8615-920c969a9f2e\", \"templateVersion\": \"1\"}` |\n",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "anyType",
                                                      "anyType": {}
                                                    },
                                                    "required": true,
                                                    "format": null,
                                                    "example": "",
                                                    "children": []
                                                  }
                                                ]
                                              },
                                              {
                                                "name": "parameterLength",
                                                "description": "The bound is the number of elements in another list parameter's value on the same action type. Clients\nshould tolerate a reference that cannot be resolved, as the referenced parameter is not itself guaranteed\nto be surfaced.\n",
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
                                                    "name": "parameterId",
                                                    "description": "The unique identifier of the parameter. Parameters are used as inputs when an action or query is applied.\nParameters can be viewed and managed in the **Ontology Manager**.\n",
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
                                                "name": "parameterValue",
                                                "description": "The bound is the value of another parameter on the same action type. Clients should tolerate a reference\nthat cannot be resolved, as the referenced parameter is not itself guaranteed to be surfaced.\n",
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
                                                    "name": "parameterId",
                                                    "description": "The unique identifier of the parameter. Parameters are used as inputs when an action or query is applied.\nParameters can be viewed and managed in the **Ontology Manager**.\n",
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
                                            "name": "lt",
                                            "description": "The source of a constraint bound value: either a literal or a reference to another parameter that is\nresolved when the action is validated or applied.\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "static": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "parameterLength": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "parameterValue": {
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
                                                "name": "static",
                                                "description": "A literal constraint value.",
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
                                                    "name": "value",
                                                    "description": "Represents the value of data in the following format. Note that these values can be nested, for example an array of structs.\n| Type                                | JSON encoding                                         | Example                                                                                                                                                       |\n|-------------------------------------|-------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|\n| Array                               | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Attachment                          | string                                                | `\"ri.attachments.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"`                                                                                       |\n| Boolean                             | boolean                                               | `true`                                                                                                                                                        |\n| Byte                                | number                                                | `31`                                                                                                                                                          |\n| CipherText                          | string                                                | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"` |\n| Date                                | ISO 8601 extended local date string                   | `\"2021-05-01\"`                                                                                                                                                |\n| Decimal                             | string                                                | `\"2.718281828\"`                                                                                                                                               |\n| Double                              | number                                                | `3.14159265`                                                                                                                                                  |\n| EntrySet                            | array of JSON objects                                 | `[{\"key\": \"EMP1234\", \"value\": \"true\"}, {\"key\": \"EMP4444\", \"value\": \"false\"}]`                                                                                 |\n| Float                               | number                                                | `3.14159265`                                                                                                                                                  |\n| Geoshape                            | GeoJSON geometry, as an object or string              | `{\"type\": \"Point\", \"coordinates\": [102.0, 0.5]}`                                                                                                              |\n| Integer                             | number                                                | `238940`                                                                                                                                                      |\n| Long                                | string                                                | `\"58319870951433\"`                                                                                                                                            |\n| Marking                             | string                                                | `\"MU\"`                                                                                                                                                        |\n| Null                                | null                                                  | `null`                                                                                                                                                        |\n| Object Set                          | string OR the object set definition                   | `ri.object-set.main.versioned-object-set.h13274m8-23f5-431c-8aee-a4554157c57z`                                                                                |\n| Ontology Object Reference           | JSON encoding of the object's primary key             | `10033123` or `\"EMP1234\"`                                                                                                                                     |\n| Ontology Interface Object Reference | JSON encoding of the object's API name and primary key| `{\"objectTypeApiName\":\"Employee\", \"primaryKeyValue\":\"EMP1234\"}`                                                                                               |\n| Ontology Object Type Reference      | string of the object type's api name                  | `\"Employee\"`                                                                                                                                                  |\n| Scenario Reference                  | string of the scenario RID                            | `\"ri.actions..scenario.cf2a8a49-8b56-446d-ab04-a6bc7fadef48\"`                                                                                                 |\n| Set                                 | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Short                               | number                                                | `8739`                                                                                                                                                        |\n| String                              | string                                                | `\"Call me Ishmael\"`                                                                                                                                           |\n| Struct                              | JSON object                                           | `{\"name\": \"John Doe\", \"age\": 42}`                                                                                                                             |\n| TwoDimensionalAggregation           | JSON object                                           | `{\"groups\": [{\"key\": \"alpha\", \"value\": 100}, {\"key\": \"beta\", \"value\": 101}]}`                                                                                 |\n| ThreeDimensionalAggregation         | JSON object                                           | `{\"groups\": [{\"key\": \"NYC\", \"groups\": [{\"key\": \"Engineer\", \"value\" : 100}]}]}`                                                                                |\n| Timestamp                           | ISO 8601 extended offset date-time string in UTC zone | `\"2021-01-04T05:00:00Z\"`                                                                                                                                      |\n| Time Series Reference               | seriesId string or JSON object                        | `\"sensor-123\"`, `{\"seriesId\": \"sensor-123\", \"syncRid\": \"ri.time-series-catalog.main.sync.2f944bae-5851-4204-8615-920c969a9f2e\"}`, or `{\"templateRid\": \"ri.time-series-catalog.main.template.2f944bae-5851-4204-8615-920c969a9f2e\", \"templateVersion\": \"1\"}` |\n",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "anyType",
                                                      "anyType": {}
                                                    },
                                                    "required": true,
                                                    "format": null,
                                                    "example": "",
                                                    "children": []
                                                  }
                                                ]
                                              },
                                              {
                                                "name": "parameterLength",
                                                "description": "The bound is the number of elements in another list parameter's value on the same action type. Clients\nshould tolerate a reference that cannot be resolved, as the referenced parameter is not itself guaranteed\nto be surfaced.\n",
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
                                                    "name": "parameterId",
                                                    "description": "The unique identifier of the parameter. Parameters are used as inputs when an action or query is applied.\nParameters can be viewed and managed in the **Ontology Manager**.\n",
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
                                                "name": "parameterValue",
                                                "description": "The bound is the value of another parameter on the same action type. Clients should tolerate a reference\nthat cannot be resolved, as the referenced parameter is not itself guaranteed to be surfaced.\n",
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
                                                    "name": "parameterId",
                                                    "description": "The unique identifier of the parameter. Parameters are used as inputs when an action or query is applied.\nParameters can be viewed and managed in the **Ontology Manager**.\n",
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
                                            "name": "lte",
                                            "description": "The source of a constraint bound value: either a literal or a reference to another parameter that is\nresolved when the action is validated or applied.\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "static": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "parameterLength": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "parameterValue": {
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
                                                "name": "static",
                                                "description": "A literal constraint value.",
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
                                                    "name": "value",
                                                    "description": "Represents the value of data in the following format. Note that these values can be nested, for example an array of structs.\n| Type                                | JSON encoding                                         | Example                                                                                                                                                       |\n|-------------------------------------|-------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|\n| Array                               | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Attachment                          | string                                                | `\"ri.attachments.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"`                                                                                       |\n| Boolean                             | boolean                                               | `true`                                                                                                                                                        |\n| Byte                                | number                                                | `31`                                                                                                                                                          |\n| CipherText                          | string                                                | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"` |\n| Date                                | ISO 8601 extended local date string                   | `\"2021-05-01\"`                                                                                                                                                |\n| Decimal                             | string                                                | `\"2.718281828\"`                                                                                                                                               |\n| Double                              | number                                                | `3.14159265`                                                                                                                                                  |\n| EntrySet                            | array of JSON objects                                 | `[{\"key\": \"EMP1234\", \"value\": \"true\"}, {\"key\": \"EMP4444\", \"value\": \"false\"}]`                                                                                 |\n| Float                               | number                                                | `3.14159265`                                                                                                                                                  |\n| Geoshape                            | GeoJSON geometry, as an object or string              | `{\"type\": \"Point\", \"coordinates\": [102.0, 0.5]}`                                                                                                              |\n| Integer                             | number                                                | `238940`                                                                                                                                                      |\n| Long                                | string                                                | `\"58319870951433\"`                                                                                                                                            |\n| Marking                             | string                                                | `\"MU\"`                                                                                                                                                        |\n| Null                                | null                                                  | `null`                                                                                                                                                        |\n| Object Set                          | string OR the object set definition                   | `ri.object-set.main.versioned-object-set.h13274m8-23f5-431c-8aee-a4554157c57z`                                                                                |\n| Ontology Object Reference           | JSON encoding of the object's primary key             | `10033123` or `\"EMP1234\"`                                                                                                                                     |\n| Ontology Interface Object Reference | JSON encoding of the object's API name and primary key| `{\"objectTypeApiName\":\"Employee\", \"primaryKeyValue\":\"EMP1234\"}`                                                                                               |\n| Ontology Object Type Reference      | string of the object type's api name                  | `\"Employee\"`                                                                                                                                                  |\n| Scenario Reference                  | string of the scenario RID                            | `\"ri.actions..scenario.cf2a8a49-8b56-446d-ab04-a6bc7fadef48\"`                                                                                                 |\n| Set                                 | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Short                               | number                                                | `8739`                                                                                                                                                        |\n| String                              | string                                                | `\"Call me Ishmael\"`                                                                                                                                           |\n| Struct                              | JSON object                                           | `{\"name\": \"John Doe\", \"age\": 42}`                                                                                                                             |\n| TwoDimensionalAggregation           | JSON object                                           | `{\"groups\": [{\"key\": \"alpha\", \"value\": 100}, {\"key\": \"beta\", \"value\": 101}]}`                                                                                 |\n| ThreeDimensionalAggregation         | JSON object                                           | `{\"groups\": [{\"key\": \"NYC\", \"groups\": [{\"key\": \"Engineer\", \"value\" : 100}]}]}`                                                                                |\n| Timestamp                           | ISO 8601 extended offset date-time string in UTC zone | `\"2021-01-04T05:00:00Z\"`                                                                                                                                      |\n| Time Series Reference               | seriesId string or JSON object                        | `\"sensor-123\"`, `{\"seriesId\": \"sensor-123\", \"syncRid\": \"ri.time-series-catalog.main.sync.2f944bae-5851-4204-8615-920c969a9f2e\"}`, or `{\"templateRid\": \"ri.time-series-catalog.main.template.2f944bae-5851-4204-8615-920c969a9f2e\", \"templateVersion\": \"1\"}` |\n",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "anyType",
                                                      "anyType": {}
                                                    },
                                                    "required": true,
                                                    "format": null,
                                                    "example": "",
                                                    "children": []
                                                  }
                                                ]
                                              },
                                              {
                                                "name": "parameterLength",
                                                "description": "The bound is the number of elements in another list parameter's value on the same action type. Clients\nshould tolerate a reference that cannot be resolved, as the referenced parameter is not itself guaranteed\nto be surfaced.\n",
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
                                                    "name": "parameterId",
                                                    "description": "The unique identifier of the parameter. Parameters are used as inputs when an action or query is applied.\nParameters can be viewed and managed in the **Ontology Manager**.\n",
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
                                                "name": "parameterValue",
                                                "description": "The bound is the value of another parameter on the same action type. Clients should tolerate a reference\nthat cannot be resolved, as the referenced parameter is not itself guaranteed to be surfaced.\n",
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
                                                    "name": "parameterId",
                                                    "description": "The unique identifier of the parameter. Parameters are used as inputs when an action or query is applied.\nParameters can be viewed and managed in the **Ontology Manager**.\n",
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
                                      },
                                      {
                                        "name": "mustBeEmpty",
                                        "description": "The parameter must be omitted or empty.",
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
                                        "name": "text",
                                        "description": "The parameter value (a string) must satisfy the configured length bounds and/or regex\npattern.\n",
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
                                            "name": "gte",
                                            "description": "Character length greater than or equal.",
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
                                            "name": "lte",
                                            "description": "Character length less than or equal.",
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
                                            "name": "regex",
                                            "description": "The regular expression. Format and supported syntax match Elasticsearch regex semantics.",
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
                                            "name": "configuredFailureMessage",
                                            "description": "Message returned when the value does not match the pattern.",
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
                                    "name": "arraySize",
                                    "description": "Bounds on the size of an array-typed parameter.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "",
                                    "children": [
                                      {
                                        "name": "gte",
                                        "description": "Greater than or equal.",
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
                                        "name": "lte",
                                        "description": "Less than or equal.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "integerType",
                                          "integerType": {}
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
                      }
                    ]
                  },
                  {
                    "name": "rid",
                    "description": "The unique resource identifier of an action type, useful for interacting with other Foundry APIs.\n",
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
                    "name": "operations",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "LogicRule",
                        "listItemType": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "deleteInterfaceObject": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "modifyInterfaceObject": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "modifyObject": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "deleteObject": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "createInterfaceObject": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "deleteLink": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "createObject": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "createLink": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "applyScenario": {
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
                        "name": "LogicRule",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "deleteInterfaceObject": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "modifyInterfaceObject": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "modifyObject": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "deleteObject": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "createInterfaceObject": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "deleteLink": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "createObject": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "createLink": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "applyScenario": {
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
                            "name": "deleteInterfaceObject",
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
                                "name": "interfaceTypeApiName",
                                "description": "The name of the interface type in the API in UpperCamelCase format. To find the API name for your interface\ntype, use the `List interface types` endpoint or check the **Ontology Manager**.\n",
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
                            "name": "modifyInterfaceObject",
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
                                "name": "interfaceTypeApiName",
                                "description": "The name of the interface type in the API in UpperCamelCase format. To find the API name for your interface\ntype, use the `List interface types` endpoint or check the **Ontology Manager**.\n",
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
                            "name": "modifyObject",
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
                              }
                            ]
                          },
                          {
                            "name": "deleteObject",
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
                              }
                            ]
                          },
                          {
                            "name": "createInterfaceObject",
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
                                "name": "interfaceTypeApiName",
                                "description": "The name of the interface type in the API in UpperCamelCase format. To find the API name for your interface\ntype, use the `List interface types` endpoint or check the **Ontology Manager**.\n",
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
                            "name": "deleteLink",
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
                                "name": "linkTypeApiNameAtoB",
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
                                "name": "linkTypeApiNameBtoA",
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
                                "name": "aSideObjectTypeApiName",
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
                                "name": "bSideObjectTypeApiName",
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
                              }
                            ]
                          },
                          {
                            "name": "createObject",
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
                              }
                            ]
                          },
                          {
                            "name": "createLink",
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
                                "name": "linkTypeApiNameAtoB",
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
                                "name": "linkTypeApiNameBtoA",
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
                                "name": "aSideObjectTypeApiName",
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
                                "name": "bSideObjectTypeApiName",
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
                              }
                            ]
                          },
                          {
                            "name": "applyScenario",
                            "description": "An Action rule that applies the edits accumulated on a referenced Scenario onto the ontology data context\nwhere the Action is applied. If the Action is applied in the context of main ontology data, the edits are\napplied there. If the Action is applied in the context of another Scenario, the edits are applied in that\nother Scenario.\n\nThe scenario is supplied through the parameter identified by `scenarioParameter` of type\n`scenarioReference`. The affected object types and link types are explicitly enumerated in the scope.\n",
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
                                "name": "scenarioParameter",
                                "description": "The unique identifier of the parameter. Parameters are used as inputs when an action or query is applied.\nParameters can be viewed and managed in the **Ontology Manager**.\n",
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
                                "name": "objectTypeApiNames",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "ObjectTypeApiName",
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
                                    "name": "ObjectTypeApiName",
                                    "description": "The name of the object type in the API in camelCase format. To find the API name for your Object Type, use the\n`List object types` endpoint or check the **Ontology Manager**.\n",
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
                                "name": "linkTypes",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "ObjectTypeLinkTypeApiNameMapping",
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
                                    "name": "ObjectTypeLinkTypeApiNameMapping",
                                    "description": "Groups link type API names by the object type they're scoped to. Link type API names are only unique within\nan object type, so this pairing is required to identify a link type unambiguously.\n",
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
                                        "name": "linkTypes",
                                        "description": "The list of link type API names scoped by the object type.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "LinkTypeApiName",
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
                                            "name": "LinkTypeApiName",
                                            "description": "The name of the link type in the API. To find the API name for your Link Type, check the **Ontology Manager**\napplication.\n",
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
                          }
                        ]
                      }
                    ]
                  },
                  {
                    "name": "toolDescription",
                    "description": "Optional description intended for tool use contexts, such as AI agents.",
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
                    "name": "returnType",
                    "description": "A union of all the types supported by Ontology Query parameters or outputs.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "date": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "interfaceObject": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "struct": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "string": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "range": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "integer": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "threeDimensionalAggregation": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "float": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "long": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "principal": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "unsupported": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "attachment": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "array": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "objectSet": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "twoDimensionalAggregation": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "typeReference": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "vector": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "group": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "timestamp": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "set": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "void": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "entrySet": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "double": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "union": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "geoshape": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "boolean": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "marking": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "mediaReference": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "null": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "binary": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "interfaceObjectSet": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "user": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "object": {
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
                        "name": "date",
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
                      },
                      {
                        "name": "interfaceObject",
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
                            "name": "interfaceTypeApiName",
                            "description": "The name of the interface type in the API in UpperCamelCase format. To find the API name for your interface\ntype, use the `List interface types` endpoint or check the **Ontology Manager**.\n",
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
                      {
                        "name": "struct",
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
                            "name": "fields",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "QueryStructField",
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
                                "name": "QueryStructField",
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
                                    "name": "name",
                                    "description": "The name of a field in a `Struct`.\n",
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
                                    "name": "fieldType",
                                    "description": "A union of all the types supported by Ontology Query parameters or outputs.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "date": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "interfaceObject": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "struct": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "string": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "range": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "integer": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "threeDimensionalAggregation": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "float": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "long": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "principal": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "unsupported": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "attachment": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "array": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "objectSet": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "twoDimensionalAggregation": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "typeReference": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "vector": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "group": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "timestamp": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "set": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "void": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "entrySet": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "double": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "union": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "geoshape": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "boolean": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "marking": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "mediaReference": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "null": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "binary": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "interfaceObjectSet": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "user": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "object": {
                                            "type": "objectType",
                                            "objectType": {}
                                          }
                                        }
                                      }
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
                      },
                      {
                        "name": "string",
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
                      },
                      {
                        "name": "range",
                        "description": "A range represented as an object with optional `startValue` (inclusive) and `endValue` (exclusive)\nfields. Each bound has the type specified by `subType`. An absent bound is unbounded.\n",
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
                            "name": "subType",
                            "description": "A union of all the types supported by query aggregation ranges.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "date": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "double": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "integer": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "timestamp": {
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
                                "name": "date",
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
                              },
                              {
                                "name": "double",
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
                              },
                              {
                                "name": "integer",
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
                              },
                              {
                                "name": "timestamp",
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
                      {
                        "name": "integer",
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
                      },
                      {
                        "name": "threeDimensionalAggregation",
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
                            "name": "keyType",
                            "description": "A union of all the types supported by query aggregation keys.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "date": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "boolean": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "string": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "double": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "range": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "integer": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "timestamp": {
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
                                "name": "date",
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
                              },
                              {
                                "name": "boolean",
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
                              },
                              {
                                "name": "string",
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
                              },
                              {
                                "name": "double",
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
                              },
                              {
                                "name": "range",
                                "description": "A range represented as an object with optional `startValue` (inclusive) and `endValue` (exclusive)\nfields. Each bound has the type specified by `subType`. An absent bound is unbounded.\n",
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
                                    "name": "subType",
                                    "description": "A union of all the types supported by query aggregation ranges.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "date": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "double": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "integer": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "timestamp": {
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
                                        "name": "date",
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
                                      },
                                      {
                                        "name": "double",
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
                                      },
                                      {
                                        "name": "integer",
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
                                      },
                                      {
                                        "name": "timestamp",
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
                              {
                                "name": "integer",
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
                              },
                              {
                                "name": "timestamp",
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
                          },
                          {
                            "name": "valueType",
                            "description": null,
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
                                "name": "keyType",
                                "description": "A union of all the types supported by query aggregation keys.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "date": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "boolean": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "string": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "double": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "range": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "integer": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "timestamp": {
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
                                    "name": "date",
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
                                  },
                                  {
                                    "name": "boolean",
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
                                  },
                                  {
                                    "name": "string",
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
                                  },
                                  {
                                    "name": "double",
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
                                  },
                                  {
                                    "name": "range",
                                    "description": "A range represented as an object with optional `startValue` (inclusive) and `endValue` (exclusive)\nfields. Each bound has the type specified by `subType`. An absent bound is unbounded.\n",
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
                                        "name": "subType",
                                        "description": "A union of all the types supported by query aggregation ranges.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "date": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "double": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "integer": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "timestamp": {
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
                                            "name": "date",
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
                                          },
                                          {
                                            "name": "double",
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
                                          },
                                          {
                                            "name": "integer",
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
                                          },
                                          {
                                            "name": "timestamp",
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
                                  {
                                    "name": "integer",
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
                                  },
                                  {
                                    "name": "timestamp",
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
                              },
                              {
                                "name": "valueType",
                                "description": "A union of all the types supported by query aggregation keys.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "date": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "double": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "timestamp": {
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
                                    "name": "date",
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
                                  },
                                  {
                                    "name": "double",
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
                                  },
                                  {
                                    "name": "timestamp",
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
                          }
                        ]
                      },
                      {
                        "name": "float",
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
                      },
                      {
                        "name": "long",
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
                      },
                      {
                        "name": "principal",
                        "description": "A user or group represented as an object with `type` and `id` fields.\nThe `type` is `user` or `group`, and `id` is the corresponding identifier string.\nFor example, `{\"type\": \"user\", \"id\": \"00000000-0000-0000-0000-000000000001\"}`.\n",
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
                        "name": "unsupported",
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
                            "name": "unsupportedType",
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
                            "name": "params",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "mapType",
                              "mapType": {
                                "mapKeyAlias": "UnsupportedTypeParamKey",
                                "mapKeyType": {
                                  "type": "stringType",
                                  "stringType": {}
                                },
                                "mapValueAlias": "UnsupportedTypeParamValue",
                                "mapValueType": {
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
                                "name": "UnsupportedTypeParamKey",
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
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "UnsupportedTypeParamValue",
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
                      {
                        "name": "attachment",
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
                      },
                      {
                        "name": "array",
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
                            "name": "subType",
                            "description": "A union of all the types supported by Ontology Query parameters or outputs.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "date": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "interfaceObject": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "struct": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "string": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "range": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "integer": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "threeDimensionalAggregation": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "float": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "long": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "principal": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "unsupported": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "attachment": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "array": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "objectSet": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "twoDimensionalAggregation": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "typeReference": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "vector": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "group": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "timestamp": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "set": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "void": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "entrySet": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "double": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "union": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "geoshape": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "boolean": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "marking": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "mediaReference": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "null": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "binary": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "interfaceObjectSet": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "user": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "object": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "objectSet",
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
                            "name": "objectApiName",
                            "description": "The name of the object type in the API in camelCase format. To find the API name for your Object Type, use the\n`List object types` endpoint or check the **Ontology Manager**.\n",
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
                            "name": "objectTypeApiName",
                            "description": "The name of the object type in the API in camelCase format. To find the API name for your Object Type, use the\n`List object types` endpoint or check the **Ontology Manager**.\n",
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
                      {
                        "name": "twoDimensionalAggregation",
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
                            "name": "keyType",
                            "description": "A union of all the types supported by query aggregation keys.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "date": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "boolean": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "string": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "double": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "range": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "integer": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "timestamp": {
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
                                "name": "date",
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
                              },
                              {
                                "name": "boolean",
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
                              },
                              {
                                "name": "string",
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
                              },
                              {
                                "name": "double",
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
                              },
                              {
                                "name": "range",
                                "description": "A range represented as an object with optional `startValue` (inclusive) and `endValue` (exclusive)\nfields. Each bound has the type specified by `subType`. An absent bound is unbounded.\n",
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
                                    "name": "subType",
                                    "description": "A union of all the types supported by query aggregation ranges.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "date": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "double": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "integer": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "timestamp": {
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
                                        "name": "date",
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
                                      },
                                      {
                                        "name": "double",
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
                                      },
                                      {
                                        "name": "integer",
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
                                      },
                                      {
                                        "name": "timestamp",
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
                              {
                                "name": "integer",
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
                              },
                              {
                                "name": "timestamp",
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
                          },
                          {
                            "name": "valueType",
                            "description": "A union of all the types supported by query aggregation keys.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "date": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "double": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "timestamp": {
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
                                "name": "date",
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
                              },
                              {
                                "name": "double",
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
                              },
                              {
                                "name": "timestamp",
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
                      {
                        "name": "typeReference",
                        "description": "A reference to a type that is defined in the `typeReferences` map of the enclosing Query.\nThis enables support for recursive type definitions where a type may reference itself.\n",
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
                            "name": "typeId",
                            "description": "The unique identifier of a type reference. This identifier is used to look up the\ntype definition in the `typeReferences` map of the enclosing Query.\n",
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
                        "name": "vector",
                        "description": "A fixed-size vector represented as a JSON array of numbers in query inputs and outputs.",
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
                            "name": "dimension",
                            "description": "The required number of elements in the vector.",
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
                            "name": "elementType",
                            "description": "The type of each element of a query vector.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "double": {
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
                                "name": "double",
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
                      {
                        "name": "group",
                        "description": "A group identifier represented as a string.",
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
                        "name": "timestamp",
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
                      },
                      {
                        "name": "set",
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
                            "name": "subType",
                            "description": "A union of all the types supported by Ontology Query parameters or outputs.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "date": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "interfaceObject": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "struct": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "string": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "range": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "integer": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "threeDimensionalAggregation": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "float": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "long": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "principal": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "unsupported": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "attachment": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "array": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "objectSet": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "twoDimensionalAggregation": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "typeReference": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "vector": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "group": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "timestamp": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "set": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "void": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "entrySet": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "double": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "union": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "geoshape": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "boolean": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "marking": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "mediaReference": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "null": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "binary": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "interfaceObjectSet": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "user": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "object": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "void",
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
                      },
                      {
                        "name": "entrySet",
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
                            "name": "keyType",
                            "description": "A union of all the types supported by Ontology Query parameters or outputs.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "date": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "interfaceObject": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "struct": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "string": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "range": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "integer": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "threeDimensionalAggregation": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "float": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "long": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "principal": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "unsupported": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "attachment": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "array": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "objectSet": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "twoDimensionalAggregation": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "typeReference": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "vector": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "group": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "timestamp": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "set": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "void": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "entrySet": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "double": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "union": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "geoshape": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "boolean": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "marking": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "mediaReference": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "null": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "binary": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "interfaceObjectSet": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "user": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "object": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "",
                            "children": []
                          },
                          {
                            "name": "valueType",
                            "description": "A union of all the types supported by Ontology Query parameters or outputs.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "date": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "interfaceObject": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "struct": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "string": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "range": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "integer": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "threeDimensionalAggregation": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "float": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "long": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "principal": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "unsupported": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "attachment": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "array": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "objectSet": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "twoDimensionalAggregation": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "typeReference": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "vector": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "group": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "timestamp": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "set": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "void": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "entrySet": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "double": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "union": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "geoshape": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "boolean": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "marking": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "mediaReference": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "null": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "binary": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "interfaceObjectSet": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "user": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "object": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "double",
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
                      },
                      {
                        "name": "union",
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
                            "name": "unionTypes",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "QueryDataType",
                                "listItemType": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "date": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "interfaceObject": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "struct": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "string": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "range": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "integer": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "threeDimensionalAggregation": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "float": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "long": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "principal": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "unsupported": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "attachment": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "array": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "objectSet": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "twoDimensionalAggregation": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "typeReference": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "vector": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "group": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "timestamp": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "set": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "void": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "entrySet": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "double": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "union": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "geoshape": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "boolean": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "marking": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "mediaReference": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "null": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "binary": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "interfaceObjectSet": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "user": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "object": {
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
                                "name": "QueryDataType",
                                "description": "A union of all the types supported by Ontology Query parameters or outputs.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "date": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "interfaceObject": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "struct": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "string": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "range": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "integer": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "threeDimensionalAggregation": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "float": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "long": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "principal": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "unsupported": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "attachment": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "array": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "objectSet": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "twoDimensionalAggregation": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "typeReference": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "vector": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "group": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "timestamp": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "set": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "void": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "entrySet": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "double": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "union": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "geoshape": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "boolean": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "marking": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "mediaReference": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "null": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "binary": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "interfaceObjectSet": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "user": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "object": {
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
                        "name": "geoshape",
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
                      },
                      {
                        "name": "boolean",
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
                      },
                      {
                        "name": "marking",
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
                            "name": "markingType",
                            "description": "The kind of marking applied by a marking property type.\n- `CBAC`: Classification-based access control markings.\n- `MANDATORY`: Standard non-classification markings. Example - Organizations.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "CBAC",
                                  "MANDATORY"
                                ]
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
                        "name": "mediaReference",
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
                      },
                      {
                        "name": "null",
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
                      },
                      {
                        "name": "binary",
                        "description": "Binary data represented as a base64-encoded string.",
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
                        "name": "interfaceObjectSet",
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
                            "name": "interfaceTypeApiName",
                            "description": "The name of the interface type in the API in UpperCamelCase format. To find the API name for your interface\ntype, use the `List interface types` endpoint or check the **Ontology Manager**.\n",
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
                        "name": "user",
                        "description": "A user identifier represented as a string.",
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
                        "name": "object",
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
                            "name": "objectApiName",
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
      "example": "{\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\",\"data\":[{\"apiName\":\"promote-employee\",\"description\":\"Update an employee's title and compensation\",\"parameters\":{\"employeeId\":{\"dataType\":{\"type\":\"integer\"}},\"newTitle\":{\"dataType\":{\"type\":\"string\"}},\"newCompensation\":{\"dataType\":{\"type\":\"double\"}}},\"rid\":\"ri.ontology.main.action-type.7ed72754-7491-428a-bb18-4d7296eb2167\"},{\"apiName\":\"move-office\",\"description\":\"Update an office's physical location\",\"parameters\":{\"officeId\":{\"dataType\":{\"type\":\"string\"}},\"newAddress\":{\"description\":\"The office's new physical address (not necessarily shipping address)\",\"dataType\":{\"type\":\"string\"}},\"newCapacity\":{\"description\":\"The maximum seated-at-desk capacity of the new office (maximum fire-safe capacity may be higher)\",\"dataType\":{\"type\":\"integer\"}}},\"rid\":\"ri.ontology.main.action-type.9f84017d-cf17-4fa8-84c3-8e01e5d594f2\"}]}"
    },
    "errorResponses": []
  }
}
```
