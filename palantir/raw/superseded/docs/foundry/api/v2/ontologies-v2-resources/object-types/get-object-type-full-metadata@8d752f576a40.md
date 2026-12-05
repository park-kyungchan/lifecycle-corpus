---
title: "Get Object Type Full Metadata"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/object-types/get-object-type-full-metadata/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Object Type Full Metadata

`GET /api/v2/ontologies/{ontology}/objectTypes/{objectType}/fullMetadata`

Operation: `v2.getObjectTypeFullMetadata`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Gets the full metadata for a specific object type with the given API name.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getObjectTypeFullMetadata",
    "path": "/api/v2/ontologies/{ontology}/objectTypes/{objectType}/fullMetadata",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nGets the full metadata for a specific object type with the given API name.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.\n",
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
        "name": "objectType",
        "description": "The API name of the object type. To find the API name, use the **List object types** endpoint or\ncheck the **Ontology Manager**.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "employee",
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
      },
      {
        "name": "branch",
        "description": "The Foundry branch to load the action type definition from. If not specified, the default branch will be used.\nBranches are an experimental feature and not all workflows are supported.\n",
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
        "name": "includeDatasources",
        "description": "When set to `true`, the `datasources` field on the returned object type is populated with the\ndatasources backing it. Defaults to `false`.\n",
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
    ],
    "request": null,
    "response": {
      "body": {
        "name": "ObjectTypeFullMetadata",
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
            "name": "objectType",
            "description": "Represents an object type in the Ontology.",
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
                "name": "description",
                "description": "The description of the object type.",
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
                "name": "pluralDisplayName",
                "description": "The plural display name of the object type.",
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
                "name": "icon",
                "description": "A union currently only consisting of the BlueprintIcon (more icon types may be added in the future).",
                "generalDescription": null,
                "type": {
                  "type": "unionType",
                  "unionType": {
                    "subTypes": {
                      "blueprint": {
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
                    "name": "blueprint",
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
                        "name": "color",
                        "description": "A hexadecimal color code.",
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
                        "description": "The [name](https://blueprintjs.com/docs/#icons/icons-list) of the Blueprint icon. \nUsed to specify the Blueprint icon to represent the object type in a React app.\n",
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
                "name": "primaryKey",
                "description": "The name of the property in the API. To find the API name for your property, use the `Get object type`\nendpoint or check the **Ontology Manager**.\n",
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
                "name": "properties",
                "description": "A map of the properties of the object type.",
                "generalDescription": null,
                "type": {
                  "type": "mapType",
                  "mapType": {
                    "mapKeyAlias": "PropertyApiName",
                    "mapKeyType": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "mapValueAlias": "PropertyV2",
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
                    "name": "PropertyV2",
                    "description": "Details about some property of an object.",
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
                        "name": "rid",
                        "description": "The unique resource identifier of a property.",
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
                        "description": "The status to indicate whether the PropertyType is either Experimental, Active, Deprecated, or Example.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "deprecated": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "active": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "experimental": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "example": {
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
                            "name": "deprecated",
                            "description": "This status indicates that the PropertyType is reaching the end of its life and will be removed as per the\ndeadline specified.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "message",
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
                                "name": "deadline",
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
                              },
                              {
                                "name": "replacedBy",
                                "description": "The unique resource identifier of a property.",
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
                              }
                            ]
                          },
                          {
                            "name": "active",
                            "description": "This status indicates that the PropertyType will not change on short notice and should thus be safe to use in\nuser facing workflows.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": []
                          },
                          {
                            "name": "experimental",
                            "description": "This status indicates that the PropertyType is in development.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": []
                          },
                          {
                            "name": "example",
                            "description": "This status indicates that the PropertyType is an example. It is backed by notional data that should not be\nused for actual workflows, but can be used to test those workflows.\n",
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
                        "name": "visibility",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "NORMAL",
                              "PROMINENT",
                              "HIDDEN"
                            ]
                          }
                        },
                        "required": false,
                        "format": null,
                        "example": "",
                        "children": []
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
                        "name": "dataConstraints",
                        "description": "Data constraints for a property type, including nullability information.\n",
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
                            "name": "nullability",
                            "description": "Indicates whether values in mapped datasources and values created through actions may be null. Null values may\nstill be observed for objects that are not present in the datasource mapping.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "NULLABLE",
                                  "NOT_NULLABLE"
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
              },
              {
                "name": "rid",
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
              },
              {
                "name": "titleProperty",
                "description": "The name of the property in the API. To find the API name for your property, use the `Get object type`\nendpoint or check the **Ontology Manager**.\n",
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
                "name": "visibility",
                "description": "The suggested visibility of the object type.",
                "generalDescription": null,
                "type": {
                  "type": "enumType",
                  "enumType": {
                    "items": [
                      "NORMAL",
                      "PROMINENT",
                      "HIDDEN"
                    ]
                  }
                },
                "required": false,
                "format": null,
                "example": "",
                "children": []
              },
              {
                "name": "aliases",
                "description": "Alternative names (synonyms) for the object type, usable as search terms. This field is only populated on\nthe get-by-RID read paths (e.g. `getObjectTypeV2`); it is always empty on the `listObjectTypesV2` endpoint.\n",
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
              },
              {
                "name": "datasources",
                "description": "The datasources backing this object type which the user has access to see. This field is populated by the\n`loadOntologyMetadata` endpoint and when other requests specify `includeDatasources=true`. This list may be\nempty if the user doesn't have access to any datasources.\n",
                "generalDescription": null,
                "type": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "ObjectTypeDatasource",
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
                    "name": "ObjectTypeDatasource",
                    "description": "A datasource that supplies property values for an object type. Each object type can have one or more\ndatasources; together they back all of the object type's properties. The `definition` carries the RID of the\nbacking Foundry resource (for example, the dataset RID for a dataset-backed object type), enabling callers to\nnavigate from an object type to its backing data.\n",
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
                        "description": "Randomly generated identifier for an object type's datasource.\n",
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
                        "example": "ri.ontology.main.datasource.6e1b3641-2d96-4e7c-9c0f-73f7d1f3a16f",
                        "children": []
                      },
                      {
                        "name": "definition",
                        "description": "The definition of an object type datasource, identifying the kind of Foundry resource that backs the object\ntype.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "timeSeries": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "unsupported": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "restrictedView": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "stream": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "mediaSetView": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "direct": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "geotimeSeries": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "editsOnly": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "dataset": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "table": {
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
                            "name": "timeSeries",
                            "description": "An object type datasource backed by a time series sync, providing values for time-dependent properties.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "timeSeriesSyncRid",
                                "description": "The RID identifying a time series sync.",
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
                                "name": "properties",
                                "description": "The set of properties that are bound to the time series.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "PropertyApiName",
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
                                    "name": "PropertyApiName",
                                    "description": "The name of the property in the API. To find the API name for your property, use the `Get object type`\nendpoint or check the **Ontology Manager**.\n",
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
                            "name": "unsupported",
                            "description": "A datasource of a kind not yet exposed in the public API. The `unsupportedType` discriminator supplies the\nunderlying OMS variant so callers can recognize known but unmodelled cases (e.g., derived properties). Variants\nthe adapter does not recognise at all are returned with an `\"unknown\"` discriminator. The `properties` list\nenumerates the property API names this datasource backs. The `properties` will be empty for `\"unknown\"`\ndatasources.\n",
                            "generalDescription": null,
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
                                "description": "A short, stable discriminator naming the underlying OMS variant. E.g., `\"derivedProperties\"` for\nderived-properties datasources or `\"unknown\"` for variants the adapter does not recognize.\n",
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
                                "name": "properties",
                                "description": "The property API names that this datasource backs.",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "PropertyApiName",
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
                                    "name": "PropertyApiName",
                                    "description": "The name of the property in the API. To find the API name for your property, use the `Get object type`\nendpoint or check the **Ontology Manager**.\n",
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
                            "name": "restrictedView",
                            "description": "An object type datasource backed by a Foundry restricted view.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "restrictedViewRid",
                                "description": "The RID of a Foundry restricted view.",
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
                                "example": "ri.foundry.main.restricted-view.8b2adf7c-ba8e-4d33-9bd7-46cc1c321ad4",
                                "children": []
                              },
                              {
                                "name": "propertyMapping",
                                "description": "A mapping from property API name to a description of how that property is bound to the restricted view.\nProperties whose mapping info cannot be modeled are omitted.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "mapType",
                                  "mapType": {
                                    "mapKeyAlias": "PropertyApiName",
                                    "mapKeyType": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "mapValueAlias": "PropertyTypeMappingInfo",
                                    "mapValueType": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "struct": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "column": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "editOnly": {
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
                                    "name": "PropertyTypeMappingInfo",
                                    "description": "Describes how a single object type property is bound to its backing tabular datasource. A property may be backed\nby a single column, by a struct (with nested field mappings), or be edit-only (no backing column even though it\nis permissioned to the tabular datasource).\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "struct": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "column": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "editOnly": {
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
                                        "description": "A mapping from the backing column struct field names to a struct property's fields.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "column",
                                            "description": "The name of a column in a tabular datasource.",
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
                                            "name": "fields",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "mapType",
                                              "mapType": {
                                                "mapKeyAlias": "StructFieldName",
                                                "mapKeyType": {
                                                  "type": "stringType",
                                                  "stringType": {}
                                                },
                                                "mapValueAlias": "StructFieldPropertyMapping",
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
                                                "name": "StructFieldName",
                                                "description": "The name of a field in a `Struct`.\n",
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
                                                "name": "StructFieldPropertyMapping",
                                                "description": "A single struct field's mapping where `apiName` is the name of a struct field.\n",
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
                                                  }
                                                ]
                                              }
                                            ]
                                          }
                                        ]
                                      },
                                      {
                                        "name": "column",
                                        "description": "A property bound to a single column in the backing datasource.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "column",
                                            "description": "The name of a column in a tabular datasource.",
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
                                        "name": "editOnly",
                                        "description": "A property on an object type that is permissioned to a tabular datasource, but the contents are only populated through Actions.\n",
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
                            "name": "stream",
                            "description": "An object type datasource backed by a Foundry stream.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "streamRid",
                                "description": "The RID of a Foundry stream.",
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
                                "example": "ri.foundry.main.stream.f7e91c94-1cb2-4e34-8fdb-3da7c1a91e8b",
                                "children": []
                              },
                              {
                                "name": "branch",
                                "description": "The id of a datasource branch. Branch ids are user supplied strings, not RIDs.\n",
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
                                "name": "propertyMapping",
                                "description": "A mapping from property API name to a description of how that property is bound to the stream. Properties\nwhose mapping info cannot be modeled are omitted.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "mapType",
                                  "mapType": {
                                    "mapKeyAlias": "PropertyApiName",
                                    "mapKeyType": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "mapValueAlias": "PropertyTypeMappingInfo",
                                    "mapValueType": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "struct": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "column": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "editOnly": {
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
                                    "name": "PropertyTypeMappingInfo",
                                    "description": "Describes how a single object type property is bound to its backing tabular datasource. A property may be backed\nby a single column, by a struct (with nested field mappings), or be edit-only (no backing column even though it\nis permissioned to the tabular datasource).\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "struct": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "column": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "editOnly": {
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
                                        "description": "A mapping from the backing column struct field names to a struct property's fields.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "column",
                                            "description": "The name of a column in a tabular datasource.",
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
                                            "name": "fields",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "mapType",
                                              "mapType": {
                                                "mapKeyAlias": "StructFieldName",
                                                "mapKeyType": {
                                                  "type": "stringType",
                                                  "stringType": {}
                                                },
                                                "mapValueAlias": "StructFieldPropertyMapping",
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
                                                "name": "StructFieldName",
                                                "description": "The name of a field in a `Struct`.\n",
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
                                                "name": "StructFieldPropertyMapping",
                                                "description": "A single struct field's mapping where `apiName` is the name of a struct field.\n",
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
                                                  }
                                                ]
                                              }
                                            ]
                                          }
                                        ]
                                      },
                                      {
                                        "name": "column",
                                        "description": "A property bound to a single column in the backing datasource.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "column",
                                            "description": "The name of a column in a tabular datasource.",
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
                                        "name": "editOnly",
                                        "description": "A property on an object type that is permissioned to a tabular datasource, but the contents are only populated through Actions.\n",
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
                            "name": "mediaSetView",
                            "description": "An object type datasource backed by a Foundry media set view, providing media for media reference properties.\n",
                            "generalDescription": null,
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
                                "name": "mediaSetViewRid",
                                "description": "The Resource Identifier (RID) of a single View of a Media Set. A Media Set View is an independent collection of Media Items.",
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
                                "name": "properties",
                                "description": "The set of properties that are bound to the media view.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "PropertyApiName",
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
                                    "name": "PropertyApiName",
                                    "description": "The name of the property in the API. To find the API name for your property, use the `Get object type`\nendpoint or check the **Ontology Manager**.\n",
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
                            "name": "direct",
                            "description": "An object type datasource backed by a direct-write source. Property values are written directly to the\ndatasource rather than being read from a separate Foundry resource. Unlike an edits-only datasource, a direct\ndatasource has a backing source that values are written to by some writer. An edits-only datasource has no\nbacking source at all and its properties are populated solely via Actions.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "directSourceRid",
                                "description": "The RID of a direct-write source backing an object type.\n",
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
                                "example": "ri.ontology.main.direct-source.6e1b3641-2d96-4e7c-9c0f-73f7d1f3a16f",
                                "children": []
                              },
                              {
                                "name": "propertyMapping",
                                "description": "A mapping from property API name to a description of how that property is bound to the direct datasource.\nProperties whose mapping info cannot be modeled are omitted.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "mapType",
                                  "mapType": {
                                    "mapKeyAlias": "PropertyApiName",
                                    "mapKeyType": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "mapValueAlias": "PropertyTypeMappingInfo",
                                    "mapValueType": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "struct": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "column": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "editOnly": {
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
                                    "name": "PropertyTypeMappingInfo",
                                    "description": "Describes how a single object type property is bound to its backing tabular datasource. A property may be backed\nby a single column, by a struct (with nested field mappings), or be edit-only (no backing column even though it\nis permissioned to the tabular datasource).\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "struct": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "column": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "editOnly": {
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
                                        "description": "A mapping from the backing column struct field names to a struct property's fields.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "column",
                                            "description": "The name of a column in a tabular datasource.",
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
                                            "name": "fields",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "mapType",
                                              "mapType": {
                                                "mapKeyAlias": "StructFieldName",
                                                "mapKeyType": {
                                                  "type": "stringType",
                                                  "stringType": {}
                                                },
                                                "mapValueAlias": "StructFieldPropertyMapping",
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
                                                "name": "StructFieldName",
                                                "description": "The name of a field in a `Struct`.\n",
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
                                                "name": "StructFieldPropertyMapping",
                                                "description": "A single struct field's mapping where `apiName` is the name of a struct field.\n",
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
                                                  }
                                                ]
                                              }
                                            ]
                                          }
                                        ]
                                      },
                                      {
                                        "name": "column",
                                        "description": "A property bound to a single column in the backing datasource.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "column",
                                            "description": "The name of a column in a tabular datasource.",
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
                                        "name": "editOnly",
                                        "description": "A property on an object type that is permissioned to a tabular datasource, but the contents are only populated through Actions.\n",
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
                            "name": "geotimeSeries",
                            "description": "An object type datasource backed by a Geotime series integration, providing values for Geotime series reference\nproperties.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "geotimeSeriesIntegrationRid",
                                "description": "The unique resource identifier of a geotime integration.",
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
                                "name": "properties",
                                "description": "The set of properties that are bound to the Geotime series.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "PropertyApiName",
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
                                    "name": "PropertyApiName",
                                    "description": "The name of the property in the API. To find the API name for your property, use the `Get object type`\nendpoint or check the **Ontology Manager**.\n",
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
                            "name": "editsOnly",
                            "description": "An object type datasource that is not backed by any external Foundry resource. All properties on the object type\ncan only be populated via Actions. Other datasources have edit only *properties*, which are permissioned to the\nbacking tabular datasource. This datasource has no backing tabular datasource and is a true edit only object\ntype. Note that this datasource type is incompatible with any other datasource and all the properties on the\nobject type are backed by it.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": []
                          },
                          {
                            "name": "dataset",
                            "description": "An object type datasource backed by a Foundry dataset.\n",
                            "generalDescription": null,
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
                                "name": "branch",
                                "description": "The id of a datasource branch. Branch ids are user supplied strings, not RIDs.\n",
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
                                "name": "propertyMapping",
                                "description": "A mapping from property API name to a description of how that property is bound to the dataset. Properties\nwhose mapping info cannot be modeled are omitted.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "mapType",
                                  "mapType": {
                                    "mapKeyAlias": "PropertyApiName",
                                    "mapKeyType": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "mapValueAlias": "PropertyTypeMappingInfo",
                                    "mapValueType": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "struct": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "column": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "editOnly": {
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
                                    "name": "PropertyTypeMappingInfo",
                                    "description": "Describes how a single object type property is bound to its backing tabular datasource. A property may be backed\nby a single column, by a struct (with nested field mappings), or be edit-only (no backing column even though it\nis permissioned to the tabular datasource).\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "struct": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "column": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "editOnly": {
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
                                        "description": "A mapping from the backing column struct field names to a struct property's fields.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "column",
                                            "description": "The name of a column in a tabular datasource.",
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
                                            "name": "fields",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "mapType",
                                              "mapType": {
                                                "mapKeyAlias": "StructFieldName",
                                                "mapKeyType": {
                                                  "type": "stringType",
                                                  "stringType": {}
                                                },
                                                "mapValueAlias": "StructFieldPropertyMapping",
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
                                                "name": "StructFieldName",
                                                "description": "The name of a field in a `Struct`.\n",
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
                                                "name": "StructFieldPropertyMapping",
                                                "description": "A single struct field's mapping where `apiName` is the name of a struct field.\n",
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
                                                  }
                                                ]
                                              }
                                            ]
                                          }
                                        ]
                                      },
                                      {
                                        "name": "column",
                                        "description": "A property bound to a single column in the backing datasource.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "column",
                                            "description": "The name of a column in a tabular datasource.",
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
                                        "name": "editOnly",
                                        "description": "A property on an object type that is permissioned to a tabular datasource, but the contents are only populated through Actions.\n",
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
                            "name": "table",
                            "description": "An object type datasource backed by a Foundry table.",
                            "generalDescription": null,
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
                                "description": "The RID of a Foundry table.",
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
                                "name": "branch",
                                "description": "The id of a datasource branch. Branch ids are user supplied strings, not RIDs.\n",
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
                                "name": "propertyMapping",
                                "description": "A mapping from property API name to a description of how that property is bound to the table. Properties\nwhose mapping info cannot be modeled are omitted.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "mapType",
                                  "mapType": {
                                    "mapKeyAlias": "PropertyApiName",
                                    "mapKeyType": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "mapValueAlias": "PropertyTypeMappingInfo",
                                    "mapValueType": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "struct": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "column": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "editOnly": {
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
                                    "name": "PropertyTypeMappingInfo",
                                    "description": "Describes how a single object type property is bound to its backing tabular datasource. A property may be backed\nby a single column, by a struct (with nested field mappings), or be edit-only (no backing column even though it\nis permissioned to the tabular datasource).\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "struct": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "column": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "editOnly": {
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
                                        "description": "A mapping from the backing column struct field names to a struct property's fields.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "column",
                                            "description": "The name of a column in a tabular datasource.",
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
                                            "name": "fields",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "mapType",
                                              "mapType": {
                                                "mapKeyAlias": "StructFieldName",
                                                "mapKeyType": {
                                                  "type": "stringType",
                                                  "stringType": {}
                                                },
                                                "mapValueAlias": "StructFieldPropertyMapping",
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
                                                "name": "StructFieldName",
                                                "description": "The name of a field in a `Struct`.\n",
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
                                                "name": "StructFieldPropertyMapping",
                                                "description": "A single struct field's mapping where `apiName` is the name of a struct field.\n",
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
                                                  }
                                                ]
                                              }
                                            ]
                                          }
                                        ]
                                      },
                                      {
                                        "name": "column",
                                        "description": "A property bound to a single column in the backing datasource.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "column",
                                            "description": "The name of a column in a tabular datasource.",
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
                                        "name": "editOnly",
                                        "description": "A property on an object type that is permissioned to a tabular datasource, but the contents are only populated through Actions.\n",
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
            "name": "linkTypes",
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
            "required": false,
            "format": null,
            "example": "",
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
          },
          {
            "name": "implementsInterfaces",
            "description": "A list of interfaces that this object type implements.",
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
            "name": "implementsInterfaces2",
            "description": "A list of interfaces that this object type implements and how it implements them.",
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "InterfaceTypeApiName",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "ObjectTypeInterfaceImplementation",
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
                "name": "InterfaceTypeApiName",
                "description": "The name of the interface type in the API in UpperCamelCase format. To find the API name for your interface\ntype, use the `List interface types` endpoint or check the **Ontology Manager**.\n",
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
                "name": "ObjectTypeInterfaceImplementation",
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
                  },
                  {
                    "name": "rid",
                    "description": "The unique resource identifier of an interface, useful for interacting with other Foundry APIs.",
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
                    "name": "properties",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "mapType",
                      "mapType": {
                        "mapKeyAlias": "SharedPropertyTypeApiName",
                        "mapKeyType": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "mapValueAlias": "PropertyApiName",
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
                        "name": "PropertyApiName",
                        "description": "The name of the property in the API. To find the API name for your property, use the `Get object type`\nendpoint or check the **Ontology Manager**.\n",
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
                    "name": "propertiesV2",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "mapType",
                      "mapType": {
                        "mapKeyAlias": "InterfacePropertyApiName",
                        "mapKeyType": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "mapValueAlias": "InterfacePropertyTypeImplementation",
                        "mapValueType": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "structFieldImplementation": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "structImplementation": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "localPropertyImplementation": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "reducedPropertyImplementation": {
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
                        "name": "InterfacePropertyTypeImplementation",
                        "description": "Describes how an object type implements an interface property.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "structFieldImplementation": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "structImplementation": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "localPropertyImplementation": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "reducedPropertyImplementation": {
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
                            "name": "structFieldImplementation",
                            "description": "An implementation of an interface property via the field of a local struct property.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "structFieldOfProperty",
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
                                    "name": "propertyApiName",
                                    "description": "The name of the property in the API. To find the API name for your property, use the `Get object type`\nendpoint or check the **Ontology Manager**.\n",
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
                                    "name": "structFieldApiName",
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
                                  }
                                ]
                              }
                            ]
                          },
                          {
                            "name": "structImplementation",
                            "description": "An implementation of a struct interface property via a local struct property. Specifies a mapping of interface\nstruct fields to local struct fields or properties.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "mapping",
                                "description": "An implementation of a struct interface property via a local struct property. Specifies a mapping of interface\nstruct fields to local struct fields or properties.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "mapType",
                                  "mapType": {
                                    "mapKeyAlias": "StructFieldApiName",
                                    "mapKeyType": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "mapValueAlias": "PropertyOrStructFieldOfPropertyImplementation",
                                    "mapValueType": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "structFieldOfProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "property": {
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
                                    "name": "StructFieldApiName",
                                    "description": "The name of a struct field in the Ontology.",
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
                                    "name": "PropertyOrStructFieldOfPropertyImplementation",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "structFieldOfProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "property": {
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
                                        "name": "structFieldOfProperty",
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
                                            "description": "The name of the property in the API. To find the API name for your property, use the `Get object type`\nendpoint or check the **Ontology Manager**.\n",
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
                                            "name": "structFieldApiName",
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
                                          }
                                        ]
                                      },
                                      {
                                        "name": "property",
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
                                            "description": "The name of the property in the API. To find the API name for your property, use the `Get object type`\nendpoint or check the **Ontology Manager**.\n",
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
                            "name": "localPropertyImplementation",
                            "description": "An implementation of an interface property via a local property.",
                            "generalDescription": null,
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
                                "description": "The name of the property in the API. To find the API name for your property, use the `Get object type`\nendpoint or check the **Ontology Manager**.\n",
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
                            "name": "reducedPropertyImplementation",
                            "description": "An implementation of an interface property via applying reducers on the nested implementation.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "implementation",
                                "description": "Describes how an object type implements an interface property when a reducer is applied to it. Is missing a\nreduced property implementation to prevent arbitrarily nested implementations.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "structFieldImplementation": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "structImplementation": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "localPropertyImplementation": {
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
                                    "name": "structFieldImplementation",
                                    "description": "An implementation of an interface property via the field of a local struct property.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": null,
                                    "children": [
                                      {
                                        "name": "structFieldOfProperty",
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
                                            "name": "propertyApiName",
                                            "description": "The name of the property in the API. To find the API name for your property, use the `Get object type`\nendpoint or check the **Ontology Manager**.\n",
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
                                            "name": "structFieldApiName",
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
                                          }
                                        ]
                                      }
                                    ]
                                  },
                                  {
                                    "name": "structImplementation",
                                    "description": "An implementation of a struct interface property via a local struct property. Specifies a mapping of interface\nstruct fields to local struct fields or properties.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": null,
                                    "children": [
                                      {
                                        "name": "mapping",
                                        "description": "An implementation of a struct interface property via a local struct property. Specifies a mapping of interface\nstruct fields to local struct fields or properties.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "mapType",
                                          "mapType": {
                                            "mapKeyAlias": "StructFieldApiName",
                                            "mapKeyType": {
                                              "type": "stringType",
                                              "stringType": {}
                                            },
                                            "mapValueAlias": "PropertyOrStructFieldOfPropertyImplementation",
                                            "mapValueType": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "structFieldOfProperty": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "property": {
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
                                            "name": "StructFieldApiName",
                                            "description": "The name of a struct field in the Ontology.",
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
                                            "name": "PropertyOrStructFieldOfPropertyImplementation",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "structFieldOfProperty": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "property": {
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
                                                "name": "structFieldOfProperty",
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
                                                    "description": "The name of the property in the API. To find the API name for your property, use the `Get object type`\nendpoint or check the **Ontology Manager**.\n",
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
                                                    "name": "structFieldApiName",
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
                                                  }
                                                ]
                                              },
                                              {
                                                "name": "property",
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
                                                    "description": "The name of the property in the API. To find the API name for your property, use the `Get object type`\nendpoint or check the **Ontology Manager**.\n",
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
                                    "name": "localPropertyImplementation",
                                    "description": "An implementation of an interface property via a local property.",
                                    "generalDescription": null,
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
                                        "description": "The name of the property in the API. To find the API name for your property, use the `Get object type`\nendpoint or check the **Ontology Manager**.\n",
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
                    "name": "links",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "mapType",
                      "mapType": {
                        "mapKeyAlias": "InterfaceLinkTypeApiName",
                        "mapKeyType": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "mapValueAlias": "array",
                        "mapValueType": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "LinkTypeApiName",
                            "listItemType": {
                              "type": "stringType",
                              "stringType": {}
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
                        "name": "array",
                        "description": null,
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
                        "required": true,
                        "format": null,
                        "example": null,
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
                  },
                  {
                    "name": "actionTypes",
                    "description": "A map from interface action type constraint API name to the API name of the concrete action type on this\nobject type that implements it. Action types the caller is not authorized to access are omitted, so this\nmap may not cover every action type constraint declared on the interface.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "mapType",
                      "mapType": {
                        "mapKeyAlias": "InterfaceActionTypeConstraintApiName",
                        "mapKeyType": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "mapValueAlias": "ActionTypeApiName",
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
                        "name": "InterfaceActionTypeConstraintApiName",
                        "description": "The name in the API of an action defined on an interface that implementing object types provide a concrete\naction type for.\n",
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
                        "name": "ActionTypeApiName",
                        "description": "The name of the action type in the API. To find the API name for your Action Type, use the `List action types`\nendpoint or check the **Ontology Manager**.\n",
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
            "name": "sharedPropertyTypeMapping",
            "description": "A map from shared property type API name to backing local property API name for the shared property types \npresent on this object type.\n",
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "SharedPropertyTypeApiName",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "PropertyApiName",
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
                "name": "PropertyApiName",
                "description": "The name of the property in the API. To find the API name for your property, use the `Get object type`\nendpoint or check the **Ontology Manager**.\n",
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
      "example": ""
    },
    "errorResponses": []
  }
}
```
