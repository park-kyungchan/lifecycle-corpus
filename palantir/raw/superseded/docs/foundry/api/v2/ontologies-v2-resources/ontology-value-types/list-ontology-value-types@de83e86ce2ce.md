---
title: "List Ontology Value Types"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/ontology-value-types/list-ontology-value-types/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Ontology Value Types

`GET /api/v2/ontologies/{ontology}/valueTypes`

Operation: `v2.listOntologyValueTypes`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Lists the latest versions of the value types for the given Ontology.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listOntologyValueTypes",
    "path": "/api/v2/ontologies/{ontology}/valueTypes",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nLists the latest versions of the value types for the given Ontology.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.\n",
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
    "request": null,
    "response": {
      "body": {
        "name": "ListOntologyValueTypesResponse",
        "description": "Success response.",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"apiName\":\"validNorthAmericanCountries\",\"description\":\"Options for valid countries in North America\",\"displayName\":\"Valid North American Countries\",\"status\":\"ACTIVE\",\"fieldType\":\"string\",\"rid\":\"ri.type-registry.main.value-type.f5ee06ef-6dfd-4d91-a01e-91bd457c719d\",\"constraints\":[{\"type\":\"enum\",\"enum\":{\"options\":[\"USA\",\"Mexico\",\"Canada\"]}}]},{\"apiName\":\"countyCode\",\"description\":\"A three letter code for a US County.\",\"displayName\":\"County Code\",\"status\":\"ACTIVE\",\"fieldType\":\"string\",\"rid\":\"ri.type-registry.main.value-type.f5ee06ef-6dfd-4d91-a01e-91bd457c8232\",\"constraints\":[{\"type\":\"length\",\"length\":{\"minimumLength\":3,\"maximumLength\":3}}]}]}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "OntologyValueType",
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
                "name": "OntologyValueType",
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
                    "name": "status",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "ACTIVE",
                          "DEPRECATED"
                        ]
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": []
                  },
                  {
                    "name": "fieldType",
                    "description": null,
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
                          "optional": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "integer": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "union": {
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
                          "reference": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "boolean": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "array": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "binary": {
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
                        "children": [
                          {
                            "name": "fields",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "ValueTypeStructField",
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
                                "name": "ValueTypeStructField",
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
                                    "required": false,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "fieldType",
                                    "description": null,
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
                                          "optional": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "integer": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "union": {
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
                                          "reference": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "boolean": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "array": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "binary": {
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
                                          }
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
                        "name": "optional",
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
                            "name": "wrappedType",
                            "description": null,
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
                                  "optional": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "integer": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "union": {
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
                                  "reference": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "boolean": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "array": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "binary": {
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
                                  }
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
                            "name": "memberTypes",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "ValueTypeFieldType",
                                "listItemType": {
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
                                      "optional": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "integer": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "union": {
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
                                      "reference": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "boolean": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "array": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "binary": {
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
                                "name": "ValueTypeFieldType",
                                "description": null,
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
                                      "optional": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "integer": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "union": {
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
                                      "reference": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "boolean": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "array": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "binary": {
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
                        "name": "reference",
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
                            "description": null,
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
                                  "optional": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "integer": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "union": {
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
                                  "reference": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "boolean": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "array": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "binary": {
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
                                  }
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
                        "children": []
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
                            "description": null,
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
                                  "optional": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "integer": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "union": {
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
                                  "reference": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "boolean": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "array": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "binary": {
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
                                  }
                                }
                              }
                            },
                            "required": false,
                            "format": null,
                            "example": "",
                            "children": []
                          },
                          {
                            "name": "valueType",
                            "description": null,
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
                                  "optional": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "integer": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "union": {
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
                                  "reference": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "boolean": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "array": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "binary": {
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
                                  }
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
                    "name": "version",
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
                    "name": "constraints",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "ValueTypeConstraint",
                        "listItemType": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "struct": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "regex": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "unsupported": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "array": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "length": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "range": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "rid": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "uuid": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "enum": {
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
                        "name": "ValueTypeConstraint",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "struct": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "regex": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "unsupported": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "array": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "length": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "range": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "rid": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "uuid": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "enum": {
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
                                "name": "properties",
                                "description": "A map of the properties of the struct type to the value type applied to that property.",
                                "generalDescription": null,
                                "type": {
                                  "type": "mapType",
                                  "mapType": {
                                    "mapKeyAlias": "PropertyApiName",
                                    "mapKeyType": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "mapValueAlias": "ValueTypeApiName",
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
                                    "name": "PropertyApiName",
                                    "description": "The name of the property in the API. To find the API name for your property, use the `Get object type`\nendpoint or check the **Ontology Manager**.\n",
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
                                    "name": "ValueTypeApiName",
                                    "description": "The name of the value type in the API in camelCase format.",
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
                            "name": "regex",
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
                                "name": "pattern",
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
                                "name": "partialMatch",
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
                                "name": "minimumSize",
                                "description": null,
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
                                "name": "maximumSize",
                                "description": null,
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
                                "name": "uniqueValues",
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
                                "name": "valueConstraint",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "struct": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "regex": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "unsupported": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "array": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "length": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "range": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "rid": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "uuid": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "enum": {
                                        "type": "objectType",
                                        "objectType": {}
                                      }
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
                            "name": "length",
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
                                "name": "minimumLength",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "numberType",
                                  "numberType": {}
                                },
                                "required": false,
                                "format": {
                                  "type": "doubleFormat",
                                  "doubleFormat": {}
                                },
                                "example": "",
                                "children": []
                              },
                              {
                                "name": "maximumLength",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "numberType",
                                  "numberType": {}
                                },
                                "required": false,
                                "format": {
                                  "type": "doubleFormat",
                                  "doubleFormat": {}
                                },
                                "example": "",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "range",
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
                                "name": "minimumValue",
                                "description": "Represents the value of a property in the following format.\n\n| Type                                                                                                                      | JSON encoding                                               | Example                                                                                            |\n|---------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|----------------------------------------------------------------------------------------------------|\n| Array                                                                                                                     | array                                                       | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                    |\n| [Attachment](/docs/foundry/api/v2/ontologies-v2-resources/attachment-properties/attachment-property-basics/)              | JSON encoded `AttachmentProperty` object                    | `{\"rid\":\"ri.blobster.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"}`                       |\n| Boolean                                                                                                                   | boolean                                                     | `true`                                                                                             |\n| Byte                                                                                                                      | number                                                      | `31`                                                                                               |\n| CipherText                                                                                                                | string                                                      | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"`                                                                                                                                                                                        |        \n| Date                                                                                                                      | ISO 8601 extended local date string                         | `\"2021-05-01\"`                                                                                     |\n| Decimal                                                                                                                   | string                                                      | `\"2.718281828\"`                                                                                    |\n| Double                                                                                                                    | number                                                      | `3.14159265`                                                                                       |\n| Float                                                                                                                     | number                                                      | `3.14159265`                                                                                       |\n| GeoPoint                                                                                                                  | geojson                                                     | `{\"type\":\"Point\",\"coordinates\":[102.0,0.5]}`                                                       |\n| GeoShape                                                                                                                  | geojson                                                     | `{\"type\":\"LineString\",\"coordinates\":[[102.0,0.0],[103.0,1.0],[104.0,0.0],[105.0,1.0]]}`            |\n| Integer                                                                                                                   | number                                                      | `238940`                                                                                           |\n| Long                                                                                                                      | string                                                      | `\"58319870951433\"`                                                                                 |\n| [MediaReference](/docs/foundry/api/v2/ontologies-v2-resources/media-reference-properties/media-reference-property-basics/)| JSON encoded `MediaReference` object                        | `{\"mimeType\":\"application/pdf\",\"reference\":{\"type\":\"mediaSetViewItem\",\"mediaSetViewItem\":{\"mediaSetRid\":\"ri.mio.main.media-set.4153d42f-ca4b-4e42-8ca5-8e6aa7edb642\",\"mediaSetViewRid\":\"ri.mio.main.view.82a798ad-d637-4595-acc6-987bcf16629b\",\"mediaItemRid\":\"ri.mio.main.media-item.001ec98b-1620-4814-9e17-8e9c4e536225\"}}}`                       |\n| Secured Property Value                                                                                                    | JSON encoded `SecuredPropertyValue` object                  | `{\"value\": 10, \"propertySecurityIndex\" : 5}`                                                       |\n| Short                                                                                                                     | number                                                      | `8739`                                                                                             |\n| String                                                                                                                    | string                                                      | `\"Call me Ishmael\"`                                                                                |\n| Struct                                                                                                                    | JSON object of struct field API name -> value               | {\"firstName\": \"Alex\", \"lastName\": \"Karp\"}                                                          |\n| Timestamp                                                                                                                 | ISO 8601 extended offset date-time string in UTC zone       | `\"2021-01-04T05:00:00Z\"`                                                                           |\n| [Timeseries](/docs/foundry/api/v2/ontologies-v2-resources/time-series-properties/time-series-property-basics/)            | JSON encoded `TimeseriesProperty` object or seriesId string | `{\"seriesId\": \"wellPressureSeriesId\", \"syncRid\": ri.time-series-catalog.main.sync.04f5ac1f-91bf-44f9-a51f-4f34e06e42df\"}` or `{\"templateRid\": \"ri.codex-emu.main.template.367cac64-e53b-4653-b111-f61856a63df9\", \"templateVersion\": \"0.0.0\"}` or `\"wellPressureSeriesId\"`|                                                                           |\n| Vector                                                                                                                    | array                                                       | `[0.1, 0.3, 0.02, 0.05 , 0.8, 0.4]`                                                                |\n\nNote that for backwards compatibility, the Boolean, Byte, Double, Float, Integer, and Short types can also be encoded as JSON strings.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "anyType",
                                  "anyType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": "",
                                "children": []
                              },
                              {
                                "name": "maximumValue",
                                "description": "Represents the value of a property in the following format.\n\n| Type                                                                                                                      | JSON encoding                                               | Example                                                                                            |\n|---------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|----------------------------------------------------------------------------------------------------|\n| Array                                                                                                                     | array                                                       | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                    |\n| [Attachment](/docs/foundry/api/v2/ontologies-v2-resources/attachment-properties/attachment-property-basics/)              | JSON encoded `AttachmentProperty` object                    | `{\"rid\":\"ri.blobster.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"}`                       |\n| Boolean                                                                                                                   | boolean                                                     | `true`                                                                                             |\n| Byte                                                                                                                      | number                                                      | `31`                                                                                               |\n| CipherText                                                                                                                | string                                                      | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"`                                                                                                                                                                                        |        \n| Date                                                                                                                      | ISO 8601 extended local date string                         | `\"2021-05-01\"`                                                                                     |\n| Decimal                                                                                                                   | string                                                      | `\"2.718281828\"`                                                                                    |\n| Double                                                                                                                    | number                                                      | `3.14159265`                                                                                       |\n| Float                                                                                                                     | number                                                      | `3.14159265`                                                                                       |\n| GeoPoint                                                                                                                  | geojson                                                     | `{\"type\":\"Point\",\"coordinates\":[102.0,0.5]}`                                                       |\n| GeoShape                                                                                                                  | geojson                                                     | `{\"type\":\"LineString\",\"coordinates\":[[102.0,0.0],[103.0,1.0],[104.0,0.0],[105.0,1.0]]}`            |\n| Integer                                                                                                                   | number                                                      | `238940`                                                                                           |\n| Long                                                                                                                      | string                                                      | `\"58319870951433\"`                                                                                 |\n| [MediaReference](/docs/foundry/api/v2/ontologies-v2-resources/media-reference-properties/media-reference-property-basics/)| JSON encoded `MediaReference` object                        | `{\"mimeType\":\"application/pdf\",\"reference\":{\"type\":\"mediaSetViewItem\",\"mediaSetViewItem\":{\"mediaSetRid\":\"ri.mio.main.media-set.4153d42f-ca4b-4e42-8ca5-8e6aa7edb642\",\"mediaSetViewRid\":\"ri.mio.main.view.82a798ad-d637-4595-acc6-987bcf16629b\",\"mediaItemRid\":\"ri.mio.main.media-item.001ec98b-1620-4814-9e17-8e9c4e536225\"}}}`                       |\n| Secured Property Value                                                                                                    | JSON encoded `SecuredPropertyValue` object                  | `{\"value\": 10, \"propertySecurityIndex\" : 5}`                                                       |\n| Short                                                                                                                     | number                                                      | `8739`                                                                                             |\n| String                                                                                                                    | string                                                      | `\"Call me Ishmael\"`                                                                                |\n| Struct                                                                                                                    | JSON object of struct field API name -> value               | {\"firstName\": \"Alex\", \"lastName\": \"Karp\"}                                                          |\n| Timestamp                                                                                                                 | ISO 8601 extended offset date-time string in UTC zone       | `\"2021-01-04T05:00:00Z\"`                                                                           |\n| [Timeseries](/docs/foundry/api/v2/ontologies-v2-resources/time-series-properties/time-series-property-basics/)            | JSON encoded `TimeseriesProperty` object or seriesId string | `{\"seriesId\": \"wellPressureSeriesId\", \"syncRid\": ri.time-series-catalog.main.sync.04f5ac1f-91bf-44f9-a51f-4f34e06e42df\"}` or `{\"templateRid\": \"ri.codex-emu.main.template.367cac64-e53b-4653-b111-f61856a63df9\", \"templateVersion\": \"0.0.0\"}` or `\"wellPressureSeriesId\"`|                                                                           |\n| Vector                                                                                                                    | array                                                       | `[0.1, 0.3, 0.02, 0.05 , 0.8, 0.4]`                                                                |\n\nNote that for backwards compatibility, the Boolean, Byte, Double, Float, Integer, and Short types can also be encoded as JSON strings.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "anyType",
                                  "anyType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": "",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "rid",
                            "description": "The string must be a valid RID (Resource Identifier).",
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
                            "name": "uuid",
                            "description": "The string must be a valid UUID (Universally Unique Identifier).",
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
                            "name": "enum",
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
                                "name": "options",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "PropertyValue",
                                    "listItemType": {
                                      "type": "anyType",
                                      "anyType": {}
                                    }
                                  }
                                },
                                "required": false,
                                "format": null,
                                "example": "",
                                "children": [
                                  {
                                    "name": "PropertyValue",
                                    "description": "Represents the value of a property in the following format.\n\n| Type                                                                                                                      | JSON encoding                                               | Example                                                                                            |\n|---------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|----------------------------------------------------------------------------------------------------|\n| Array                                                                                                                     | array                                                       | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                    |\n| [Attachment](/docs/foundry/api/v2/ontologies-v2-resources/attachment-properties/attachment-property-basics/)              | JSON encoded `AttachmentProperty` object                    | `{\"rid\":\"ri.blobster.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"}`                       |\n| Boolean                                                                                                                   | boolean                                                     | `true`                                                                                             |\n| Byte                                                                                                                      | number                                                      | `31`                                                                                               |\n| CipherText                                                                                                                | string                                                      | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"`                                                                                                                                                                                        |        \n| Date                                                                                                                      | ISO 8601 extended local date string                         | `\"2021-05-01\"`                                                                                     |\n| Decimal                                                                                                                   | string                                                      | `\"2.718281828\"`                                                                                    |\n| Double                                                                                                                    | number                                                      | `3.14159265`                                                                                       |\n| Float                                                                                                                     | number                                                      | `3.14159265`                                                                                       |\n| GeoPoint                                                                                                                  | geojson                                                     | `{\"type\":\"Point\",\"coordinates\":[102.0,0.5]}`                                                       |\n| GeoShape                                                                                                                  | geojson                                                     | `{\"type\":\"LineString\",\"coordinates\":[[102.0,0.0],[103.0,1.0],[104.0,0.0],[105.0,1.0]]}`            |\n| Integer                                                                                                                   | number                                                      | `238940`                                                                                           |\n| Long                                                                                                                      | string                                                      | `\"58319870951433\"`                                                                                 |\n| [MediaReference](/docs/foundry/api/v2/ontologies-v2-resources/media-reference-properties/media-reference-property-basics/)| JSON encoded `MediaReference` object                        | `{\"mimeType\":\"application/pdf\",\"reference\":{\"type\":\"mediaSetViewItem\",\"mediaSetViewItem\":{\"mediaSetRid\":\"ri.mio.main.media-set.4153d42f-ca4b-4e42-8ca5-8e6aa7edb642\",\"mediaSetViewRid\":\"ri.mio.main.view.82a798ad-d637-4595-acc6-987bcf16629b\",\"mediaItemRid\":\"ri.mio.main.media-item.001ec98b-1620-4814-9e17-8e9c4e536225\"}}}`                       |\n| Secured Property Value                                                                                                    | JSON encoded `SecuredPropertyValue` object                  | `{\"value\": 10, \"propertySecurityIndex\" : 5}`                                                       |\n| Short                                                                                                                     | number                                                      | `8739`                                                                                             |\n| String                                                                                                                    | string                                                      | `\"Call me Ishmael\"`                                                                                |\n| Struct                                                                                                                    | JSON object of struct field API name -> value               | {\"firstName\": \"Alex\", \"lastName\": \"Karp\"}                                                          |\n| Timestamp                                                                                                                 | ISO 8601 extended offset date-time string in UTC zone       | `\"2021-01-04T05:00:00Z\"`                                                                           |\n| [Timeseries](/docs/foundry/api/v2/ontologies-v2-resources/time-series-properties/time-series-property-basics/)            | JSON encoded `TimeseriesProperty` object or seriesId string | `{\"seriesId\": \"wellPressureSeriesId\", \"syncRid\": ri.time-series-catalog.main.sync.04f5ac1f-91bf-44f9-a51f-4f34e06e42df\"}` or `{\"templateRid\": \"ri.codex-emu.main.template.367cac64-e53b-4653-b111-f61856a63df9\", \"templateVersion\": \"0.0.0\"}` or `\"wellPressureSeriesId\"`|                                                                           |\n| Vector                                                                                                                    | array                                                       | `[0.1, 0.3, 0.02, 0.05 , 0.8, 0.4]`                                                                |\n\nNote that for backwards compatibility, the Boolean, Byte, Double, Float, Integer, and Short types can also be encoded as JSON strings.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "anyType",
                                      "anyType": {}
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
          }
        ]
      },
      "example": "{\"data\":[{\"apiName\":\"validNorthAmericanCountries\",\"description\":\"Options for valid countries in North America\",\"displayName\":\"Valid North American Countries\",\"status\":\"ACTIVE\",\"fieldType\":\"string\",\"rid\":\"ri.type-registry.main.value-type.f5ee06ef-6dfd-4d91-a01e-91bd457c719d\",\"constraints\":[{\"type\":\"enum\",\"enum\":{\"options\":[\"USA\",\"Mexico\",\"Canada\"]}}]},{\"apiName\":\"countyCode\",\"description\":\"A three letter code for a US County.\",\"displayName\":\"County Code\",\"status\":\"ACTIVE\",\"fieldType\":\"string\",\"rid\":\"ri.type-registry.main.value-type.f5ee06ef-6dfd-4d91-a01e-91bd457c8232\",\"constraints\":[{\"type\":\"length\",\"length\":{\"minimumLength\":3,\"maximumLength\":3}}]}]}"
    },
    "errorResponses": []
  }
}
```
