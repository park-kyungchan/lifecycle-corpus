---
title: "Get Interface Type"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/ontology-interfaces/get-interface-type/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Interface Type

`GET /api/v2/ontologies/{ontology}/interfaceTypes/{interfaceType}`

Operation: `v2.getInterfaceType`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Gets a specific interface type with the given API name.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getInterfaceType",
    "path": "/api/v2/ontologies/{ontology}/interfaceTypes/{interfaceType}",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nGets a specific interface type with the given API name.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.\n",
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
      },
      {
        "name": "interfaceType",
        "description": "The API name of the interface type. To find the API name, use the **List interface types** endpoint or\ncheck the **Ontology Manager**.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "Employee",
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
      },
      {
        "name": "branch",
        "description": "The Foundry branch to load the interface type definition from. If not specified, the default branch will be used.\nBranches are an experimental feature and not all workflows are supported.\n",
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
        "name": "sdkPackageRid",
        "description": "The package rid of the generated SDK.\n",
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
        "name": "sdkVersion",
        "description": "The version of the generated SDK.\n",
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
        "name": "InterfaceType",
        "description": "Success response.",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"apiName\":\"Athlete\",\"displayName\":\"Athlete\",\"description\":\"Good at sportsball\",\"properties\":{\"name\":{\"rid\":\"com.palantir.property.d1abdbfe-0ce2-4fff-b0af-af21002c314b\",\"apiName\":\"name\",\"displayName\":\"Name\",\"dataType\":\"string\"}},\"extendsInterfaces\":[\"Human\"],\"rid\":\"ri.ontology.main.interface.bea1af8c-7d5c-4ec9-b845-8eeed6d77482\"}",
        "children": [
          {
            "name": "rid",
            "description": "The unique resource identifier of an interface, useful for interacting with other Foundry APIs.",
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
            "name": "apiName",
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
            "description": "The description of the interface.",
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
            "name": "properties",
            "description": "A map from a shared property type API name to the corresponding shared property type. The map describes the \nset of properties the interface has. A shared property type must be unique across all of the properties.\nThis field only includes properties on the interface that are backed by shared property types.\n",
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "SharedPropertyTypeApiName",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "InterfaceSharedPropertyType",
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
                "name": "SharedPropertyTypeApiName",
                "description": "The name of the shared property type in the API in lowerCamelCase format. To find the API name for your\nshared property type, use the `List shared property types` endpoint or check the **Ontology Manager**.\n",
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
                "name": "InterfaceSharedPropertyType",
                "description": "A shared property type with an additional field to indicate whether the property must be included on every\nobject type that implements the interface, or whether it is optional.\n",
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
                    "description": "The unique resource identifier of an shared property type, useful for interacting with other Foundry APIs.\n",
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
                    "name": "apiName",
                    "description": "The name of the shared property type in the API in lowerCamelCase format. To find the API name for your\nshared property type, use the `List shared property types` endpoint or check the **Ontology Manager**.\n",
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
                    "description": "A short text that describes the SharedPropertyType.",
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
                    "description": "A union of all the types supported by Ontology Object properties.\n",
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
                          "geopoint": {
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
                          "float": {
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
                          "attachment": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "mediaReference": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "timeseries": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "array": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "short": {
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
                            "name": "structFieldTypes",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "StructFieldType",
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
                                "name": "StructFieldType",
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
                                    "description": "The name of a struct field in the Ontology.",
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
                                    "description": "The unique resource identifier of a struct field, useful for interacting with other Foundry APIs.",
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
                                    "name": "dataType",
                                    "description": "A union of all the types supported by Ontology Object properties.\n",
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
                                          "geopoint": {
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
                                          "float": {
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
                                          "attachment": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "mediaReference": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "timeseries": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "array": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "short": {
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
                                  }
                                ]
                              }
                            ]
                          },
                          {
                            "name": "mainValue",
                            "description": null,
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
                                "name": "mainValueType",
                                "description": "A union of all the types supported by Ontology Object properties.\n",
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
                                      "geopoint": {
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
                                      "float": {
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
                                      "attachment": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "mediaReference": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "timeseries": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "array": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "short": {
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
                              },
                              {
                                "name": "fields",
                                "description": "The fields which comprise the main value of the struct.",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "StructFieldApiName",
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
                                    "name": "StructFieldApiName",
                                    "description": "The name of a struct field in the Ontology.",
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
                        "name": "geopoint",
                        "description": null,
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
                        "name": "timeseries",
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
                            "description": "A union of the types supported by time series properties.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "string": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "double": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "numericOrNonNumeric": {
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
                                "name": "numericOrNonNumeric",
                                "description": "The time series property can either contain either numeric or non-numeric data. This enables mixed sensor types\nwhere some sensor time series are numeric and others are categorical. A boolean property reference can be used\nto determine if the series is numeric or non-numeric. Without this property, the series type can be either\nnumeric or non-numeric and must be inferred from the result of a time series query.\n",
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
                                    "name": "isNonNumericPropertyTypeId",
                                    "description": "The boolean property type ID specifying whether the series is numeric or non-numeric. If the value is true,\nthe series is non-numeric.\n",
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
                            "description": "A union of all the types supported by Ontology Object properties.\n",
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
                                  "geopoint": {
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
                                  "float": {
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
                                  "attachment": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "mediaReference": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "timeseries": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "array": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "short": {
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
                          },
                          {
                            "name": "reducers",
                            "description": "If non-empty, this property can be reduced to a single value of the subtype. The reducers are applied in\norder to determine a winning value. The array can be loaded as a reduced value or as the full array in an\nobject set.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "OntologyObjectArrayTypeReducer",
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
                                "name": "OntologyObjectArrayTypeReducer",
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
                                    "name": "direction",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "ASCENDING_NULLS_LAST",
                                          "DESCENDING_NULLS_LAST"
                                        ]
                                      }
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "field",
                                    "description": "The name of a struct field in the Ontology.",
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
                    "name": "valueTypeApiName",
                    "description": "The name of the value type in the API in camelCase format.",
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
                    "name": "valueFormatting",
                    "description": "This feature is experimental and may change in a future release.\nComprehensive formatting configuration for displaying property values in user interfaces. \nSupports different value types including numbers, dates, timestamps, booleans, and known Foundry types.\n\nEach formatter type provides specific options tailored to that data type:\n- Numbers: Support for percentages, currencies, units, scaling, and custom formatting\n- Dates/Timestamps: Localized and custom formatting patterns\n- Booleans: Custom true/false display text\n- Known types: Special formatting for Foundry-specific identifiers\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "date": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "number": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "boolean": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "knownType": {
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
                    "children": [
                      {
                        "name": "date",
                        "description": "Formatting configuration for date property values.",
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
                            "name": "format",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "stringFormat": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "localizedFormat": {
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
                                "name": "stringFormat",
                                "description": "A strictly specified date format pattern.",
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
                                    "description": "A valid format string composed of date/time patterns.",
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
                                "name": "localizedFormat",
                                "description": "Predefined localized formatting options.",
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
                                    "name": "format",
                                    "description": "Localized date/time format types.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "DATE_FORMAT_RELATIVE_TO_NOW",
                                          "DATE_FORMAT_DATE",
                                          "DATE_FORMAT_YEAR_AND_MONTH",
                                          "DATE_FORMAT_DATE_TIME",
                                          "DATE_FORMAT_DATE_TIME_SHORT",
                                          "DATE_FORMAT_TIME",
                                          "DATE_FORMAT_ISO_INSTANT"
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
                        "name": "number",
                        "description": "Wrapper for numeric formatting options.",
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
                            "name": "numberType",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "standard": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "duration": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "fixedValues": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "affix": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "scale": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "currency": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "standardUnit": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "customUnit": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "ratio": {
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
                                "name": "standard",
                                "description": "Standard number formatting with configurable options.\nThis provides basic number formatting without any special units, scaling, or transformations.\n",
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
                                    "name": "baseFormatOptions",
                                    "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                        "name": "useGrouping",
                                        "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                        "name": "convertNegativeToParenthesis",
                                        "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                        "name": "minimumIntegerDigits",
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
                                        "name": "minimumFractionDigits",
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
                                        "name": "maximumFractionDigits",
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
                                        "name": "minimumSignificantDigits",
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
                                        "name": "maximumSignificantDigits",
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
                                        "name": "notation",
                                        "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "STANDARD",
                                              "SCIENTIFIC",
                                              "ENGINEERING",
                                              "COMPACT"
                                            ]
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "roundingMode",
                                        "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "CEIL",
                                              "FLOOR",
                                              "ROUND_CLOSEST"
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
                                "name": "duration",
                                "description": "Format numeric values representing time durations.\n- Human readable: 3661 seconds displays as \"1h 1m 1s\"\n- Timecode: 3661 seconds displays as \"01:01:01\"\n",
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
                                    "name": "formatStyle",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "humanReadable": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "timecode": {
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
                                        "name": "humanReadable",
                                        "description": "Formats the duration as a human-readable written string.",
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
                                            "name": "showFullUnits",
                                            "description": "Whether to show full or abbreviated time units.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "booleanType",
                                              "booleanType": {}
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": "",
                                            "children": []
                                          }
                                        ]
                                      },
                                      {
                                        "name": "timecode",
                                        "description": "Formats the duration in a timecode format.",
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
                                    "name": "precision",
                                    "description": "Specifies the maximum precision to apply when formatting a duration.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "DAYS",
                                          "HOURS",
                                          "MINUTES",
                                          "SECONDS",
                                          "AUTO"
                                        ]
                                      }
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "baseValue",
                                    "description": "Specifies the unit of the input duration value.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "SECONDS",
                                          "MILLISECONDS"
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
                                "name": "fixedValues",
                                "description": "Map integer values to custom human-readable strings.\nExample: {1: \"First\", 2: \"Second\", 3: \"Third\"} would display 2 as \"Second\".\n",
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
                                    "name": "values",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "mapType",
                                      "mapType": {
                                        "mapKeyAlias": "FixedValuesMapKey",
                                        "mapKeyType": {
                                          "type": "integerType",
                                          "integerType": {}
                                        },
                                        "mapValueAlias": "string",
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
                                        "name": "FixedValuesMapKey",
                                        "description": "Integer key for fixed value mapping.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "integerType",
                                          "integerType": {}
                                        },
                                        "required": true,
                                        "format": {
                                          "type": "stringFormat",
                                          "stringFormat": {}
                                        },
                                        "example": null,
                                        "children": []
                                      }
                                    ]
                                  }
                                ]
                              },
                              {
                                "name": "affix",
                                "description": "Attach arbitrary text before and/or after the formatted number.\nExample: prefix \"USD \" and postfix \" total\" displays as \"USD 1,234.56 total\"\n",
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
                                    "name": "baseFormatOptions",
                                    "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                        "name": "useGrouping",
                                        "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                        "name": "convertNegativeToParenthesis",
                                        "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                        "name": "minimumIntegerDigits",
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
                                        "name": "minimumFractionDigits",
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
                                        "name": "maximumFractionDigits",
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
                                        "name": "minimumSignificantDigits",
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
                                        "name": "maximumSignificantDigits",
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
                                        "name": "notation",
                                        "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "STANDARD",
                                              "SCIENTIFIC",
                                              "ENGINEERING",
                                              "COMPACT"
                                            ]
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "roundingMode",
                                        "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "CEIL",
                                              "FLOOR",
                                              "ROUND_CLOSEST"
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
                                    "name": "affix",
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
                                        "name": "prefix",
                                        "description": null,
                                        "generalDescription": null,
                                        "type": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "constant": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "propertyType": {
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
                                            "name": "constant",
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
                                            "name": "propertyType",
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
                                                "name": "propertyApiName",
                                                "description": "The API name of the PropertyType",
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
                                        "name": "postfix",
                                        "description": null,
                                        "generalDescription": null,
                                        "type": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "constant": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "propertyType": {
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
                                            "name": "constant",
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
                                            "name": "propertyType",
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
                                                "name": "propertyApiName",
                                                "description": "The API name of the PropertyType",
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
                                "name": "scale",
                                "description": "Scale the numeric value by dividing by the specified factor and append an appropriate suffix.\n- THOUSANDS: 1500 displays as \"1.5K\"\n- MILLIONS: 2500000 displays as \"2.5M\"\n- BILLIONS: 3200000000 displays as \"3.2B\"\n",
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
                                    "name": "scaleType",
                                    "description": "Scale factor options for large numbers:\n- THOUSANDS: Divide by 1,000 and add \"K\" suffix\n- MILLIONS: Divide by 1,000,000 and add \"M\" suffix\n- BILLIONS: Divide by 1,000,000,000 and add \"B\" suffix\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "THOUSANDS",
                                          "MILLIONS",
                                          "BILLIONS"
                                        ]
                                      }
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "baseFormatOptions",
                                    "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                        "name": "useGrouping",
                                        "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                        "name": "convertNegativeToParenthesis",
                                        "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                        "name": "minimumIntegerDigits",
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
                                        "name": "minimumFractionDigits",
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
                                        "name": "maximumFractionDigits",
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
                                        "name": "minimumSignificantDigits",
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
                                        "name": "maximumSignificantDigits",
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
                                        "name": "notation",
                                        "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "STANDARD",
                                              "SCIENTIFIC",
                                              "ENGINEERING",
                                              "COMPACT"
                                            ]
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "roundingMode",
                                        "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "CEIL",
                                              "FLOOR",
                                              "ROUND_CLOSEST"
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
                                "name": "currency",
                                "description": "Format numbers as currency values with proper symbols and styling.\nExample: 1234.56 with currency \"USD\" displays as \"USD 1,234.56\" (standard) or \"USD 1.2K\" (compact)\n",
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
                                    "name": "baseFormatOptions",
                                    "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                        "name": "useGrouping",
                                        "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                        "name": "convertNegativeToParenthesis",
                                        "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                        "name": "minimumIntegerDigits",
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
                                        "name": "minimumFractionDigits",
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
                                        "name": "maximumFractionDigits",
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
                                        "name": "minimumSignificantDigits",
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
                                        "name": "maximumSignificantDigits",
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
                                        "name": "notation",
                                        "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "STANDARD",
                                              "SCIENTIFIC",
                                              "ENGINEERING",
                                              "COMPACT"
                                            ]
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "roundingMode",
                                        "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "CEIL",
                                              "FLOOR",
                                              "ROUND_CLOSEST"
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
                                    "name": "style",
                                    "description": "Currency rendering style options:\n- STANDARD: Full currency formatting (e.g., \"USD 1,234.56\")\n- COMPACT: Abbreviated currency formatting (e.g., \"USD 1.2K\")\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "STANDARD",
                                          "COMPACT"
                                        ]
                                      }
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "currencyCode",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "constant": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyType": {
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
                                        "name": "constant",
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
                                        "name": "propertyType",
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
                                            "name": "propertyApiName",
                                            "description": "The API name of the PropertyType",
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
                                "name": "standardUnit",
                                "description": "Format numbers with standard units supported by Intl.NumberFormat.\nExamples: \"meter\", \"kilogram\", \"celsius\", \"percent\"\nInput: 25 with unit \"celsius\" displays as \"25 degrees C\"\n",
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
                                    "name": "baseFormatOptions",
                                    "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                        "name": "useGrouping",
                                        "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                        "name": "convertNegativeToParenthesis",
                                        "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                        "name": "minimumIntegerDigits",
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
                                        "name": "minimumFractionDigits",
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
                                        "name": "maximumFractionDigits",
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
                                        "name": "minimumSignificantDigits",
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
                                        "name": "maximumSignificantDigits",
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
                                        "name": "notation",
                                        "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "STANDARD",
                                              "SCIENTIFIC",
                                              "ENGINEERING",
                                              "COMPACT"
                                            ]
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "roundingMode",
                                        "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "CEIL",
                                              "FLOOR",
                                              "ROUND_CLOSEST"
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
                                    "name": "unit",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "constant": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyType": {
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
                                        "name": "constant",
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
                                        "name": "propertyType",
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
                                            "name": "propertyApiName",
                                            "description": "The API name of the PropertyType",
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
                                "name": "customUnit",
                                "description": "Format numbers with custom units not supported by standard formatting.\nUse this for domain-specific units like \"requests/sec\", \"widgets\", etc.\nExample: 1500 with unit \"widgets\" displays as \"1,500 widgets\"\n",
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
                                    "name": "baseFormatOptions",
                                    "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                        "name": "useGrouping",
                                        "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                        "name": "convertNegativeToParenthesis",
                                        "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                        "name": "minimumIntegerDigits",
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
                                        "name": "minimumFractionDigits",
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
                                        "name": "maximumFractionDigits",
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
                                        "name": "minimumSignificantDigits",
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
                                        "name": "maximumSignificantDigits",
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
                                        "name": "notation",
                                        "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "STANDARD",
                                              "SCIENTIFIC",
                                              "ENGINEERING",
                                              "COMPACT"
                                            ]
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "roundingMode",
                                        "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "CEIL",
                                              "FLOOR",
                                              "ROUND_CLOSEST"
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
                                    "name": "unit",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "constant": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyType": {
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
                                        "name": "constant",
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
                                        "name": "propertyType",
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
                                            "name": "propertyApiName",
                                            "description": "The API name of the PropertyType",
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
                                "name": "ratio",
                                "description": "Display the value as a ratio with different scaling factors and suffixes:\n- PERCENTAGE: Multiply by 100 and add \"%\" suffix (0.15 → \"15%\")\n- PER_MILLE: Multiply by 1000 and add \"‰\" suffix (0.015 → \"15‰\")\n- BASIS_POINTS: Multiply by 10000 and add \"bps\" suffix (0.0015 → \"15bps\")\n",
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
                                    "name": "ratioType",
                                    "description": "Ratio format options for displaying proportional values:\n- PERCENTAGE: Multiply by 100 and add \"%\" suffix\n- PER_MILLE: Multiply by 1000 and add \"‰\" suffix\n- BASIS_POINTS: Multiply by 10000 and add \"bps\" suffix\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "PERCENTAGE",
                                          "PER_MILLE",
                                          "BASIS_POINTS"
                                        ]
                                      }
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "baseFormatOptions",
                                    "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                        "name": "useGrouping",
                                        "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                        "name": "convertNegativeToParenthesis",
                                        "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                        "name": "minimumIntegerDigits",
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
                                        "name": "minimumFractionDigits",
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
                                        "name": "maximumFractionDigits",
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
                                        "name": "minimumSignificantDigits",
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
                                        "name": "maximumSignificantDigits",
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
                                        "name": "notation",
                                        "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "STANDARD",
                                              "SCIENTIFIC",
                                              "ENGINEERING",
                                              "COMPACT"
                                            ]
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "roundingMode",
                                        "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "CEIL",
                                              "FLOOR",
                                              "ROUND_CLOSEST"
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
                              }
                            ]
                          }
                        ]
                      },
                      {
                        "name": "boolean",
                        "description": "Formatting configuration for boolean property values.",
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
                            "name": "valueIfTrue",
                            "description": "Value to display if this boolean is true",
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
                            "name": "valueIfFalse",
                            "description": "Value to display if this boolean is false",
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
                        "name": "knownType",
                        "description": "Formatting configuration for known Foundry types.",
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
                            "name": "knownType",
                            "description": "Known Foundry types for specialized formatting:\n- userOrGroupRid: Format as user or group\n- resourceRid: Format as resource \n- artifactGid: Format as artifact\n",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "USER_OR_GROUP_ID",
                                  "RESOURCE_RID",
                                  "ARTIFACT_GID"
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
                        "name": "timestamp",
                        "description": "Formatting configuration for timestamp property values.",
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
                            "name": "format",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "stringFormat": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "localizedFormat": {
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
                                "name": "stringFormat",
                                "description": "A strictly specified date format pattern.",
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
                                    "description": "A valid format string composed of date/time patterns.",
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
                                "name": "localizedFormat",
                                "description": "Predefined localized formatting options.",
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
                                    "name": "format",
                                    "description": "Localized date/time format types.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "DATE_FORMAT_RELATIVE_TO_NOW",
                                          "DATE_FORMAT_DATE",
                                          "DATE_FORMAT_YEAR_AND_MONTH",
                                          "DATE_FORMAT_DATE_TIME",
                                          "DATE_FORMAT_DATE_TIME_SHORT",
                                          "DATE_FORMAT_TIME",
                                          "DATE_FORMAT_ISO_INSTANT"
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
                            "name": "displayTimezone",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "static": {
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
                            "example": "",
                            "children": [
                              {
                                "name": "static",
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
                                    "name": "zoneId",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "constant": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyType": {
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
                                        "name": "constant",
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
                                        "name": "propertyType",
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
                                            "name": "propertyApiName",
                                            "description": "The API name of the PropertyType",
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
                                "name": "user",
                                "description": "The user's local timezone.",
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
                    "name": "required",
                    "description": "Whether each implementing object type must declare an implementation for this property.\n",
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
                  }
                ]
              }
            ]
          },
          {
            "name": "allProperties",
            "description": "A map from a shared property type API name to the corresponding shared property type. The map describes the \nset of properties the interface has, including properties from all directly and indirectly extended \ninterfaces.\nThis field only includes properties on the interface that are backed by shared property types.\n",
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "SharedPropertyTypeApiName",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "InterfaceSharedPropertyType",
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
                "name": "SharedPropertyTypeApiName",
                "description": "The name of the shared property type in the API in lowerCamelCase format. To find the API name for your\nshared property type, use the `List shared property types` endpoint or check the **Ontology Manager**.\n",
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
                "name": "InterfaceSharedPropertyType",
                "description": "A shared property type with an additional field to indicate whether the property must be included on every\nobject type that implements the interface, or whether it is optional.\n",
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
                    "description": "The unique resource identifier of an shared property type, useful for interacting with other Foundry APIs.\n",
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
                    "name": "apiName",
                    "description": "The name of the shared property type in the API in lowerCamelCase format. To find the API name for your\nshared property type, use the `List shared property types` endpoint or check the **Ontology Manager**.\n",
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
                    "description": "A short text that describes the SharedPropertyType.",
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
                    "description": "A union of all the types supported by Ontology Object properties.\n",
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
                          "geopoint": {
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
                          "float": {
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
                          "attachment": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "mediaReference": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "timeseries": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "array": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "short": {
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
                            "name": "structFieldTypes",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "StructFieldType",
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
                                "name": "StructFieldType",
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
                                    "description": "The name of a struct field in the Ontology.",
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
                                    "description": "The unique resource identifier of a struct field, useful for interacting with other Foundry APIs.",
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
                                    "name": "dataType",
                                    "description": "A union of all the types supported by Ontology Object properties.\n",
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
                                          "geopoint": {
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
                                          "float": {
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
                                          "attachment": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "mediaReference": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "timeseries": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "array": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "short": {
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
                                  }
                                ]
                              }
                            ]
                          },
                          {
                            "name": "mainValue",
                            "description": null,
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
                                "name": "mainValueType",
                                "description": "A union of all the types supported by Ontology Object properties.\n",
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
                                      "geopoint": {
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
                                      "float": {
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
                                      "attachment": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "mediaReference": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "timeseries": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "array": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "short": {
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
                              },
                              {
                                "name": "fields",
                                "description": "The fields which comprise the main value of the struct.",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "StructFieldApiName",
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
                                    "name": "StructFieldApiName",
                                    "description": "The name of a struct field in the Ontology.",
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
                        "name": "geopoint",
                        "description": null,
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
                        "name": "timeseries",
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
                            "description": "A union of the types supported by time series properties.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "string": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "double": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "numericOrNonNumeric": {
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
                                "name": "numericOrNonNumeric",
                                "description": "The time series property can either contain either numeric or non-numeric data. This enables mixed sensor types\nwhere some sensor time series are numeric and others are categorical. A boolean property reference can be used\nto determine if the series is numeric or non-numeric. Without this property, the series type can be either\nnumeric or non-numeric and must be inferred from the result of a time series query.\n",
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
                                    "name": "isNonNumericPropertyTypeId",
                                    "description": "The boolean property type ID specifying whether the series is numeric or non-numeric. If the value is true,\nthe series is non-numeric.\n",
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
                            "description": "A union of all the types supported by Ontology Object properties.\n",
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
                                  "geopoint": {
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
                                  "float": {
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
                                  "attachment": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "mediaReference": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "timeseries": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "array": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "short": {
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
                          },
                          {
                            "name": "reducers",
                            "description": "If non-empty, this property can be reduced to a single value of the subtype. The reducers are applied in\norder to determine a winning value. The array can be loaded as a reduced value or as the full array in an\nobject set.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "OntologyObjectArrayTypeReducer",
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
                                "name": "OntologyObjectArrayTypeReducer",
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
                                    "name": "direction",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "ASCENDING_NULLS_LAST",
                                          "DESCENDING_NULLS_LAST"
                                        ]
                                      }
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "field",
                                    "description": "The name of a struct field in the Ontology.",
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
                    "name": "valueTypeApiName",
                    "description": "The name of the value type in the API in camelCase format.",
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
                    "name": "valueFormatting",
                    "description": "This feature is experimental and may change in a future release.\nComprehensive formatting configuration for displaying property values in user interfaces. \nSupports different value types including numbers, dates, timestamps, booleans, and known Foundry types.\n\nEach formatter type provides specific options tailored to that data type:\n- Numbers: Support for percentages, currencies, units, scaling, and custom formatting\n- Dates/Timestamps: Localized and custom formatting patterns\n- Booleans: Custom true/false display text\n- Known types: Special formatting for Foundry-specific identifiers\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "date": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "number": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "boolean": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "knownType": {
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
                    "children": [
                      {
                        "name": "date",
                        "description": "Formatting configuration for date property values.",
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
                            "name": "format",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "stringFormat": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "localizedFormat": {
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
                                "name": "stringFormat",
                                "description": "A strictly specified date format pattern.",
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
                                    "description": "A valid format string composed of date/time patterns.",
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
                                "name": "localizedFormat",
                                "description": "Predefined localized formatting options.",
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
                                    "name": "format",
                                    "description": "Localized date/time format types.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "DATE_FORMAT_RELATIVE_TO_NOW",
                                          "DATE_FORMAT_DATE",
                                          "DATE_FORMAT_YEAR_AND_MONTH",
                                          "DATE_FORMAT_DATE_TIME",
                                          "DATE_FORMAT_DATE_TIME_SHORT",
                                          "DATE_FORMAT_TIME",
                                          "DATE_FORMAT_ISO_INSTANT"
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
                        "name": "number",
                        "description": "Wrapper for numeric formatting options.",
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
                            "name": "numberType",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "standard": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "duration": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "fixedValues": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "affix": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "scale": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "currency": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "standardUnit": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "customUnit": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "ratio": {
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
                                "name": "standard",
                                "description": "Standard number formatting with configurable options.\nThis provides basic number formatting without any special units, scaling, or transformations.\n",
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
                                    "name": "baseFormatOptions",
                                    "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                        "name": "useGrouping",
                                        "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                        "name": "convertNegativeToParenthesis",
                                        "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                        "name": "minimumIntegerDigits",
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
                                        "name": "minimumFractionDigits",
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
                                        "name": "maximumFractionDigits",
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
                                        "name": "minimumSignificantDigits",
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
                                        "name": "maximumSignificantDigits",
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
                                        "name": "notation",
                                        "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "STANDARD",
                                              "SCIENTIFIC",
                                              "ENGINEERING",
                                              "COMPACT"
                                            ]
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "roundingMode",
                                        "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "CEIL",
                                              "FLOOR",
                                              "ROUND_CLOSEST"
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
                                "name": "duration",
                                "description": "Format numeric values representing time durations.\n- Human readable: 3661 seconds displays as \"1h 1m 1s\"\n- Timecode: 3661 seconds displays as \"01:01:01\"\n",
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
                                    "name": "formatStyle",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "humanReadable": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "timecode": {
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
                                        "name": "humanReadable",
                                        "description": "Formats the duration as a human-readable written string.",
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
                                            "name": "showFullUnits",
                                            "description": "Whether to show full or abbreviated time units.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "booleanType",
                                              "booleanType": {}
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": "",
                                            "children": []
                                          }
                                        ]
                                      },
                                      {
                                        "name": "timecode",
                                        "description": "Formats the duration in a timecode format.",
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
                                    "name": "precision",
                                    "description": "Specifies the maximum precision to apply when formatting a duration.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "DAYS",
                                          "HOURS",
                                          "MINUTES",
                                          "SECONDS",
                                          "AUTO"
                                        ]
                                      }
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "baseValue",
                                    "description": "Specifies the unit of the input duration value.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "SECONDS",
                                          "MILLISECONDS"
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
                                "name": "fixedValues",
                                "description": "Map integer values to custom human-readable strings.\nExample: {1: \"First\", 2: \"Second\", 3: \"Third\"} would display 2 as \"Second\".\n",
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
                                    "name": "values",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "mapType",
                                      "mapType": {
                                        "mapKeyAlias": "FixedValuesMapKey",
                                        "mapKeyType": {
                                          "type": "integerType",
                                          "integerType": {}
                                        },
                                        "mapValueAlias": "string",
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
                                        "name": "FixedValuesMapKey",
                                        "description": "Integer key for fixed value mapping.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "integerType",
                                          "integerType": {}
                                        },
                                        "required": true,
                                        "format": {
                                          "type": "stringFormat",
                                          "stringFormat": {}
                                        },
                                        "example": null,
                                        "children": []
                                      }
                                    ]
                                  }
                                ]
                              },
                              {
                                "name": "affix",
                                "description": "Attach arbitrary text before and/or after the formatted number.\nExample: prefix \"USD \" and postfix \" total\" displays as \"USD 1,234.56 total\"\n",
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
                                    "name": "baseFormatOptions",
                                    "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                        "name": "useGrouping",
                                        "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                        "name": "convertNegativeToParenthesis",
                                        "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                        "name": "minimumIntegerDigits",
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
                                        "name": "minimumFractionDigits",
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
                                        "name": "maximumFractionDigits",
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
                                        "name": "minimumSignificantDigits",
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
                                        "name": "maximumSignificantDigits",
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
                                        "name": "notation",
                                        "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "STANDARD",
                                              "SCIENTIFIC",
                                              "ENGINEERING",
                                              "COMPACT"
                                            ]
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "roundingMode",
                                        "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "CEIL",
                                              "FLOOR",
                                              "ROUND_CLOSEST"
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
                                    "name": "affix",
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
                                        "name": "prefix",
                                        "description": null,
                                        "generalDescription": null,
                                        "type": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "constant": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "propertyType": {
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
                                            "name": "constant",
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
                                            "name": "propertyType",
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
                                                "name": "propertyApiName",
                                                "description": "The API name of the PropertyType",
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
                                        "name": "postfix",
                                        "description": null,
                                        "generalDescription": null,
                                        "type": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "constant": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "propertyType": {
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
                                            "name": "constant",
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
                                            "name": "propertyType",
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
                                                "name": "propertyApiName",
                                                "description": "The API name of the PropertyType",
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
                                "name": "scale",
                                "description": "Scale the numeric value by dividing by the specified factor and append an appropriate suffix.\n- THOUSANDS: 1500 displays as \"1.5K\"\n- MILLIONS: 2500000 displays as \"2.5M\"\n- BILLIONS: 3200000000 displays as \"3.2B\"\n",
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
                                    "name": "scaleType",
                                    "description": "Scale factor options for large numbers:\n- THOUSANDS: Divide by 1,000 and add \"K\" suffix\n- MILLIONS: Divide by 1,000,000 and add \"M\" suffix\n- BILLIONS: Divide by 1,000,000,000 and add \"B\" suffix\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "THOUSANDS",
                                          "MILLIONS",
                                          "BILLIONS"
                                        ]
                                      }
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "baseFormatOptions",
                                    "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                        "name": "useGrouping",
                                        "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                        "name": "convertNegativeToParenthesis",
                                        "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                        "name": "minimumIntegerDigits",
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
                                        "name": "minimumFractionDigits",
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
                                        "name": "maximumFractionDigits",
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
                                        "name": "minimumSignificantDigits",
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
                                        "name": "maximumSignificantDigits",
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
                                        "name": "notation",
                                        "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "STANDARD",
                                              "SCIENTIFIC",
                                              "ENGINEERING",
                                              "COMPACT"
                                            ]
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "roundingMode",
                                        "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "CEIL",
                                              "FLOOR",
                                              "ROUND_CLOSEST"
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
                                "name": "currency",
                                "description": "Format numbers as currency values with proper symbols and styling.\nExample: 1234.56 with currency \"USD\" displays as \"USD 1,234.56\" (standard) or \"USD 1.2K\" (compact)\n",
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
                                    "name": "baseFormatOptions",
                                    "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                        "name": "useGrouping",
                                        "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                        "name": "convertNegativeToParenthesis",
                                        "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                        "name": "minimumIntegerDigits",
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
                                        "name": "minimumFractionDigits",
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
                                        "name": "maximumFractionDigits",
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
                                        "name": "minimumSignificantDigits",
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
                                        "name": "maximumSignificantDigits",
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
                                        "name": "notation",
                                        "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "STANDARD",
                                              "SCIENTIFIC",
                                              "ENGINEERING",
                                              "COMPACT"
                                            ]
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "roundingMode",
                                        "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "CEIL",
                                              "FLOOR",
                                              "ROUND_CLOSEST"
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
                                    "name": "style",
                                    "description": "Currency rendering style options:\n- STANDARD: Full currency formatting (e.g., \"USD 1,234.56\")\n- COMPACT: Abbreviated currency formatting (e.g., \"USD 1.2K\")\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "STANDARD",
                                          "COMPACT"
                                        ]
                                      }
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "currencyCode",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "constant": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyType": {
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
                                        "name": "constant",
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
                                        "name": "propertyType",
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
                                            "name": "propertyApiName",
                                            "description": "The API name of the PropertyType",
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
                                "name": "standardUnit",
                                "description": "Format numbers with standard units supported by Intl.NumberFormat.\nExamples: \"meter\", \"kilogram\", \"celsius\", \"percent\"\nInput: 25 with unit \"celsius\" displays as \"25 degrees C\"\n",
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
                                    "name": "baseFormatOptions",
                                    "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                        "name": "useGrouping",
                                        "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                        "name": "convertNegativeToParenthesis",
                                        "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                        "name": "minimumIntegerDigits",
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
                                        "name": "minimumFractionDigits",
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
                                        "name": "maximumFractionDigits",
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
                                        "name": "minimumSignificantDigits",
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
                                        "name": "maximumSignificantDigits",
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
                                        "name": "notation",
                                        "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "STANDARD",
                                              "SCIENTIFIC",
                                              "ENGINEERING",
                                              "COMPACT"
                                            ]
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "roundingMode",
                                        "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "CEIL",
                                              "FLOOR",
                                              "ROUND_CLOSEST"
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
                                    "name": "unit",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "constant": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyType": {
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
                                        "name": "constant",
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
                                        "name": "propertyType",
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
                                            "name": "propertyApiName",
                                            "description": "The API name of the PropertyType",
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
                                "name": "customUnit",
                                "description": "Format numbers with custom units not supported by standard formatting.\nUse this for domain-specific units like \"requests/sec\", \"widgets\", etc.\nExample: 1500 with unit \"widgets\" displays as \"1,500 widgets\"\n",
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
                                    "name": "baseFormatOptions",
                                    "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                        "name": "useGrouping",
                                        "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                        "name": "convertNegativeToParenthesis",
                                        "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                        "name": "minimumIntegerDigits",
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
                                        "name": "minimumFractionDigits",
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
                                        "name": "maximumFractionDigits",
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
                                        "name": "minimumSignificantDigits",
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
                                        "name": "maximumSignificantDigits",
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
                                        "name": "notation",
                                        "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "STANDARD",
                                              "SCIENTIFIC",
                                              "ENGINEERING",
                                              "COMPACT"
                                            ]
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "roundingMode",
                                        "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "CEIL",
                                              "FLOOR",
                                              "ROUND_CLOSEST"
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
                                    "name": "unit",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "constant": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyType": {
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
                                        "name": "constant",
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
                                        "name": "propertyType",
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
                                            "name": "propertyApiName",
                                            "description": "The API name of the PropertyType",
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
                                "name": "ratio",
                                "description": "Display the value as a ratio with different scaling factors and suffixes:\n- PERCENTAGE: Multiply by 100 and add \"%\" suffix (0.15 → \"15%\")\n- PER_MILLE: Multiply by 1000 and add \"‰\" suffix (0.015 → \"15‰\")\n- BASIS_POINTS: Multiply by 10000 and add \"bps\" suffix (0.0015 → \"15bps\")\n",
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
                                    "name": "ratioType",
                                    "description": "Ratio format options for displaying proportional values:\n- PERCENTAGE: Multiply by 100 and add \"%\" suffix\n- PER_MILLE: Multiply by 1000 and add \"‰\" suffix\n- BASIS_POINTS: Multiply by 10000 and add \"bps\" suffix\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "PERCENTAGE",
                                          "PER_MILLE",
                                          "BASIS_POINTS"
                                        ]
                                      }
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "baseFormatOptions",
                                    "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                        "name": "useGrouping",
                                        "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                        "name": "convertNegativeToParenthesis",
                                        "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                        "name": "minimumIntegerDigits",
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
                                        "name": "minimumFractionDigits",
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
                                        "name": "maximumFractionDigits",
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
                                        "name": "minimumSignificantDigits",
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
                                        "name": "maximumSignificantDigits",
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
                                        "name": "notation",
                                        "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "STANDARD",
                                              "SCIENTIFIC",
                                              "ENGINEERING",
                                              "COMPACT"
                                            ]
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "roundingMode",
                                        "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "CEIL",
                                              "FLOOR",
                                              "ROUND_CLOSEST"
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
                              }
                            ]
                          }
                        ]
                      },
                      {
                        "name": "boolean",
                        "description": "Formatting configuration for boolean property values.",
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
                            "name": "valueIfTrue",
                            "description": "Value to display if this boolean is true",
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
                            "name": "valueIfFalse",
                            "description": "Value to display if this boolean is false",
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
                        "name": "knownType",
                        "description": "Formatting configuration for known Foundry types.",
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
                            "name": "knownType",
                            "description": "Known Foundry types for specialized formatting:\n- userOrGroupRid: Format as user or group\n- resourceRid: Format as resource \n- artifactGid: Format as artifact\n",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "USER_OR_GROUP_ID",
                                  "RESOURCE_RID",
                                  "ARTIFACT_GID"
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
                        "name": "timestamp",
                        "description": "Formatting configuration for timestamp property values.",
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
                            "name": "format",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "stringFormat": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "localizedFormat": {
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
                                "name": "stringFormat",
                                "description": "A strictly specified date format pattern.",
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
                                    "description": "A valid format string composed of date/time patterns.",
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
                                "name": "localizedFormat",
                                "description": "Predefined localized formatting options.",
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
                                    "name": "format",
                                    "description": "Localized date/time format types.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "DATE_FORMAT_RELATIVE_TO_NOW",
                                          "DATE_FORMAT_DATE",
                                          "DATE_FORMAT_YEAR_AND_MONTH",
                                          "DATE_FORMAT_DATE_TIME",
                                          "DATE_FORMAT_DATE_TIME_SHORT",
                                          "DATE_FORMAT_TIME",
                                          "DATE_FORMAT_ISO_INSTANT"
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
                            "name": "displayTimezone",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "static": {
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
                            "example": "",
                            "children": [
                              {
                                "name": "static",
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
                                    "name": "zoneId",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "constant": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyType": {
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
                                        "name": "constant",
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
                                        "name": "propertyType",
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
                                            "name": "propertyApiName",
                                            "description": "The API name of the PropertyType",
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
                                "name": "user",
                                "description": "The user's local timezone.",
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
                    "name": "required",
                    "description": "Whether each implementing object type must declare an implementation for this property.\n",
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
                  }
                ]
              }
            ]
          },
          {
            "name": "propertiesV2",
            "description": "A map from a interface property type API name to the corresponding interface property type. The map\ndescribes the set of properties the interface has. An interface property can either be backed by a shared\nproperty or it can be defined directly on the interface.\n",
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "InterfacePropertyApiName",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "InterfacePropertyType",
                "mapValueType": {
                  "type": "unionType",
                  "unionType": {
                    "subTypes": {
                      "interfaceDefinedPropertyType": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "interfaceSharedPropertyType": {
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
                "name": "InterfacePropertyApiName",
                "description": "The name of the interface property type in the API in lowerCamelCase format. To find the API name for your\ninterface property type, use the `List interface types` endpoint and check the `allPropertiesV2` field or check\nthe **Ontology Manager**.\n",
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
                "name": "InterfacePropertyType",
                "description": "The definition of an interface property type on an interface. An interface property can either be backed by a\nshared property type or defined on the interface directly.\n",
                "generalDescription": null,
                "type": {
                  "type": "unionType",
                  "unionType": {
                    "subTypes": {
                      "interfaceDefinedPropertyType": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "interfaceSharedPropertyType": {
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
                    "name": "interfaceDefinedPropertyType",
                    "description": "An interface property type with an additional field to indicate constraints that need to be satisfied by\nimplementing object property types.\n",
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
                        "description": "The unique resource identifier of an interface property type, useful for interacting with other Foundry APIs.\n",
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
                        "name": "apiName",
                        "description": "The name of the interface property type in the API in lowerCamelCase format. To find the API name for your\ninterface property type, use the `List interface types` endpoint and check the `allPropertiesV2` field or check\nthe **Ontology Manager**.\n",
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
                        "description": "The description of the interface property type.",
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
                        "description": "A union of all the types supported by Ontology Object properties.\n",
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
                              "geopoint": {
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
                              "float": {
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
                              "attachment": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "mediaReference": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "timeseries": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "array": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "short": {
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
                                "name": "structFieldTypes",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "StructFieldType",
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
                                    "name": "StructFieldType",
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
                                        "description": "The name of a struct field in the Ontology.",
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
                                        "description": "The unique resource identifier of a struct field, useful for interacting with other Foundry APIs.",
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
                                        "name": "dataType",
                                        "description": "A union of all the types supported by Ontology Object properties.\n",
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
                                              "geopoint": {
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
                                              "float": {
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
                                              "attachment": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "mediaReference": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "timeseries": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "array": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "short": {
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
                                      }
                                    ]
                                  }
                                ]
                              },
                              {
                                "name": "mainValue",
                                "description": null,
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
                                    "name": "mainValueType",
                                    "description": "A union of all the types supported by Ontology Object properties.\n",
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
                                          "geopoint": {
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
                                          "float": {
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
                                          "attachment": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "mediaReference": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "timeseries": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "array": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "short": {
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
                                  },
                                  {
                                    "name": "fields",
                                    "description": "The fields which comprise the main value of the struct.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "StructFieldApiName",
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
                                        "name": "StructFieldApiName",
                                        "description": "The name of a struct field in the Ontology.",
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
                            "name": "geopoint",
                            "description": null,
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
                            "name": "timeseries",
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
                                "description": "A union of the types supported by time series properties.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "string": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "double": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "numericOrNonNumeric": {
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
                                    "name": "numericOrNonNumeric",
                                    "description": "The time series property can either contain either numeric or non-numeric data. This enables mixed sensor types\nwhere some sensor time series are numeric and others are categorical. A boolean property reference can be used\nto determine if the series is numeric or non-numeric. Without this property, the series type can be either\nnumeric or non-numeric and must be inferred from the result of a time series query.\n",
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
                                        "name": "isNonNumericPropertyTypeId",
                                        "description": "The boolean property type ID specifying whether the series is numeric or non-numeric. If the value is true,\nthe series is non-numeric.\n",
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
                                "description": "A union of all the types supported by Ontology Object properties.\n",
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
                                      "geopoint": {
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
                                      "float": {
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
                                      "attachment": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "mediaReference": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "timeseries": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "array": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "short": {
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
                              },
                              {
                                "name": "reducers",
                                "description": "If non-empty, this property can be reduced to a single value of the subtype. The reducers are applied in\norder to determine a winning value. The array can be loaded as a reduced value or as the full array in an\nobject set.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "OntologyObjectArrayTypeReducer",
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
                                    "name": "OntologyObjectArrayTypeReducer",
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
                                        "name": "direction",
                                        "description": null,
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "ASCENDING_NULLS_LAST",
                                              "DESCENDING_NULLS_LAST"
                                            ]
                                          }
                                        },
                                        "required": true,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "field",
                                        "description": "The name of a struct field in the Ontology.",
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
                        "name": "valueTypeApiName",
                        "description": "The name of the value type in the API in camelCase format.",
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
                        "name": "requireImplementation",
                        "description": "Whether each implementing object type must declare an implementation for this property.\n",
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
                      }
                    ]
                  },
                  {
                    "name": "interfaceSharedPropertyType",
                    "description": "A shared property type with an additional field to indicate whether the property must be included on every\nobject type that implements the interface, or whether it is optional.\n",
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
                        "description": "The unique resource identifier of an shared property type, useful for interacting with other Foundry APIs.\n",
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
                        "name": "apiName",
                        "description": "The name of the shared property type in the API in lowerCamelCase format. To find the API name for your\nshared property type, use the `List shared property types` endpoint or check the **Ontology Manager**.\n",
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
                        "description": "A short text that describes the SharedPropertyType.",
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
                        "description": "A union of all the types supported by Ontology Object properties.\n",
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
                              "geopoint": {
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
                              "float": {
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
                              "attachment": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "mediaReference": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "timeseries": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "array": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "short": {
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
                                "name": "structFieldTypes",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "StructFieldType",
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
                                    "name": "StructFieldType",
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
                                        "description": "The name of a struct field in the Ontology.",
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
                                        "description": "The unique resource identifier of a struct field, useful for interacting with other Foundry APIs.",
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
                                        "name": "dataType",
                                        "description": "A union of all the types supported by Ontology Object properties.\n",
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
                                              "geopoint": {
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
                                              "float": {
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
                                              "attachment": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "mediaReference": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "timeseries": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "array": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "short": {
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
                                      }
                                    ]
                                  }
                                ]
                              },
                              {
                                "name": "mainValue",
                                "description": null,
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
                                    "name": "mainValueType",
                                    "description": "A union of all the types supported by Ontology Object properties.\n",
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
                                          "geopoint": {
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
                                          "float": {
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
                                          "attachment": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "mediaReference": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "timeseries": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "array": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "short": {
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
                                  },
                                  {
                                    "name": "fields",
                                    "description": "The fields which comprise the main value of the struct.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "StructFieldApiName",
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
                                        "name": "StructFieldApiName",
                                        "description": "The name of a struct field in the Ontology.",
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
                            "name": "geopoint",
                            "description": null,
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
                            "name": "timeseries",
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
                                "description": "A union of the types supported by time series properties.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "string": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "double": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "numericOrNonNumeric": {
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
                                    "name": "numericOrNonNumeric",
                                    "description": "The time series property can either contain either numeric or non-numeric data. This enables mixed sensor types\nwhere some sensor time series are numeric and others are categorical. A boolean property reference can be used\nto determine if the series is numeric or non-numeric. Without this property, the series type can be either\nnumeric or non-numeric and must be inferred from the result of a time series query.\n",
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
                                        "name": "isNonNumericPropertyTypeId",
                                        "description": "The boolean property type ID specifying whether the series is numeric or non-numeric. If the value is true,\nthe series is non-numeric.\n",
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
                                "description": "A union of all the types supported by Ontology Object properties.\n",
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
                                      "geopoint": {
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
                                      "float": {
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
                                      "attachment": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "mediaReference": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "timeseries": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "array": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "short": {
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
                              },
                              {
                                "name": "reducers",
                                "description": "If non-empty, this property can be reduced to a single value of the subtype. The reducers are applied in\norder to determine a winning value. The array can be loaded as a reduced value or as the full array in an\nobject set.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "OntologyObjectArrayTypeReducer",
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
                                    "name": "OntologyObjectArrayTypeReducer",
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
                                        "name": "direction",
                                        "description": null,
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "ASCENDING_NULLS_LAST",
                                              "DESCENDING_NULLS_LAST"
                                            ]
                                          }
                                        },
                                        "required": true,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "field",
                                        "description": "The name of a struct field in the Ontology.",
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
                        "name": "valueTypeApiName",
                        "description": "The name of the value type in the API in camelCase format.",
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
                        "name": "valueFormatting",
                        "description": "This feature is experimental and may change in a future release.\nComprehensive formatting configuration for displaying property values in user interfaces. \nSupports different value types including numbers, dates, timestamps, booleans, and known Foundry types.\n\nEach formatter type provides specific options tailored to that data type:\n- Numbers: Support for percentages, currencies, units, scaling, and custom formatting\n- Dates/Timestamps: Localized and custom formatting patterns\n- Booleans: Custom true/false display text\n- Known types: Special formatting for Foundry-specific identifiers\n",
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "date": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "number": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "boolean": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "knownType": {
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
                        "children": [
                          {
                            "name": "date",
                            "description": "Formatting configuration for date property values.",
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
                                "name": "format",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "stringFormat": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "localizedFormat": {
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
                                    "name": "stringFormat",
                                    "description": "A strictly specified date format pattern.",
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
                                        "description": "A valid format string composed of date/time patterns.",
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
                                    "name": "localizedFormat",
                                    "description": "Predefined localized formatting options.",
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
                                        "name": "format",
                                        "description": "Localized date/time format types.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "DATE_FORMAT_RELATIVE_TO_NOW",
                                              "DATE_FORMAT_DATE",
                                              "DATE_FORMAT_YEAR_AND_MONTH",
                                              "DATE_FORMAT_DATE_TIME",
                                              "DATE_FORMAT_DATE_TIME_SHORT",
                                              "DATE_FORMAT_TIME",
                                              "DATE_FORMAT_ISO_INSTANT"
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
                            "name": "number",
                            "description": "Wrapper for numeric formatting options.",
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
                                "name": "numberType",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "standard": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "duration": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "fixedValues": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "affix": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "scale": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "currency": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "standardUnit": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "customUnit": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "ratio": {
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
                                    "name": "standard",
                                    "description": "Standard number formatting with configurable options.\nThis provides basic number formatting without any special units, scaling, or transformations.\n",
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
                                        "name": "baseFormatOptions",
                                        "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                            "name": "useGrouping",
                                            "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                            "name": "convertNegativeToParenthesis",
                                            "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                            "name": "minimumIntegerDigits",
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
                                            "name": "minimumFractionDigits",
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
                                            "name": "maximumFractionDigits",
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
                                            "name": "minimumSignificantDigits",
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
                                            "name": "maximumSignificantDigits",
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
                                            "name": "notation",
                                            "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "STANDARD",
                                                  "SCIENTIFIC",
                                                  "ENGINEERING",
                                                  "COMPACT"
                                                ]
                                              }
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": "",
                                            "children": []
                                          },
                                          {
                                            "name": "roundingMode",
                                            "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "CEIL",
                                                  "FLOOR",
                                                  "ROUND_CLOSEST"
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
                                    "name": "duration",
                                    "description": "Format numeric values representing time durations.\n- Human readable: 3661 seconds displays as \"1h 1m 1s\"\n- Timecode: 3661 seconds displays as \"01:01:01\"\n",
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
                                        "name": "formatStyle",
                                        "description": null,
                                        "generalDescription": null,
                                        "type": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "humanReadable": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "timecode": {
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
                                            "name": "humanReadable",
                                            "description": "Formats the duration as a human-readable written string.",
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
                                                "name": "showFullUnits",
                                                "description": "Whether to show full or abbreviated time units.",
                                                "generalDescription": null,
                                                "type": {
                                                  "type": "booleanType",
                                                  "booleanType": {}
                                                },
                                                "required": false,
                                                "format": null,
                                                "example": "",
                                                "children": []
                                              }
                                            ]
                                          },
                                          {
                                            "name": "timecode",
                                            "description": "Formats the duration in a timecode format.",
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
                                        "name": "precision",
                                        "description": "Specifies the maximum precision to apply when formatting a duration.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "DAYS",
                                              "HOURS",
                                              "MINUTES",
                                              "SECONDS",
                                              "AUTO"
                                            ]
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "baseValue",
                                        "description": "Specifies the unit of the input duration value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "SECONDS",
                                              "MILLISECONDS"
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
                                    "name": "fixedValues",
                                    "description": "Map integer values to custom human-readable strings.\nExample: {1: \"First\", 2: \"Second\", 3: \"Third\"} would display 2 as \"Second\".\n",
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
                                        "name": "values",
                                        "description": null,
                                        "generalDescription": null,
                                        "type": {
                                          "type": "mapType",
                                          "mapType": {
                                            "mapKeyAlias": "FixedValuesMapKey",
                                            "mapKeyType": {
                                              "type": "integerType",
                                              "integerType": {}
                                            },
                                            "mapValueAlias": "string",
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
                                            "name": "FixedValuesMapKey",
                                            "description": "Integer key for fixed value mapping.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "integerType",
                                              "integerType": {}
                                            },
                                            "required": true,
                                            "format": {
                                              "type": "stringFormat",
                                              "stringFormat": {}
                                            },
                                            "example": null,
                                            "children": []
                                          }
                                        ]
                                      }
                                    ]
                                  },
                                  {
                                    "name": "affix",
                                    "description": "Attach arbitrary text before and/or after the formatted number.\nExample: prefix \"USD \" and postfix \" total\" displays as \"USD 1,234.56 total\"\n",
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
                                        "name": "baseFormatOptions",
                                        "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                            "name": "useGrouping",
                                            "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                            "name": "convertNegativeToParenthesis",
                                            "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                            "name": "minimumIntegerDigits",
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
                                            "name": "minimumFractionDigits",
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
                                            "name": "maximumFractionDigits",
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
                                            "name": "minimumSignificantDigits",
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
                                            "name": "maximumSignificantDigits",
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
                                            "name": "notation",
                                            "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "STANDARD",
                                                  "SCIENTIFIC",
                                                  "ENGINEERING",
                                                  "COMPACT"
                                                ]
                                              }
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": "",
                                            "children": []
                                          },
                                          {
                                            "name": "roundingMode",
                                            "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "CEIL",
                                                  "FLOOR",
                                                  "ROUND_CLOSEST"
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
                                        "name": "affix",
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
                                            "name": "prefix",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "constant": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "propertyType": {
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
                                                "name": "constant",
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
                                                "name": "propertyType",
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
                                                    "name": "propertyApiName",
                                                    "description": "The API name of the PropertyType",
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
                                            "name": "postfix",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "constant": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "propertyType": {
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
                                                "name": "constant",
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
                                                "name": "propertyType",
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
                                                    "name": "propertyApiName",
                                                    "description": "The API name of the PropertyType",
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
                                    "name": "scale",
                                    "description": "Scale the numeric value by dividing by the specified factor and append an appropriate suffix.\n- THOUSANDS: 1500 displays as \"1.5K\"\n- MILLIONS: 2500000 displays as \"2.5M\"\n- BILLIONS: 3200000000 displays as \"3.2B\"\n",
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
                                        "name": "scaleType",
                                        "description": "Scale factor options for large numbers:\n- THOUSANDS: Divide by 1,000 and add \"K\" suffix\n- MILLIONS: Divide by 1,000,000 and add \"M\" suffix\n- BILLIONS: Divide by 1,000,000,000 and add \"B\" suffix\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "THOUSANDS",
                                              "MILLIONS",
                                              "BILLIONS"
                                            ]
                                          }
                                        },
                                        "required": true,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "baseFormatOptions",
                                        "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                            "name": "useGrouping",
                                            "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                            "name": "convertNegativeToParenthesis",
                                            "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                            "name": "minimumIntegerDigits",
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
                                            "name": "minimumFractionDigits",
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
                                            "name": "maximumFractionDigits",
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
                                            "name": "minimumSignificantDigits",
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
                                            "name": "maximumSignificantDigits",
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
                                            "name": "notation",
                                            "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "STANDARD",
                                                  "SCIENTIFIC",
                                                  "ENGINEERING",
                                                  "COMPACT"
                                                ]
                                              }
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": "",
                                            "children": []
                                          },
                                          {
                                            "name": "roundingMode",
                                            "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "CEIL",
                                                  "FLOOR",
                                                  "ROUND_CLOSEST"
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
                                    "name": "currency",
                                    "description": "Format numbers as currency values with proper symbols and styling.\nExample: 1234.56 with currency \"USD\" displays as \"USD 1,234.56\" (standard) or \"USD 1.2K\" (compact)\n",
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
                                        "name": "baseFormatOptions",
                                        "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                            "name": "useGrouping",
                                            "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                            "name": "convertNegativeToParenthesis",
                                            "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                            "name": "minimumIntegerDigits",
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
                                            "name": "minimumFractionDigits",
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
                                            "name": "maximumFractionDigits",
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
                                            "name": "minimumSignificantDigits",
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
                                            "name": "maximumSignificantDigits",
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
                                            "name": "notation",
                                            "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "STANDARD",
                                                  "SCIENTIFIC",
                                                  "ENGINEERING",
                                                  "COMPACT"
                                                ]
                                              }
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": "",
                                            "children": []
                                          },
                                          {
                                            "name": "roundingMode",
                                            "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "CEIL",
                                                  "FLOOR",
                                                  "ROUND_CLOSEST"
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
                                        "name": "style",
                                        "description": "Currency rendering style options:\n- STANDARD: Full currency formatting (e.g., \"USD 1,234.56\")\n- COMPACT: Abbreviated currency formatting (e.g., \"USD 1.2K\")\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "STANDARD",
                                              "COMPACT"
                                            ]
                                          }
                                        },
                                        "required": true,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "currencyCode",
                                        "description": null,
                                        "generalDescription": null,
                                        "type": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "constant": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "propertyType": {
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
                                            "name": "constant",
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
                                            "name": "propertyType",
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
                                                "name": "propertyApiName",
                                                "description": "The API name of the PropertyType",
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
                                    "name": "standardUnit",
                                    "description": "Format numbers with standard units supported by Intl.NumberFormat.\nExamples: \"meter\", \"kilogram\", \"celsius\", \"percent\"\nInput: 25 with unit \"celsius\" displays as \"25 degrees C\"\n",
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
                                        "name": "baseFormatOptions",
                                        "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                            "name": "useGrouping",
                                            "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                            "name": "convertNegativeToParenthesis",
                                            "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                            "name": "minimumIntegerDigits",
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
                                            "name": "minimumFractionDigits",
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
                                            "name": "maximumFractionDigits",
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
                                            "name": "minimumSignificantDigits",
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
                                            "name": "maximumSignificantDigits",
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
                                            "name": "notation",
                                            "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "STANDARD",
                                                  "SCIENTIFIC",
                                                  "ENGINEERING",
                                                  "COMPACT"
                                                ]
                                              }
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": "",
                                            "children": []
                                          },
                                          {
                                            "name": "roundingMode",
                                            "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "CEIL",
                                                  "FLOOR",
                                                  "ROUND_CLOSEST"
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
                                        "name": "unit",
                                        "description": null,
                                        "generalDescription": null,
                                        "type": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "constant": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "propertyType": {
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
                                            "name": "constant",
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
                                            "name": "propertyType",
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
                                                "name": "propertyApiName",
                                                "description": "The API name of the PropertyType",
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
                                    "name": "customUnit",
                                    "description": "Format numbers with custom units not supported by standard formatting.\nUse this for domain-specific units like \"requests/sec\", \"widgets\", etc.\nExample: 1500 with unit \"widgets\" displays as \"1,500 widgets\"\n",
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
                                        "name": "baseFormatOptions",
                                        "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                            "name": "useGrouping",
                                            "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                            "name": "convertNegativeToParenthesis",
                                            "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                            "name": "minimumIntegerDigits",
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
                                            "name": "minimumFractionDigits",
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
                                            "name": "maximumFractionDigits",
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
                                            "name": "minimumSignificantDigits",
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
                                            "name": "maximumSignificantDigits",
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
                                            "name": "notation",
                                            "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "STANDARD",
                                                  "SCIENTIFIC",
                                                  "ENGINEERING",
                                                  "COMPACT"
                                                ]
                                              }
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": "",
                                            "children": []
                                          },
                                          {
                                            "name": "roundingMode",
                                            "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "CEIL",
                                                  "FLOOR",
                                                  "ROUND_CLOSEST"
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
                                        "name": "unit",
                                        "description": null,
                                        "generalDescription": null,
                                        "type": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "constant": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "propertyType": {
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
                                            "name": "constant",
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
                                            "name": "propertyType",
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
                                                "name": "propertyApiName",
                                                "description": "The API name of the PropertyType",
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
                                    "name": "ratio",
                                    "description": "Display the value as a ratio with different scaling factors and suffixes:\n- PERCENTAGE: Multiply by 100 and add \"%\" suffix (0.15 → \"15%\")\n- PER_MILLE: Multiply by 1000 and add \"‰\" suffix (0.015 → \"15‰\")\n- BASIS_POINTS: Multiply by 10000 and add \"bps\" suffix (0.0015 → \"15bps\")\n",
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
                                        "name": "ratioType",
                                        "description": "Ratio format options for displaying proportional values:\n- PERCENTAGE: Multiply by 100 and add \"%\" suffix\n- PER_MILLE: Multiply by 1000 and add \"‰\" suffix\n- BASIS_POINTS: Multiply by 10000 and add \"bps\" suffix\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "PERCENTAGE",
                                              "PER_MILLE",
                                              "BASIS_POINTS"
                                            ]
                                          }
                                        },
                                        "required": true,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "baseFormatOptions",
                                        "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                            "name": "useGrouping",
                                            "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                            "name": "convertNegativeToParenthesis",
                                            "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                            "name": "minimumIntegerDigits",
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
                                            "name": "minimumFractionDigits",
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
                                            "name": "maximumFractionDigits",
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
                                            "name": "minimumSignificantDigits",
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
                                            "name": "maximumSignificantDigits",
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
                                            "name": "notation",
                                            "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "STANDARD",
                                                  "SCIENTIFIC",
                                                  "ENGINEERING",
                                                  "COMPACT"
                                                ]
                                              }
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": "",
                                            "children": []
                                          },
                                          {
                                            "name": "roundingMode",
                                            "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "CEIL",
                                                  "FLOOR",
                                                  "ROUND_CLOSEST"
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
                                  }
                                ]
                              }
                            ]
                          },
                          {
                            "name": "boolean",
                            "description": "Formatting configuration for boolean property values.",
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
                                "name": "valueIfTrue",
                                "description": "Value to display if this boolean is true",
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
                                "name": "valueIfFalse",
                                "description": "Value to display if this boolean is false",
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
                            "name": "knownType",
                            "description": "Formatting configuration for known Foundry types.",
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
                                "name": "knownType",
                                "description": "Known Foundry types for specialized formatting:\n- userOrGroupRid: Format as user or group\n- resourceRid: Format as resource \n- artifactGid: Format as artifact\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "USER_OR_GROUP_ID",
                                      "RESOURCE_RID",
                                      "ARTIFACT_GID"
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
                            "name": "timestamp",
                            "description": "Formatting configuration for timestamp property values.",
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
                                "name": "format",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "stringFormat": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "localizedFormat": {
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
                                    "name": "stringFormat",
                                    "description": "A strictly specified date format pattern.",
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
                                        "description": "A valid format string composed of date/time patterns.",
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
                                    "name": "localizedFormat",
                                    "description": "Predefined localized formatting options.",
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
                                        "name": "format",
                                        "description": "Localized date/time format types.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "DATE_FORMAT_RELATIVE_TO_NOW",
                                              "DATE_FORMAT_DATE",
                                              "DATE_FORMAT_YEAR_AND_MONTH",
                                              "DATE_FORMAT_DATE_TIME",
                                              "DATE_FORMAT_DATE_TIME_SHORT",
                                              "DATE_FORMAT_TIME",
                                              "DATE_FORMAT_ISO_INSTANT"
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
                                "name": "displayTimezone",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "static": {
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
                                "example": "",
                                "children": [
                                  {
                                    "name": "static",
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
                                        "name": "zoneId",
                                        "description": null,
                                        "generalDescription": null,
                                        "type": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "constant": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "propertyType": {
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
                                            "name": "constant",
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
                                            "name": "propertyType",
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
                                                "name": "propertyApiName",
                                                "description": "The API name of the PropertyType",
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
                                    "name": "user",
                                    "description": "The user's local timezone.",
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
                        "name": "required",
                        "description": "Whether each implementing object type must declare an implementation for this property.\n",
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
                      }
                    ]
                  }
                ]
              }
            ]
          },
          {
            "name": "allPropertiesV2",
            "description": "A map from a interface property type API name to the corresponding interface property type. The map\ndescribes the set of properties the interface has, including properties from all directly and indirectly\nextended interfaces.\n",
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "InterfacePropertyApiName",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "ResolvedInterfacePropertyType",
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
                "name": "InterfacePropertyApiName",
                "description": "The name of the interface property type in the API in lowerCamelCase format. To find the API name for your\ninterface property type, use the `List interface types` endpoint and check the `allPropertiesV2` field or check\nthe **Ontology Manager**.\n",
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
                "name": "ResolvedInterfacePropertyType",
                "description": "An interface property type with additional fields to indicate constraints that need to be satisfied by\nimplementing object property types.\n",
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
                    "description": "The unique resource identifier of an interface property type, useful for interacting with other Foundry APIs.\n",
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
                    "name": "apiName",
                    "description": "The name of the interface property type in the API in lowerCamelCase format. To find the API name for your\ninterface property type, use the `List interface types` endpoint and check the `allPropertiesV2` field or check\nthe **Ontology Manager**.\n",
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
                    "description": "A short text that describes the InterfacePropertyType.",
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
                    "description": "A union of all the types supported by Ontology Object properties.\n",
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
                          "geopoint": {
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
                          "float": {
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
                          "attachment": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "mediaReference": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "timeseries": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "array": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "short": {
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
                            "name": "structFieldTypes",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "StructFieldType",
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
                                "name": "StructFieldType",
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
                                    "description": "The name of a struct field in the Ontology.",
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
                                    "description": "The unique resource identifier of a struct field, useful for interacting with other Foundry APIs.",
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
                                    "name": "dataType",
                                    "description": "A union of all the types supported by Ontology Object properties.\n",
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
                                          "geopoint": {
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
                                          "float": {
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
                                          "attachment": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "mediaReference": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "timeseries": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "array": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "short": {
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
                                  }
                                ]
                              }
                            ]
                          },
                          {
                            "name": "mainValue",
                            "description": null,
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
                                "name": "mainValueType",
                                "description": "A union of all the types supported by Ontology Object properties.\n",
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
                                      "geopoint": {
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
                                      "float": {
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
                                      "attachment": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "mediaReference": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "timeseries": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "array": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "short": {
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
                              },
                              {
                                "name": "fields",
                                "description": "The fields which comprise the main value of the struct.",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "StructFieldApiName",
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
                                    "name": "StructFieldApiName",
                                    "description": "The name of a struct field in the Ontology.",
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
                        "name": "geopoint",
                        "description": null,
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
                        "name": "timeseries",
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
                            "description": "A union of the types supported by time series properties.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "string": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "double": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "numericOrNonNumeric": {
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
                                "name": "numericOrNonNumeric",
                                "description": "The time series property can either contain either numeric or non-numeric data. This enables mixed sensor types\nwhere some sensor time series are numeric and others are categorical. A boolean property reference can be used\nto determine if the series is numeric or non-numeric. Without this property, the series type can be either\nnumeric or non-numeric and must be inferred from the result of a time series query.\n",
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
                                    "name": "isNonNumericPropertyTypeId",
                                    "description": "The boolean property type ID specifying whether the series is numeric or non-numeric. If the value is true,\nthe series is non-numeric.\n",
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
                            "description": "A union of all the types supported by Ontology Object properties.\n",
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
                                  "geopoint": {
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
                                  "float": {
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
                                  "attachment": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "mediaReference": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "timeseries": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "array": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "short": {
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
                          },
                          {
                            "name": "reducers",
                            "description": "If non-empty, this property can be reduced to a single value of the subtype. The reducers are applied in\norder to determine a winning value. The array can be loaded as a reduced value or as the full array in an\nobject set.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "OntologyObjectArrayTypeReducer",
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
                                "name": "OntologyObjectArrayTypeReducer",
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
                                    "name": "direction",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "ASCENDING_NULLS_LAST",
                                          "DESCENDING_NULLS_LAST"
                                        ]
                                      }
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "field",
                                    "description": "The name of a struct field in the Ontology.",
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
                    "name": "valueTypeApiName",
                    "description": "The name of the value type in the API in camelCase format.",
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
                    "name": "valueFormatting",
                    "description": "This feature is experimental and may change in a future release.\nComprehensive formatting configuration for displaying property values in user interfaces. \nSupports different value types including numbers, dates, timestamps, booleans, and known Foundry types.\n\nEach formatter type provides specific options tailored to that data type:\n- Numbers: Support for percentages, currencies, units, scaling, and custom formatting\n- Dates/Timestamps: Localized and custom formatting patterns\n- Booleans: Custom true/false display text\n- Known types: Special formatting for Foundry-specific identifiers\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "date": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "number": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "boolean": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "knownType": {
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
                    "children": [
                      {
                        "name": "date",
                        "description": "Formatting configuration for date property values.",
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
                            "name": "format",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "stringFormat": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "localizedFormat": {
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
                                "name": "stringFormat",
                                "description": "A strictly specified date format pattern.",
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
                                    "description": "A valid format string composed of date/time patterns.",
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
                                "name": "localizedFormat",
                                "description": "Predefined localized formatting options.",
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
                                    "name": "format",
                                    "description": "Localized date/time format types.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "DATE_FORMAT_RELATIVE_TO_NOW",
                                          "DATE_FORMAT_DATE",
                                          "DATE_FORMAT_YEAR_AND_MONTH",
                                          "DATE_FORMAT_DATE_TIME",
                                          "DATE_FORMAT_DATE_TIME_SHORT",
                                          "DATE_FORMAT_TIME",
                                          "DATE_FORMAT_ISO_INSTANT"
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
                        "name": "number",
                        "description": "Wrapper for numeric formatting options.",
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
                            "name": "numberType",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "standard": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "duration": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "fixedValues": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "affix": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "scale": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "currency": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "standardUnit": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "customUnit": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "ratio": {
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
                                "name": "standard",
                                "description": "Standard number formatting with configurable options.\nThis provides basic number formatting without any special units, scaling, or transformations.\n",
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
                                    "name": "baseFormatOptions",
                                    "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                        "name": "useGrouping",
                                        "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                        "name": "convertNegativeToParenthesis",
                                        "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                        "name": "minimumIntegerDigits",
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
                                        "name": "minimumFractionDigits",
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
                                        "name": "maximumFractionDigits",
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
                                        "name": "minimumSignificantDigits",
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
                                        "name": "maximumSignificantDigits",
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
                                        "name": "notation",
                                        "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "STANDARD",
                                              "SCIENTIFIC",
                                              "ENGINEERING",
                                              "COMPACT"
                                            ]
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "roundingMode",
                                        "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "CEIL",
                                              "FLOOR",
                                              "ROUND_CLOSEST"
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
                                "name": "duration",
                                "description": "Format numeric values representing time durations.\n- Human readable: 3661 seconds displays as \"1h 1m 1s\"\n- Timecode: 3661 seconds displays as \"01:01:01\"\n",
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
                                    "name": "formatStyle",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "humanReadable": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "timecode": {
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
                                        "name": "humanReadable",
                                        "description": "Formats the duration as a human-readable written string.",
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
                                            "name": "showFullUnits",
                                            "description": "Whether to show full or abbreviated time units.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "booleanType",
                                              "booleanType": {}
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": "",
                                            "children": []
                                          }
                                        ]
                                      },
                                      {
                                        "name": "timecode",
                                        "description": "Formats the duration in a timecode format.",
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
                                    "name": "precision",
                                    "description": "Specifies the maximum precision to apply when formatting a duration.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "DAYS",
                                          "HOURS",
                                          "MINUTES",
                                          "SECONDS",
                                          "AUTO"
                                        ]
                                      }
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "baseValue",
                                    "description": "Specifies the unit of the input duration value.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "SECONDS",
                                          "MILLISECONDS"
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
                                "name": "fixedValues",
                                "description": "Map integer values to custom human-readable strings.\nExample: {1: \"First\", 2: \"Second\", 3: \"Third\"} would display 2 as \"Second\".\n",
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
                                    "name": "values",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "mapType",
                                      "mapType": {
                                        "mapKeyAlias": "FixedValuesMapKey",
                                        "mapKeyType": {
                                          "type": "integerType",
                                          "integerType": {}
                                        },
                                        "mapValueAlias": "string",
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
                                        "name": "FixedValuesMapKey",
                                        "description": "Integer key for fixed value mapping.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "integerType",
                                          "integerType": {}
                                        },
                                        "required": true,
                                        "format": {
                                          "type": "stringFormat",
                                          "stringFormat": {}
                                        },
                                        "example": null,
                                        "children": []
                                      }
                                    ]
                                  }
                                ]
                              },
                              {
                                "name": "affix",
                                "description": "Attach arbitrary text before and/or after the formatted number.\nExample: prefix \"USD \" and postfix \" total\" displays as \"USD 1,234.56 total\"\n",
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
                                    "name": "baseFormatOptions",
                                    "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                        "name": "useGrouping",
                                        "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                        "name": "convertNegativeToParenthesis",
                                        "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                        "name": "minimumIntegerDigits",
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
                                        "name": "minimumFractionDigits",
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
                                        "name": "maximumFractionDigits",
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
                                        "name": "minimumSignificantDigits",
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
                                        "name": "maximumSignificantDigits",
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
                                        "name": "notation",
                                        "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "STANDARD",
                                              "SCIENTIFIC",
                                              "ENGINEERING",
                                              "COMPACT"
                                            ]
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "roundingMode",
                                        "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "CEIL",
                                              "FLOOR",
                                              "ROUND_CLOSEST"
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
                                    "name": "affix",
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
                                        "name": "prefix",
                                        "description": null,
                                        "generalDescription": null,
                                        "type": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "constant": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "propertyType": {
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
                                            "name": "constant",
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
                                            "name": "propertyType",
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
                                                "name": "propertyApiName",
                                                "description": "The API name of the PropertyType",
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
                                        "name": "postfix",
                                        "description": null,
                                        "generalDescription": null,
                                        "type": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "constant": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "propertyType": {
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
                                            "name": "constant",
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
                                            "name": "propertyType",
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
                                                "name": "propertyApiName",
                                                "description": "The API name of the PropertyType",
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
                                "name": "scale",
                                "description": "Scale the numeric value by dividing by the specified factor and append an appropriate suffix.\n- THOUSANDS: 1500 displays as \"1.5K\"\n- MILLIONS: 2500000 displays as \"2.5M\"\n- BILLIONS: 3200000000 displays as \"3.2B\"\n",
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
                                    "name": "scaleType",
                                    "description": "Scale factor options for large numbers:\n- THOUSANDS: Divide by 1,000 and add \"K\" suffix\n- MILLIONS: Divide by 1,000,000 and add \"M\" suffix\n- BILLIONS: Divide by 1,000,000,000 and add \"B\" suffix\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "THOUSANDS",
                                          "MILLIONS",
                                          "BILLIONS"
                                        ]
                                      }
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "baseFormatOptions",
                                    "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                        "name": "useGrouping",
                                        "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                        "name": "convertNegativeToParenthesis",
                                        "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                        "name": "minimumIntegerDigits",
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
                                        "name": "minimumFractionDigits",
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
                                        "name": "maximumFractionDigits",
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
                                        "name": "minimumSignificantDigits",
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
                                        "name": "maximumSignificantDigits",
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
                                        "name": "notation",
                                        "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "STANDARD",
                                              "SCIENTIFIC",
                                              "ENGINEERING",
                                              "COMPACT"
                                            ]
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "roundingMode",
                                        "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "CEIL",
                                              "FLOOR",
                                              "ROUND_CLOSEST"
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
                                "name": "currency",
                                "description": "Format numbers as currency values with proper symbols and styling.\nExample: 1234.56 with currency \"USD\" displays as \"USD 1,234.56\" (standard) or \"USD 1.2K\" (compact)\n",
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
                                    "name": "baseFormatOptions",
                                    "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                        "name": "useGrouping",
                                        "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                        "name": "convertNegativeToParenthesis",
                                        "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                        "name": "minimumIntegerDigits",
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
                                        "name": "minimumFractionDigits",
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
                                        "name": "maximumFractionDigits",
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
                                        "name": "minimumSignificantDigits",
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
                                        "name": "maximumSignificantDigits",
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
                                        "name": "notation",
                                        "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "STANDARD",
                                              "SCIENTIFIC",
                                              "ENGINEERING",
                                              "COMPACT"
                                            ]
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "roundingMode",
                                        "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "CEIL",
                                              "FLOOR",
                                              "ROUND_CLOSEST"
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
                                    "name": "style",
                                    "description": "Currency rendering style options:\n- STANDARD: Full currency formatting (e.g., \"USD 1,234.56\")\n- COMPACT: Abbreviated currency formatting (e.g., \"USD 1.2K\")\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "STANDARD",
                                          "COMPACT"
                                        ]
                                      }
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "currencyCode",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "constant": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyType": {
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
                                        "name": "constant",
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
                                        "name": "propertyType",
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
                                            "name": "propertyApiName",
                                            "description": "The API name of the PropertyType",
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
                                "name": "standardUnit",
                                "description": "Format numbers with standard units supported by Intl.NumberFormat.\nExamples: \"meter\", \"kilogram\", \"celsius\", \"percent\"\nInput: 25 with unit \"celsius\" displays as \"25 degrees C\"\n",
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
                                    "name": "baseFormatOptions",
                                    "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                        "name": "useGrouping",
                                        "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                        "name": "convertNegativeToParenthesis",
                                        "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                        "name": "minimumIntegerDigits",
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
                                        "name": "minimumFractionDigits",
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
                                        "name": "maximumFractionDigits",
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
                                        "name": "minimumSignificantDigits",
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
                                        "name": "maximumSignificantDigits",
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
                                        "name": "notation",
                                        "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "STANDARD",
                                              "SCIENTIFIC",
                                              "ENGINEERING",
                                              "COMPACT"
                                            ]
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "roundingMode",
                                        "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "CEIL",
                                              "FLOOR",
                                              "ROUND_CLOSEST"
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
                                    "name": "unit",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "constant": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyType": {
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
                                        "name": "constant",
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
                                        "name": "propertyType",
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
                                            "name": "propertyApiName",
                                            "description": "The API name of the PropertyType",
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
                                "name": "customUnit",
                                "description": "Format numbers with custom units not supported by standard formatting.\nUse this for domain-specific units like \"requests/sec\", \"widgets\", etc.\nExample: 1500 with unit \"widgets\" displays as \"1,500 widgets\"\n",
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
                                    "name": "baseFormatOptions",
                                    "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                        "name": "useGrouping",
                                        "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                        "name": "convertNegativeToParenthesis",
                                        "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                        "name": "minimumIntegerDigits",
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
                                        "name": "minimumFractionDigits",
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
                                        "name": "maximumFractionDigits",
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
                                        "name": "minimumSignificantDigits",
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
                                        "name": "maximumSignificantDigits",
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
                                        "name": "notation",
                                        "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "STANDARD",
                                              "SCIENTIFIC",
                                              "ENGINEERING",
                                              "COMPACT"
                                            ]
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "roundingMode",
                                        "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "CEIL",
                                              "FLOOR",
                                              "ROUND_CLOSEST"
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
                                    "name": "unit",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "constant": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyType": {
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
                                        "name": "constant",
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
                                        "name": "propertyType",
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
                                            "name": "propertyApiName",
                                            "description": "The API name of the PropertyType",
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
                                "name": "ratio",
                                "description": "Display the value as a ratio with different scaling factors and suffixes:\n- PERCENTAGE: Multiply by 100 and add \"%\" suffix (0.15 → \"15%\")\n- PER_MILLE: Multiply by 1000 and add \"‰\" suffix (0.015 → \"15‰\")\n- BASIS_POINTS: Multiply by 10000 and add \"bps\" suffix (0.0015 → \"15bps\")\n",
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
                                    "name": "ratioType",
                                    "description": "Ratio format options for displaying proportional values:\n- PERCENTAGE: Multiply by 100 and add \"%\" suffix\n- PER_MILLE: Multiply by 1000 and add \"‰\" suffix\n- BASIS_POINTS: Multiply by 10000 and add \"bps\" suffix\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "PERCENTAGE",
                                          "PER_MILLE",
                                          "BASIS_POINTS"
                                        ]
                                      }
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "baseFormatOptions",
                                    "description": "Base number formatting options that can be applied to all number formatters.\nControls precision, grouping, rounding, and notation. Consistent with JavaScript's Intl.NumberFormat.\n\nExamples:\n- useGrouping: true makes 1234567 display as \"1,234,567\"\n- maximumFractionDigits: 2 makes 3.14159 display as \"3.14\"\n- notation: SCIENTIFIC makes 1234 display as \"1.234E3\"\n",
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
                                        "name": "useGrouping",
                                        "description": "If true, show a locale-appropriate number grouping (e.g. thousands for en).",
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
                                        "name": "convertNegativeToParenthesis",
                                        "description": "If true, wrap negative numbers in parentheses instead of a minus sign.",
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
                                        "name": "minimumIntegerDigits",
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
                                        "name": "minimumFractionDigits",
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
                                        "name": "maximumFractionDigits",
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
                                        "name": "minimumSignificantDigits",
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
                                        "name": "maximumSignificantDigits",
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
                                        "name": "notation",
                                        "description": "Number notation style options:\n- STANDARD: Regular number display (\"1,234\")\n- SCIENTIFIC: Scientific notation (\"1.234E3\")\n- ENGINEERING: Engineering notation (\"1.234E3\")\n- COMPACT: Compact notation (\"1.2K\")\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "STANDARD",
                                              "SCIENTIFIC",
                                              "ENGINEERING",
                                              "COMPACT"
                                            ]
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "roundingMode",
                                        "description": "Number rounding behavior:\n- CEIL: Always round up (3.1 becomes 4)\n- FLOOR: Always round down (3.9 becomes 3)\n- ROUND_CLOSEST: Round to nearest (3.4 becomes 3, 3.6 becomes 4)\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "CEIL",
                                              "FLOOR",
                                              "ROUND_CLOSEST"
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
                              }
                            ]
                          }
                        ]
                      },
                      {
                        "name": "boolean",
                        "description": "Formatting configuration for boolean property values.",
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
                            "name": "valueIfTrue",
                            "description": "Value to display if this boolean is true",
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
                            "name": "valueIfFalse",
                            "description": "Value to display if this boolean is false",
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
                        "name": "knownType",
                        "description": "Formatting configuration for known Foundry types.",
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
                            "name": "knownType",
                            "description": "Known Foundry types for specialized formatting:\n- userOrGroupRid: Format as user or group\n- resourceRid: Format as resource \n- artifactGid: Format as artifact\n",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "USER_OR_GROUP_ID",
                                  "RESOURCE_RID",
                                  "ARTIFACT_GID"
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
                        "name": "timestamp",
                        "description": "Formatting configuration for timestamp property values.",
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
                            "name": "format",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "stringFormat": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "localizedFormat": {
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
                                "name": "stringFormat",
                                "description": "A strictly specified date format pattern.",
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
                                    "description": "A valid format string composed of date/time patterns.",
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
                                "name": "localizedFormat",
                                "description": "Predefined localized formatting options.",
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
                                    "name": "format",
                                    "description": "Localized date/time format types.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "DATE_FORMAT_RELATIVE_TO_NOW",
                                          "DATE_FORMAT_DATE",
                                          "DATE_FORMAT_YEAR_AND_MONTH",
                                          "DATE_FORMAT_DATE_TIME",
                                          "DATE_FORMAT_DATE_TIME_SHORT",
                                          "DATE_FORMAT_TIME",
                                          "DATE_FORMAT_ISO_INSTANT"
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
                            "name": "displayTimezone",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "static": {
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
                            "example": "",
                            "children": [
                              {
                                "name": "static",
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
                                    "name": "zoneId",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "constant": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyType": {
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
                                        "name": "constant",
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
                                        "name": "propertyType",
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
                                            "name": "propertyApiName",
                                            "description": "The API name of the PropertyType",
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
                                "name": "user",
                                "description": "The user's local timezone.",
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
                    "name": "requireImplementation",
                    "description": "Whether each implementing object type must declare an implementation for this property.\n",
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
            "name": "extendsInterfaces",
            "description": "A list of interface API names that this interface extends. An interface can extend other interfaces to \ninherit their properties.\n",
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "InterfaceTypeApiName",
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
                "name": "InterfaceTypeApiName",
                "description": "The name of the interface type in the API in UpperCamelCase format. To find the API name for your interface\ntype, use the `List interface types` endpoint or check the **Ontology Manager**.\n",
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
            "name": "allExtendsInterfaces",
            "description": "A list of interface API names that this interface extends, both directly and indirectly.\n",
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "InterfaceTypeApiName",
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
                "name": "InterfaceTypeApiName",
                "description": "The name of the interface type in the API in UpperCamelCase format. To find the API name for your interface\ntype, use the `List interface types` endpoint or check the **Ontology Manager**.\n",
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
            "name": "implementedByObjectTypes",
            "description": "A list of object API names that implement this interface.\n",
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
            "name": "links",
            "description": "A map from an interface link type API name to the corresponding interface link type. The map describes the\nset of link types the interface has.\n",
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "InterfaceLinkTypeApiName",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "InterfaceLinkType",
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
                "name": "InterfaceLinkTypeApiName",
                "description": "The name of the interface link type in the API. To find the API name for your Interface Link Type, check the \n[Ontology Manager](/docs/foundry/ontology-manager/overview/).\n",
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
                "name": "InterfaceLinkType",
                "description": "A link type constraint defined at the interface level where the implementation of the links is provided\nby the implementing object types.\n",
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
                    "description": "The unique resource identifier of an interface link type, useful for interacting with other Foundry APIs.\n",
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
                    "name": "apiName",
                    "description": "The name of the interface link type in the API. To find the API name for your Interface Link Type, check the \n[Ontology Manager](/docs/foundry/ontology-manager/overview/).\n",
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
                    "description": "The description of the interface link type.",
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
                    "name": "linkedEntityApiName",
                    "description": "A reference to the linked entity. This can either be an object or an interface type.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "objectTypeApiName": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "interfaceTypeApiName": {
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
                        "name": "objectTypeApiName",
                        "description": "A reference to the linked object type.",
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
                        "name": "interfaceTypeApiName",
                        "description": "A reference to the linked interface type.",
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
                      }
                    ]
                  },
                  {
                    "name": "cardinality",
                    "description": "The cardinality of the link in the given direction. Cardinality can be \"ONE\", meaning an object can\nlink to zero or one other objects, or \"MANY\", meaning an object can link to any number of other objects.\n",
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
                    "name": "required",
                    "description": "Whether each implementing object type must declare at least one implementation of this link.\n",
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
            "name": "allLinks",
            "description": "A map from an interface link type API name to the corresponding interface link type. The map describes the\nset of link types the interface has, including links from all directly and indirectly extended interfaces.\n",
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "InterfaceLinkTypeApiName",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "InterfaceLinkType",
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
                "name": "InterfaceLinkTypeApiName",
                "description": "The name of the interface link type in the API. To find the API name for your Interface Link Type, check the \n[Ontology Manager](/docs/foundry/ontology-manager/overview/).\n",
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
                "name": "InterfaceLinkType",
                "description": "A link type constraint defined at the interface level where the implementation of the links is provided\nby the implementing object types.\n",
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
                    "description": "The unique resource identifier of an interface link type, useful for interacting with other Foundry APIs.\n",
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
                    "name": "apiName",
                    "description": "The name of the interface link type in the API. To find the API name for your Interface Link Type, check the \n[Ontology Manager](/docs/foundry/ontology-manager/overview/).\n",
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
                    "description": "The description of the interface link type.",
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
                    "name": "linkedEntityApiName",
                    "description": "A reference to the linked entity. This can either be an object or an interface type.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "objectTypeApiName": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "interfaceTypeApiName": {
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
                        "name": "objectTypeApiName",
                        "description": "A reference to the linked object type.",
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
                        "name": "interfaceTypeApiName",
                        "description": "A reference to the linked interface type.",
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
                      }
                    ]
                  },
                  {
                    "name": "cardinality",
                    "description": "The cardinality of the link in the given direction. Cardinality can be \"ONE\", meaning an object can\nlink to zero or one other objects, or \"MANY\", meaning an object can link to any number of other objects.\n",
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
                    "name": "required",
                    "description": "Whether each implementing object type must declare at least one implementation of this link.\n",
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
      "example": "{\"apiName\":\"Athlete\",\"displayName\":\"Athlete\",\"description\":\"Good at sportsball\",\"properties\":{\"name\":{\"rid\":\"com.palantir.property.d1abdbfe-0ce2-4fff-b0af-af21002c314b\",\"apiName\":\"name\",\"displayName\":\"Name\",\"dataType\":\"string\"}},\"extendsInterfaces\":[\"Human\"],\"rid\":\"ri.ontology.main.interface.bea1af8c-7d5c-4ec9-b845-8eeed6d77482\"}"
    },
    "errorResponses": []
  }
}
```
