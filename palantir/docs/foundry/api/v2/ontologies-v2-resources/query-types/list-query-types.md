---
title: "List Query Types"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/query-types/list-query-types/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Query Types

`GET /api/v2/ontologies/{ontology}/queryTypes`

Operation: `v2.listQueryTypesV2`

Lists the query types for the given Ontology.

Each query type is returned at its latest version. The latest version is the one that was most recently
published, which may be a pre-release version.

Each page may be smaller than the requested page size. However, it is guaranteed that if there are more
results available, at least one result will be present in the response.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listQueryTypesV2",
    "path": "/api/v2/ontologies/{ontology}/queryTypes",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Lists the query types for the given Ontology.\n\nEach query type is returned at its latest version. The latest version is the one that was most recently\npublished, which may be a pre-release version.\n\nEach page may be smaller than the requested page size. However, it is guaranteed that if there are more\nresults available, at least one result will be present in the response.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.\n",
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
        "description": "The Foundry branch to list queries from. If not specified, the default branch will be used.\nBranches are an experimental feature and not all workflows are supported.\n",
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
        "description": "The desired size of the page to be returned. Defaults to 100.\nSee [page sizes](/docs/foundry/api/general/overview/paging/#page-sizes) for details.\n",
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
        "name": "ListQueryTypesResponseV2",
        "description": "Success response.",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\",\"data\":[{\"apiName\":\"getEmployeesInCity\",\"displayName\":\"Get Employees in City\",\"description\":\"Gets all employees in a given city\",\"parameters\":{\"city\":{\"dataType\":{\"type\":\"string\"},\"description\":\"The city to search for employees in\",\"required\":true}},\"output\":{\"dataType\":{\"type\":\"array\",\"required\":true,\"subType\":{\"type\":\"object\",\"objectApiName\":\"Employee\"}},\"required\":true},\"rid\":\"ri.function-registry.main.function.f05481407-1d67-4120-83b4-e3fed5305a29b\",\"version\":\"1.1.3-rc1\"},{\"apiName\":\"getAverageTenureOfEmployees\",\"displayName\":\"Get Average Tenure\",\"description\":\"Gets the average tenure of all employees\",\"parameters\":{\"employees\":{\"dataType\":{\"type\":\"string\"},\"description\":\"An object set of the employees to calculate the average tenure of\",\"required\":true},\"useMedian\":{\"dataType\":{\"type\":\"boolean\"},\"description\":\"An optional flag to use the median instead of the mean, defaults to false\",\"required\":false}},\"output\":{\"dataType\":{\"type\":\"double\"},\"required\":true},\"rid\":\"ri.function-registry.main.function.9549c29d3-e92f-64a1-beeb-af817819a400\",\"version\":\"2.1.1\"}]}",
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
                "listItemAlias": "QueryTypeV2",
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
                "name": "QueryTypeV2",
                "description": "Represents a query type in the Ontology.",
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
                    "description": "The name of the Query in the API.\n",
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
                        "mapValueAlias": "QueryParameterV2",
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
                        "name": "QueryParameterV2",
                        "description": "Details about a parameter of a query.",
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
                  },
                  {
                    "name": "output",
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
                  },
                  {
                    "name": "rid",
                    "description": "The unique resource identifier of a Function, useful for interacting with other Foundry APIs.\n",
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
                    "name": "version",
                    "description": "The version of the given Function, written `<major>.<minor>.<patch>-<tag>`, where `-<tag>` is optional.\nExamples: `1.2.3`, `1.2.3-rc1`.\n",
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
                    "name": "typeReferences",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "mapType",
                      "mapType": {
                        "mapKeyAlias": "TypeReferenceIdentifier",
                        "mapKeyType": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "mapValueAlias": "QueryDataType",
                        "mapValueType": {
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
                        "name": "TypeReferenceIdentifier",
                        "description": "The unique identifier of a type reference. This identifier is used to look up the\ntype definition in the `typeReferences` map of the enclosing Query.\n",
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
          }
        ]
      },
      "example": "{\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\",\"data\":[{\"apiName\":\"getEmployeesInCity\",\"displayName\":\"Get Employees in City\",\"description\":\"Gets all employees in a given city\",\"parameters\":{\"city\":{\"dataType\":{\"type\":\"string\"},\"description\":\"The city to search for employees in\",\"required\":true}},\"output\":{\"dataType\":{\"type\":\"array\",\"required\":true,\"subType\":{\"type\":\"object\",\"objectApiName\":\"Employee\"}},\"required\":true},\"rid\":\"ri.function-registry.main.function.f05481407-1d67-4120-83b4-e3fed5305a29b\",\"version\":\"1.1.3-rc1\"},{\"apiName\":\"getAverageTenureOfEmployees\",\"displayName\":\"Get Average Tenure\",\"description\":\"Gets the average tenure of all employees\",\"parameters\":{\"employees\":{\"dataType\":{\"type\":\"string\"},\"description\":\"An object set of the employees to calculate the average tenure of\",\"required\":true},\"useMedian\":{\"dataType\":{\"type\":\"boolean\"},\"description\":\"An optional flag to use the median instead of the mean, defaults to false\",\"required\":false}},\"output\":{\"dataType\":{\"type\":\"double\"},\"required\":true},\"rid\":\"ri.function-registry.main.function.9549c29d3-e92f-64a1-beeb-af817819a400\",\"version\":\"2.1.1\"}]}"
    },
    "errorResponses": []
  }
}
```
