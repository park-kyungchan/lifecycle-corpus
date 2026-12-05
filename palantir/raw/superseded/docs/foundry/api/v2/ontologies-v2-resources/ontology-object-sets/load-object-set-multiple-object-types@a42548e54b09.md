---
title: "Load Object Set Multiple Object Types"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/ontology-object-sets/load-object-set-multiple-object-types/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Load Object Set Multiple Object Types

`POST /api/v2/ontologies/{ontology}/objectSets/loadObjectsMultipleObjectTypes`

Operation: `v2.loadObjectSetV2MultipleObjectTypes`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Load the ontology objects present in the `ObjectSet` from the provided object set definition. The resulting 
objects may be scoped to an object type, in which all the selected properties on the object type are returned, or scoped 
to an interface, in which only the object type properties that implement the properties of any interfaces in its 
scope are returned. For objects that are scoped to an interface in the result, a mapping from interface to 
object implementation is returned in order to interpret the objects as the interfaces that they implement.

For Object Storage V1 backed objects, this endpoint returns a maximum of 10,000 objects. After 10,000 objects have been returned and if more objects
are available, attempting to load another page will result in an `ObjectsExceededLimit` error being returned. There is no limit on Object Storage V2 backed objects.

Note that null value properties will not be returned. In addition, property metadata (rid, apiName, and primaryKey)
will be prefixed with '$' instead of '__' as is the case in `loadObjects`.

Vector properties will not be returned unless included in the `select` parameter.

The `pageSize` parameter is a maximum. A page may contain fewer objects than requested if the
objects in the page are large enough to reach an internal memory limit; this does not indicate
that there are no more results. As long as the response contains a `nextPageToken`, the remaining
objects can be retrieved by requesting subsequent pages.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.loadObjectSetV2MultipleObjectTypes",
    "path": "/api/v2/ontologies/{ontology}/objectSets/loadObjectsMultipleObjectTypes",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nLoad the ontology objects present in the `ObjectSet` from the provided object set definition. The resulting \nobjects may be scoped to an object type, in which all the selected properties on the object type are returned, or scoped \nto an interface, in which only the object type properties that implement the properties of any interfaces in its \nscope are returned. For objects that are scoped to an interface in the result, a mapping from interface to \nobject implementation is returned in order to interpret the objects as the interfaces that they implement.\n\nFor Object Storage V1 backed objects, this endpoint returns a maximum of 10,000 objects. After 10,000 objects have been returned and if more objects\nare available, attempting to load another page will result in an `ObjectsExceededLimit` error being returned. There is no limit on Object Storage V2 backed objects.\n\nNote that null value properties will not be returned. In addition, property metadata (rid, apiName, and primaryKey)\nwill be prefixed with '$' instead of '__' as is the case in `loadObjects`.\n\nVector properties will not be returned unless included in the `select` parameter.\n\nThe `pageSize` parameter is a maximum. A page may contain fewer objects than requested if the\nobjects in the page are large enough to reach an internal memory limit; this does not indicate\nthat there are no more results. As long as the response contains a `nextPageToken`, the remaining\nobjects can be retrieved by requesting subsequent pages.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.\n",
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
        "description": "The package version of the generated SDK.\n",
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
        "description": "The Foundry branch to load the object set for multiple object types. If not specified, the default branch is used.\nBranches are an experimental feature and not all workflows are supported.\n",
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
        "name": "transactionId",
        "description": "The ID of an Ontology transaction to read from.\nTransactions are an experimental feature and all workflows may not be supported.\n",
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
        "name": "scenarioRid",
        "description": "The resource identifier of an ontology scenario to load the object set from.\n",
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
        "example": "ri.actions..scenario.a1b2c3d4-e5f6-7890-abcd-ef1234567890",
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
      },
      {
        "name": "executeInMemoryOnly",
        "description": "If true, the request fails with an error when it cannot be computed in-memory.\nUse this to opt into fast failure on requests that would otherwise require\nheavier computation.\n\nDefaults to false.\n",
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
    "request": {
      "body": {
        "name": "LoadObjectSetV2MultipleObjectTypesRequest",
        "description": "Represents the API POST body when loading an `ObjectSet`. Used on the `/loadObjectsMultipleObjectTypes` endpoint only.\n",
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
            "name": "objectSet",
            "description": "Represents the definition of an `ObjectSet` in the `Ontology`.",
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "searchAround": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "static": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "intersect": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "withProperties": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "interfaceLinkSearchAround": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "subtract": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "nearestNeighbors": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "union": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "asType": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "methodInput": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "reference": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "filter": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "interfaceBase": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "asBaseObjectTypes": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "base": {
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
                "name": "searchAround",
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
                    "name": "objectSet",
                    "description": "Represents the definition of an `ObjectSet` in the `Ontology`.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "searchAround": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "static": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "intersect": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "withProperties": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "interfaceLinkSearchAround": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "subtract": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "nearestNeighbors": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "union": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "asType": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "methodInput": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "reference": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "filter": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "interfaceBase": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "asBaseObjectTypes": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "base": {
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
                    "name": "link",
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
                  }
                ]
              },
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
                    "name": "objects",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "ObjectRid",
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
                        "name": "ObjectRid",
                        "description": "The unique resource identifier of an object, useful for interacting with other Foundry APIs.\n",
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
                "name": "intersect",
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
                    "name": "objectSets",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "ObjectSet",
                        "listItemType": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "searchAround": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "static": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "intersect": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "withProperties": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "interfaceLinkSearchAround": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "subtract": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "nearestNeighbors": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "union": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "asType": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "methodInput": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "reference": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "filter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "interfaceBase": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "asBaseObjectTypes": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "base": {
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
                        "name": "ObjectSet",
                        "description": "Represents the definition of an `ObjectSet` in the `Ontology`.",
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "searchAround": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "static": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "intersect": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "withProperties": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "interfaceLinkSearchAround": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "subtract": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "nearestNeighbors": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "union": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "asType": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "methodInput": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "reference": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "filter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "interfaceBase": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "asBaseObjectTypes": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "base": {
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
                "name": "withProperties",
                "description": "ObjectSet which returns objects with additional derived properties.\n\nThis feature is experimental and not yet generally available.\n",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "objectSet",
                    "description": "Represents the definition of an `ObjectSet` in the `Ontology`.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "searchAround": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "static": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "intersect": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "withProperties": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "interfaceLinkSearchAround": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "subtract": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "nearestNeighbors": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "union": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "asType": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "methodInput": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "reference": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "filter": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "interfaceBase": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "asBaseObjectTypes": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "base": {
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
                    "name": "derivedProperties",
                    "description": "Map of the name of the derived property to return and its definition\n",
                    "generalDescription": null,
                    "type": {
                      "type": "mapType",
                      "mapType": {
                        "mapKeyAlias": "DerivedPropertyApiName",
                        "mapKeyType": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "mapValueAlias": "DerivedPropertyDefinition",
                        "mapValueType": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "add": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "absoluteValue": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "extract": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "selection": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "negate": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "subtract": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "property": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "least": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "divide": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "multiply": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "greatest": {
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
                        "name": "DerivedPropertyApiName",
                        "description": "The name of the derived property that will be returned.\n",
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
                        "name": "DerivedPropertyDefinition",
                        "description": "Definition of a derived property.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "add": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "absoluteValue": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "extract": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "selection": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "negate": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "subtract": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "property": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "least": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "divide": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "multiply": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "greatest": {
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
                            "name": "add",
                            "description": "Adds two or more numeric values.\n",
                            "generalDescription": null,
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
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "DerivedPropertyDefinition",
                                    "listItemType": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "add": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "absoluteValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extract": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "selection": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "negate": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "subtract": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "least": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "divide": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "multiply": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "greatest": {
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
                                    "name": "DerivedPropertyDefinition",
                                    "description": "Definition of a derived property.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "add": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "absoluteValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extract": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "selection": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "negate": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "subtract": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "least": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "divide": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "multiply": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "greatest": {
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
                            "name": "absoluteValue",
                            "description": "Calculates absolute value of a numeric value.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "property",
                                "description": "Definition of a derived property.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "add": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "absoluteValue": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "extract": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "selection": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "negate": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "subtract": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "property": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "least": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "divide": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "multiply": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "greatest": {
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
                            "name": "extract",
                            "description": "Extracts the specified date part from a date or timestamp.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "property",
                                "description": "Definition of a derived property.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "add": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "absoluteValue": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "extract": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "selection": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "negate": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "subtract": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "property": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "least": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "divide": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "multiply": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "greatest": {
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
                                "name": "part",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "DAYS",
                                      "MONTHS",
                                      "QUARTERS",
                                      "YEARS"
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
                            "name": "selection",
                            "description": "Definition for a selected property over a MethodObjectSet.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "objectSet",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "searchAround": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "static": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "intersect": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "withProperties": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "interfaceLinkSearchAround": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "subtract": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "nearestNeighbors": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "union": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "asType": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "methodInput": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "reference": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "filter": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "interfaceBase": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "asBaseObjectTypes": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "base": {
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
                                "name": "operation",
                                "description": "Operation on a selected property, can be an aggregation function or retrieval of a single selected property\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "approximateDistinct": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "min": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "avg": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "max": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "approximatePercentile": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "get": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "count": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "sum": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "collectList": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "exactDistinct": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "collectSet": {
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
                                    "name": "approximateDistinct",
                                    "description": "Computes an approximate number of distinct values for the provided field.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": null,
                                    "children": [
                                      {
                                        "name": "selectedPropertyApiName",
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
                                    "name": "min",
                                    "description": "Computes the minimum value for the provided field.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": null,
                                    "children": [
                                      {
                                        "name": "selectedPropertyApiName",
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
                                    "name": "avg",
                                    "description": "Computes the average value for the provided field.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": null,
                                    "children": [
                                      {
                                        "name": "selectedPropertyApiName",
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
                                    "name": "max",
                                    "description": "Computes the maximum value for the provided field.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": null,
                                    "children": [
                                      {
                                        "name": "selectedPropertyApiName",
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
                                    "name": "approximatePercentile",
                                    "description": "Computes the approximate percentile value for the provided field.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": null,
                                    "children": [
                                      {
                                        "name": "selectedPropertyApiName",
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
                                        "name": "approximatePercentile",
                                        "description": null,
                                        "generalDescription": null,
                                        "type": {
                                          "type": "numberType",
                                          "numberType": {}
                                        },
                                        "required": true,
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
                                    "name": "get",
                                    "description": "Gets a single value of a property. Throws if the target object set is on the MANY side of the link and could\nexplode the cardinality.\n\nUse collectList or collectSet which will return a list of values in that case.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": null,
                                    "children": [
                                      {
                                        "name": "selectedPropertyApiName",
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
                                    "name": "count",
                                    "description": "Computes the total count of objects.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": null,
                                    "children": []
                                  },
                                  {
                                    "name": "sum",
                                    "description": "Computes the sum of values for the provided field.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": null,
                                    "children": [
                                      {
                                        "name": "selectedPropertyApiName",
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
                                    "name": "collectList",
                                    "description": "Lists all values of a property up to the specified limit. The maximum supported limit is 100, by default.\n\nNOTE: A separate count aggregation should be used to determine the total count of values, to account for\na possible truncation of the returned list.\n\nIgnores objects for which a property is absent, so the returned list will contain non-null values only.\nReturns an empty list when none of the objects have values for a provided property.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": null,
                                    "children": [
                                      {
                                        "name": "selectedPropertyApiName",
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
                                        "name": "limit",
                                        "description": "Maximum number of values to collect. The maximum supported limit is 100.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "integerType",
                                          "integerType": {}
                                        },
                                        "required": true,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      }
                                    ]
                                  },
                                  {
                                    "name": "exactDistinct",
                                    "description": "Computes an exact number of distinct values for the provided field. May be slower than an approximate distinct aggregation.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": null,
                                    "children": [
                                      {
                                        "name": "selectedPropertyApiName",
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
                                    "name": "collectSet",
                                    "description": "Lists all distinct values of a property up to the specified limit. The maximum supported limit is 100.\n\nNOTE: A separate cardinality / exactCardinality aggregation should be used to determine the total count of\nvalues, to account for a possible truncation of the returned set.\n\nIgnores objects for which a property is absent, so the returned list will contain non-null values only.\nReturns an empty list when none of the objects have values for a provided property.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": null,
                                    "children": [
                                      {
                                        "name": "selectedPropertyApiName",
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
                                        "name": "limit",
                                        "description": "Maximum number of values to collect. The maximum supported limit is 100.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "integerType",
                                          "integerType": {}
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
                            "name": "negate",
                            "description": "Negates a numeric value.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "property",
                                "description": "Definition of a derived property.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "add": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "absoluteValue": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "extract": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "selection": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "negate": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "subtract": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "property": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "least": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "divide": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "multiply": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "greatest": {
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
                            "name": "subtract",
                            "description": "Subtracts the right numeric value from the left numeric value.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "left",
                                "description": "Definition of a derived property.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "add": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "absoluteValue": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "extract": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "selection": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "negate": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "subtract": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "property": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "least": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "divide": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "multiply": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "greatest": {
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
                                "name": "right",
                                "description": "Definition of a derived property.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "add": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "absoluteValue": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "extract": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "selection": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "negate": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "subtract": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "property": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "least": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "divide": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "multiply": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "greatest": {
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
                            "name": "property",
                            "description": "A property api name that references properties to query on.",
                            "generalDescription": null,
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
                            "name": "least",
                            "description": "Finds least of two or more numeric, date or timestamp values.\n",
                            "generalDescription": null,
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
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "DerivedPropertyDefinition",
                                    "listItemType": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "add": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "absoluteValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extract": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "selection": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "negate": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "subtract": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "least": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "divide": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "multiply": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "greatest": {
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
                                    "name": "DerivedPropertyDefinition",
                                    "description": "Definition of a derived property.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "add": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "absoluteValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extract": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "selection": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "negate": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "subtract": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "least": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "divide": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "multiply": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "greatest": {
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
                            "name": "divide",
                            "description": "Divides the left numeric value by the right numeric value.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "left",
                                "description": "Definition of a derived property.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "add": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "absoluteValue": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "extract": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "selection": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "negate": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "subtract": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "property": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "least": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "divide": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "multiply": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "greatest": {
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
                                "name": "right",
                                "description": "Definition of a derived property.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "add": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "absoluteValue": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "extract": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "selection": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "negate": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "subtract": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "property": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "least": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "divide": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "multiply": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "greatest": {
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
                            "name": "multiply",
                            "description": "Multiplies two or more numeric values.\n",
                            "generalDescription": null,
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
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "DerivedPropertyDefinition",
                                    "listItemType": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "add": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "absoluteValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extract": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "selection": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "negate": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "subtract": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "least": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "divide": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "multiply": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "greatest": {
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
                                    "name": "DerivedPropertyDefinition",
                                    "description": "Definition of a derived property.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "add": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "absoluteValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extract": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "selection": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "negate": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "subtract": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "least": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "divide": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "multiply": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "greatest": {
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
                            "name": "greatest",
                            "description": "Finds greatest of two or more numeric, date or timestamp values.\n",
                            "generalDescription": null,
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
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "DerivedPropertyDefinition",
                                    "listItemType": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "add": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "absoluteValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extract": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "selection": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "negate": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "subtract": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "least": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "divide": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "multiply": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "greatest": {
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
                                    "name": "DerivedPropertyDefinition",
                                    "description": "Definition of a derived property.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "add": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "absoluteValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extract": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "selection": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "negate": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "subtract": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "least": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "divide": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "multiply": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "greatest": {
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
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "interfaceLinkSearchAround",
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
                    "name": "objectSet",
                    "description": "Represents the definition of an `ObjectSet` in the `Ontology`.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "searchAround": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "static": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "intersect": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "withProperties": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "interfaceLinkSearchAround": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "subtract": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "nearestNeighbors": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "union": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "asType": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "methodInput": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "reference": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "filter": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "interfaceBase": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "asBaseObjectTypes": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "base": {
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
                    "name": "interfaceLink",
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
                  }
                ]
              },
              {
                "name": "subtract",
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
                    "name": "objectSets",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "ObjectSet",
                        "listItemType": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "searchAround": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "static": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "intersect": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "withProperties": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "interfaceLinkSearchAround": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "subtract": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "nearestNeighbors": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "union": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "asType": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "methodInput": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "reference": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "filter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "interfaceBase": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "asBaseObjectTypes": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "base": {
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
                        "name": "ObjectSet",
                        "description": "Represents the definition of an `ObjectSet` in the `Ontology`.",
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "searchAround": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "static": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "intersect": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "withProperties": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "interfaceLinkSearchAround": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "subtract": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "nearestNeighbors": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "union": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "asType": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "methodInput": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "reference": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "filter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "interfaceBase": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "asBaseObjectTypes": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "base": {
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
                "name": "nearestNeighbors",
                "description": "ObjectSet containing the top `numNeighbors` objects with `propertyIdentifier` nearest to the input vector or\ntext. This can only be performed on a property with type vector that has been configured to be searched with\napproximate nearest neighbors using a similarity function configured in the Ontology.\n\nA non-zero score for each resulting object is returned when the `orderType` in the `orderBy` field is set to\n`relevance`. Note that:\n  - Scores will not be returned if a nearestNeighbors object set is composed through union, subtraction \n    or intersection with non-nearestNeighbors object sets.\n  - If results have scores, the order of the scores will be decreasing (duplicate scores are possible).\n",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "objectSet",
                    "description": "Represents the definition of an `ObjectSet` in the `Ontology`.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "searchAround": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "static": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "intersect": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "withProperties": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "interfaceLinkSearchAround": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "subtract": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "nearestNeighbors": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "union": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "asType": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "methodInput": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "reference": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "filter": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "interfaceBase": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "asBaseObjectTypes": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "base": {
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
                    "name": "propertyIdentifier",
                    "description": "An identifier used to select properties or struct fields.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "property": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "structField": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "propertyWithLoadLevel": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "titleProperty": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "primaryKeyProperty": {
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
                        "name": "property",
                        "description": "A property api name that references properties to query on.",
                        "generalDescription": null,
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
                        "name": "structField",
                        "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                        "generalDescription": null,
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
                        "name": "propertyWithLoadLevel",
                        "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "propertyIdentifier",
                            "description": "An identifier used to select properties or struct fields.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                            "name": "loadLevel",
                            "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "applyReducersAndExtractMainValue": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "applyReducers": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "extractMainValue": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "noLoadLevel": {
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
                                "name": "applyReducersAndExtractMainValue",
                                "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "applyReducers",
                                "description": "Returns a single value of an array as configured in the ontology.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "extractMainValue",
                                "description": "Returns the main value of a struct as configured in the ontology.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "noLoadLevel",
                                "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                        "name": "titleProperty",
                        "description": "Specifies the title property of an object type which is present on all object types.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "primaryKeyProperty",
                        "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                    "name": "numNeighbors",
                    "description": "The number of objects to return. If the number of documents in the objectType is less than the provided\nvalue, all objects will be returned. This value is limited to 1 &lt;= numNeighbors &lt;= 500.\n",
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
                    "name": "similarityThreshold",
                    "description": "The similarity threshold results must be above to be included in the returned in the object set.\n0 &lt;= Threshold &lt;= 1. Where 1 is identical and 0 is least similar.\n",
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
                    "name": "query",
                    "description": "Queries support either a vector matching the embedding model defined on the property, or text that is \nautomatically embedded.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "vector": {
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
                    "required": true,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "vector",
                        "description": "The vector to search with. The vector must be of the same dimension as the vectors stored in the provided\npropertyIdentifier.\n",
                        "generalDescription": null,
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
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "double",
                                "listItemType": {
                                  "type": "numberType",
                                  "numberType": {}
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
                        "name": "text",
                        "description": "Automatically embed the text in a vector using the embedding model configured for the given propertyIdentifier.\n",
                        "generalDescription": null,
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
                      }
                    ]
                  }
                ]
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
                    "name": "objectSets",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "ObjectSet",
                        "listItemType": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "searchAround": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "static": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "intersect": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "withProperties": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "interfaceLinkSearchAround": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "subtract": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "nearestNeighbors": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "union": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "asType": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "methodInput": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "reference": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "filter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "interfaceBase": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "asBaseObjectTypes": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "base": {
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
                        "name": "ObjectSet",
                        "description": "Represents the definition of an `ObjectSet` in the `Ontology`.",
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "searchAround": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "static": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "intersect": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "withProperties": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "interfaceLinkSearchAround": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "subtract": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "nearestNeighbors": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "union": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "asType": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "methodInput": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "reference": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "filter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "interfaceBase": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "asBaseObjectTypes": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "base": {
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
                "name": "asType",
                "description": "Casts an object set to a specified object type or interface type API name. Any object whose object type does \nnot match the object type provided or implement the interface type provided will be dropped from the resulting \nobject set.\n",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "entityType",
                    "description": "An object type or interface type API name.\n",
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
                    "name": "objectSet",
                    "description": "Represents the definition of an `ObjectSet` in the `Ontology`.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "searchAround": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "static": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "intersect": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "withProperties": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "interfaceLinkSearchAround": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "subtract": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "nearestNeighbors": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "union": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "asType": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "methodInput": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "reference": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "filter": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "interfaceBase": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "asBaseObjectTypes": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "base": {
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
                "name": "methodInput",
                "description": "ObjectSet which is the root of a MethodObjectSet definition.\n\nThis feature is experimental and not yet generally available.\n",
                "generalDescription": null,
                "type": {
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
                "children": [
                  {
                    "name": "reference",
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
                "name": "filter",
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
                    "name": "objectSet",
                    "description": "Represents the definition of an `ObjectSet` in the `Ontology`.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "searchAround": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "static": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "intersect": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "withProperties": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "interfaceLinkSearchAround": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "subtract": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "nearestNeighbors": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "union": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "asType": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "methodInput": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "reference": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "filter": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "interfaceBase": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "asBaseObjectTypes": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "base": {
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
                    "name": "where",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "lt": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "doesNotIntersectBoundingBox": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "relativeDateRange": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "wildcard": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "withinDistanceOf": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "withinBoundingBox": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "not": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "intersectsBoundingBox": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "and": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "containsAllTermsInOrderPrefixLastTerm": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "gte": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "containsAllTermsInOrder": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "withinPolygon": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "intersectsPolygon": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "lte": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "or": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "in": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "doesNotIntersectPolygon": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "eq": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "containsAllTerms": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "gt": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "contains": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "regex": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "isNull": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "containsAnyTerm": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "interval": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "geoShapeV2": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "startsWith": {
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
                        "name": "lt",
                        "description": "Returns objects where the specified field is less than a value. Allows you to specify a property to query on \nby a variety of means. Either `field` or `propertyIdentifier` must be supplied, but not both.\n",
                        "generalDescription": null,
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
                            "name": "propertyIdentifier",
                            "description": "An identifier used to select properties or struct fields.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                                "name": "property",
                                "description": "A property api name that references properties to query on.",
                                "generalDescription": null,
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
                                "name": "structField",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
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
                                "name": "propertyWithLoadLevel",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "propertyIdentifier",
                                    "description": "An identifier used to select properties or struct fields.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "structField": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyWithLoadLevel": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "titleProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "primaryKeyProperty": {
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
                                    "name": "loadLevel",
                                    "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "applyReducersAndExtractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "applyReducers": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "noLoadLevel": {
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
                                        "name": "applyReducersAndExtractMainValue",
                                        "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "applyReducers",
                                        "description": "Returns a single value of an array as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "extractMainValue",
                                        "description": "Returns the main value of a struct as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "noLoadLevel",
                                        "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                                "name": "titleProperty",
                                "description": "Specifies the title property of an object type which is present on all object types.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "primaryKeyProperty",
                                "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                            "name": "value",
                            "description": "Represents the value of a property in the following format.\n\n| Type                                                                                                                      | JSON encoding                                               | Example                                                                                            |\n|---------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|----------------------------------------------------------------------------------------------------|\n| Array                                                                                                                     | array                                                       | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                    |\n| [Attachment](/docs/foundry/api/v2/ontologies-v2-resources/attachment-properties/attachment-property-basics/)              | JSON encoded `AttachmentProperty` object                    | `{\"rid\":\"ri.blobster.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"}`                       |\n| Boolean                                                                                                                   | boolean                                                     | `true`                                                                                             |\n| Byte                                                                                                                      | number                                                      | `31`                                                                                               |\n| CipherText                                                                                                                | string                                                      | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"`                                                                                                                                                                                        |        \n| Date                                                                                                                      | ISO 8601 extended local date string                         | `\"2021-05-01\"`                                                                                     |\n| Decimal                                                                                                                   | string                                                      | `\"2.718281828\"`                                                                                    |\n| Double                                                                                                                    | number                                                      | `3.14159265`                                                                                       |\n| Float                                                                                                                     | number                                                      | `3.14159265`                                                                                       |\n| GeoPoint                                                                                                                  | geojson                                                     | `{\"type\":\"Point\",\"coordinates\":[102.0,0.5]}`                                                       |\n| GeoShape                                                                                                                  | geojson                                                     | `{\"type\":\"LineString\",\"coordinates\":[[102.0,0.0],[103.0,1.0],[104.0,0.0],[105.0,1.0]]}`            |\n| Integer                                                                                                                   | number                                                      | `238940`                                                                                           |\n| Long                                                                                                                      | string                                                      | `\"58319870951433\"`                                                                                 |\n| [MediaReference](/docs/foundry/api/v2/ontologies-v2-resources/media-reference-properties/media-reference-property-basics/)| JSON encoded `MediaReference` object                        | `{\"mimeType\":\"application/pdf\",\"reference\":{\"type\":\"mediaSetViewItem\",\"mediaSetViewItem\":{\"mediaSetRid\":\"ri.mio.main.media-set.4153d42f-ca4b-4e42-8ca5-8e6aa7edb642\",\"mediaSetViewRid\":\"ri.mio.main.view.82a798ad-d637-4595-acc6-987bcf16629b\",\"mediaItemRid\":\"ri.mio.main.media-item.001ec98b-1620-4814-9e17-8e9c4e536225\"}}}`                       |\n| Secured Property Value                                                                                                    | JSON encoded `SecuredPropertyValue` object                  | `{\"value\": 10, \"propertySecurityIndex\" : 5}`                                                       |\n| Short                                                                                                                     | number                                                      | `8739`                                                                                             |\n| String                                                                                                                    | string                                                      | `\"Call me Ishmael\"`                                                                                |\n| Struct                                                                                                                    | JSON object of struct field API name -> value               | {\"firstName\": \"Alex\", \"lastName\": \"Karp\"}                                                          |\n| Timestamp                                                                                                                 | ISO 8601 extended offset date-time string in UTC zone       | `\"2021-01-04T05:00:00Z\"`                                                                           |\n| [Timeseries](/docs/foundry/api/v2/ontologies-v2-resources/time-series-properties/time-series-property-basics/)            | JSON encoded `TimeseriesProperty` object or seriesId string | `{\"seriesId\": \"wellPressureSeriesId\", \"syncRid\": ri.time-series-catalog.main.sync.04f5ac1f-91bf-44f9-a51f-4f34e06e42df\"}` or `{\"templateRid\": \"ri.codex-emu.main.template.367cac64-e53b-4653-b111-f61856a63df9\", \"templateVersion\": \"0.0.0\"}` or `\"wellPressureSeriesId\"`|                                                                           |\n| Vector                                                                                                                    | array                                                       | `[0.1, 0.3, 0.02, 0.05 , 0.8, 0.4]`                                                                |\n\nNote that for backwards compatibility, the Boolean, Byte, Double, Float, Integer, and Short types can also be encoded as JSON strings.\n",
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
                        "name": "doesNotIntersectBoundingBox",
                        "description": "Returns objects where the specified field does not intersect the bounding box provided. Allows you to specify a \nproperty to query on by a variety of means. Either `field` or `propertyIdentifier` must be supplied, but not \nboth.\n",
                        "generalDescription": null,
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
                            "name": "propertyIdentifier",
                            "description": "An identifier used to select properties or struct fields.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                                "name": "property",
                                "description": "A property api name that references properties to query on.",
                                "generalDescription": null,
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
                                "name": "structField",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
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
                                "name": "propertyWithLoadLevel",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "propertyIdentifier",
                                    "description": "An identifier used to select properties or struct fields.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "structField": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyWithLoadLevel": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "titleProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "primaryKeyProperty": {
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
                                    "name": "loadLevel",
                                    "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "applyReducersAndExtractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "applyReducers": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "noLoadLevel": {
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
                                        "name": "applyReducersAndExtractMainValue",
                                        "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "applyReducers",
                                        "description": "Returns a single value of an array as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "extractMainValue",
                                        "description": "Returns the main value of a struct as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "noLoadLevel",
                                        "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                                "name": "titleProperty",
                                "description": "Specifies the title property of an object type which is present on all object types.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "primaryKeyProperty",
                                "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                            "name": "value",
                            "description": "The top left and bottom right coordinate points that make up the bounding box.\n",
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
                                "name": "topLeft",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "Point": {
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
                                    "name": "Point",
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
                                        "name": "coordinates",
                                        "description": "GeoJSon fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "Coordinate",
                                            "listItemType": {
                                              "type": "numberType",
                                              "numberType": {}
                                            }
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": [
                                          {
                                            "name": "Coordinate",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "numberType",
                                              "numberType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": null,
                                            "children": []
                                          }
                                        ]
                                      },
                                      {
                                        "name": "bbox",
                                        "description": "A GeoJSON object MAY have a member named \"bbox\" to include\ninformation on the coordinate range for its Geometries, Features, or\nFeatureCollections. The value of the bbox member MUST be an array of\nlength 2*n where n is the number of dimensions represented in the\ncontained geometries, with all axes of the most southwesterly point\nfollowed by all axes of the more northeasterly point. The axes order\nof a bbox follows the axes order of geometries.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "Coordinate",
                                            "listItemType": {
                                              "type": "numberType",
                                              "numberType": {}
                                            }
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": [
                                          {
                                            "name": "Coordinate",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "numberType",
                                              "numberType": {}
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
                                "name": "bottomRight",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "Point": {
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
                                    "name": "Point",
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
                                        "name": "coordinates",
                                        "description": "GeoJSon fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "Coordinate",
                                            "listItemType": {
                                              "type": "numberType",
                                              "numberType": {}
                                            }
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": [
                                          {
                                            "name": "Coordinate",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "numberType",
                                              "numberType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": null,
                                            "children": []
                                          }
                                        ]
                                      },
                                      {
                                        "name": "bbox",
                                        "description": "A GeoJSON object MAY have a member named \"bbox\" to include\ninformation on the coordinate range for its Geometries, Features, or\nFeatureCollections. The value of the bbox member MUST be an array of\nlength 2*n where n is the number of dimensions represented in the\ncontained geometries, with all axes of the most southwesterly point\nfollowed by all axes of the more northeasterly point. The axes order\nof a bbox follows the axes order of geometries.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "Coordinate",
                                            "listItemType": {
                                              "type": "numberType",
                                              "numberType": {}
                                            }
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": [
                                          {
                                            "name": "Coordinate",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "numberType",
                                              "numberType": {}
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
                      },
                      {
                        "name": "relativeDateRange",
                        "description": "Returns objects where the specified date or timestamp property falls within a relative date range.\nThe bounds are calculated relative to query execution time and rounded to midnight in the specified timezone.\n",
                        "generalDescription": null,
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
                            "description": "The property API name to filter on (either field or propertyIdentifier must be provided).",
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
                            "name": "propertyIdentifier",
                            "description": "The property identifier to filter on (either field or propertyIdentifier must be provided).",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                                "name": "property",
                                "description": "A property api name that references properties to query on.",
                                "generalDescription": null,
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
                                "name": "structField",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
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
                                "name": "propertyWithLoadLevel",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "propertyIdentifier",
                                    "description": "An identifier used to select properties or struct fields.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "structField": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyWithLoadLevel": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "titleProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "primaryKeyProperty": {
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
                                    "name": "loadLevel",
                                    "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "applyReducersAndExtractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "applyReducers": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "noLoadLevel": {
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
                                        "name": "applyReducersAndExtractMainValue",
                                        "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "applyReducers",
                                        "description": "Returns a single value of an array as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "extractMainValue",
                                        "description": "Returns the main value of a struct as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "noLoadLevel",
                                        "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                                "name": "titleProperty",
                                "description": "Specifies the title property of an object type which is present on all object types.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "primaryKeyProperty",
                                "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                            "name": "relativeStartTime",
                            "description": "The lower bound relative to query time (inclusive). Negative values go into the past.\nFor example, { value: -7, timeUnit: DAY } means 7 days ago.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "relativePoint": {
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
                                "name": "relativePoint",
                                "description": "A point in time specified relative to query execution time.",
                                "generalDescription": null,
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
                                    "description": "The numeric value of the time offset. Negative values indicate the past, positive values the future.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "integerType",
                                      "integerType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "-7",
                                    "children": []
                                  },
                                  {
                                    "name": "timeUnit",
                                    "description": "The unit of time for the value.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "DAY",
                                          "WEEK",
                                          "MONTH",
                                          "YEAR"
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
                            "name": "relativeEndTime",
                            "description": "The upper bound relative to query time (exclusive). Negative values go into the past.\nFor example, { value: 1, timeUnit: MONTH } means the start of next month.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "relativePoint": {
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
                                "name": "relativePoint",
                                "description": "A point in time specified relative to query execution time.",
                                "generalDescription": null,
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
                                    "description": "The numeric value of the time offset. Negative values indicate the past, positive values the future.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "integerType",
                                      "integerType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "-7",
                                    "children": []
                                  },
                                  {
                                    "name": "timeUnit",
                                    "description": "The unit of time for the value.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "DAY",
                                          "WEEK",
                                          "MONTH",
                                          "YEAR"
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
                            "name": "timeZoneId",
                            "description": "Time zone ID for midnight calculation (e.g., \"America/New_York\", \"Europe/London\", \"Etc/UTC\").\nSee https://en.wikipedia.org/wiki/List_of_tz_database_time_zones for valid values.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "America/New_York",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "wildcard",
                        "description": "Returns objects where the specified field matches the wildcard pattern provided.\nEither `field` or `propertyIdentifier` can be supplied, but not both.\n",
                        "generalDescription": null,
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
                            "name": "propertyIdentifier",
                            "description": "An identifier used to select properties or struct fields.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                                "name": "property",
                                "description": "A property api name that references properties to query on.",
                                "generalDescription": null,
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
                                "name": "structField",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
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
                                "name": "propertyWithLoadLevel",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "propertyIdentifier",
                                    "description": "An identifier used to select properties or struct fields.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "structField": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyWithLoadLevel": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "titleProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "primaryKeyProperty": {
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
                                    "name": "loadLevel",
                                    "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "applyReducersAndExtractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "applyReducers": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "noLoadLevel": {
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
                                        "name": "applyReducersAndExtractMainValue",
                                        "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "applyReducers",
                                        "description": "Returns a single value of an array as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "extractMainValue",
                                        "description": "Returns the main value of a struct as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "noLoadLevel",
                                        "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                                "name": "titleProperty",
                                "description": "Specifies the title property of an object type which is present on all object types.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "primaryKeyProperty",
                                "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                            "name": "value",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "fo*o",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "withinDistanceOf",
                        "description": "Returns objects where the specified field contains a point within the distance provided of the center point.\nAllows you to specify a property to query on by a variety of means. Either `field` or `propertyIdentifier` \nmust be supplied, but not both.\n",
                        "generalDescription": null,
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
                            "name": "propertyIdentifier",
                            "description": "An identifier used to select properties or struct fields.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                                "name": "property",
                                "description": "A property api name that references properties to query on.",
                                "generalDescription": null,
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
                                "name": "structField",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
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
                                "name": "propertyWithLoadLevel",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "propertyIdentifier",
                                    "description": "An identifier used to select properties or struct fields.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "structField": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyWithLoadLevel": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "titleProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "primaryKeyProperty": {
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
                                    "name": "loadLevel",
                                    "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "applyReducersAndExtractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "applyReducers": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "noLoadLevel": {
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
                                        "name": "applyReducersAndExtractMainValue",
                                        "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "applyReducers",
                                        "description": "Returns a single value of an array as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "extractMainValue",
                                        "description": "Returns the main value of a struct as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "noLoadLevel",
                                        "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                                "name": "titleProperty",
                                "description": "Specifies the title property of an object type which is present on all object types.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "primaryKeyProperty",
                                "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                            "name": "value",
                            "description": "The coordinate point to use as the center of the distance query.\n",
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
                                "name": "center",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "Point": {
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
                                    "name": "Point",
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
                                        "name": "coordinates",
                                        "description": "GeoJSon fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "Coordinate",
                                            "listItemType": {
                                              "type": "numberType",
                                              "numberType": {}
                                            }
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": [
                                          {
                                            "name": "Coordinate",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "numberType",
                                              "numberType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": null,
                                            "children": []
                                          }
                                        ]
                                      },
                                      {
                                        "name": "bbox",
                                        "description": "A GeoJSON object MAY have a member named \"bbox\" to include\ninformation on the coordinate range for its Geometries, Features, or\nFeatureCollections. The value of the bbox member MUST be an array of\nlength 2*n where n is the number of dimensions represented in the\ncontained geometries, with all axes of the most southwesterly point\nfollowed by all axes of the more northeasterly point. The axes order\nof a bbox follows the axes order of geometries.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "Coordinate",
                                            "listItemType": {
                                              "type": "numberType",
                                              "numberType": {}
                                            }
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": [
                                          {
                                            "name": "Coordinate",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "numberType",
                                              "numberType": {}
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
                                "name": "distance",
                                "description": "A measurement of distance.",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "numberType",
                                      "numberType": {}
                                    },
                                    "required": true,
                                    "format": {
                                      "type": "doubleFormat",
                                      "doubleFormat": {}
                                    },
                                    "example": "10.0",
                                    "children": []
                                  },
                                  {
                                    "name": "unit",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "MILLIMETERS",
                                          "CENTIMETERS",
                                          "METERS",
                                          "KILOMETERS",
                                          "INCHES",
                                          "FEET",
                                          "YARDS",
                                          "MILES",
                                          "NAUTICAL_MILES"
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
                        "name": "withinBoundingBox",
                        "description": "Returns objects where the specified field contains a point within the bounding box provided. Allows you to \nspecify a property to query on by a variety of means. Either `field` or `propertyIdentifier` must be supplied, \nbut not both.\n",
                        "generalDescription": null,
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
                            "name": "propertyIdentifier",
                            "description": "An identifier used to select properties or struct fields.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                                "name": "property",
                                "description": "A property api name that references properties to query on.",
                                "generalDescription": null,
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
                                "name": "structField",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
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
                                "name": "propertyWithLoadLevel",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "propertyIdentifier",
                                    "description": "An identifier used to select properties or struct fields.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "structField": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyWithLoadLevel": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "titleProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "primaryKeyProperty": {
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
                                    "name": "loadLevel",
                                    "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "applyReducersAndExtractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "applyReducers": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "noLoadLevel": {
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
                                        "name": "applyReducersAndExtractMainValue",
                                        "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "applyReducers",
                                        "description": "Returns a single value of an array as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "extractMainValue",
                                        "description": "Returns the main value of a struct as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "noLoadLevel",
                                        "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                                "name": "titleProperty",
                                "description": "Specifies the title property of an object type which is present on all object types.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "primaryKeyProperty",
                                "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                            "name": "value",
                            "description": "The top left and bottom right coordinate points that make up the bounding box.\n",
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
                                "name": "topLeft",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "Point": {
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
                                    "name": "Point",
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
                                        "name": "coordinates",
                                        "description": "GeoJSon fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "Coordinate",
                                            "listItemType": {
                                              "type": "numberType",
                                              "numberType": {}
                                            }
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": [
                                          {
                                            "name": "Coordinate",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "numberType",
                                              "numberType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": null,
                                            "children": []
                                          }
                                        ]
                                      },
                                      {
                                        "name": "bbox",
                                        "description": "A GeoJSON object MAY have a member named \"bbox\" to include\ninformation on the coordinate range for its Geometries, Features, or\nFeatureCollections. The value of the bbox member MUST be an array of\nlength 2*n where n is the number of dimensions represented in the\ncontained geometries, with all axes of the most southwesterly point\nfollowed by all axes of the more northeasterly point. The axes order\nof a bbox follows the axes order of geometries.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "Coordinate",
                                            "listItemType": {
                                              "type": "numberType",
                                              "numberType": {}
                                            }
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": [
                                          {
                                            "name": "Coordinate",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "numberType",
                                              "numberType": {}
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
                                "name": "bottomRight",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "Point": {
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
                                    "name": "Point",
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
                                        "name": "coordinates",
                                        "description": "GeoJSon fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "Coordinate",
                                            "listItemType": {
                                              "type": "numberType",
                                              "numberType": {}
                                            }
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": [
                                          {
                                            "name": "Coordinate",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "numberType",
                                              "numberType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": null,
                                            "children": []
                                          }
                                        ]
                                      },
                                      {
                                        "name": "bbox",
                                        "description": "A GeoJSON object MAY have a member named \"bbox\" to include\ninformation on the coordinate range for its Geometries, Features, or\nFeatureCollections. The value of the bbox member MUST be an array of\nlength 2*n where n is the number of dimensions represented in the\ncontained geometries, with all axes of the most southwesterly point\nfollowed by all axes of the more northeasterly point. The axes order\nof a bbox follows the axes order of geometries.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "Coordinate",
                                            "listItemType": {
                                              "type": "numberType",
                                              "numberType": {}
                                            }
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": [
                                          {
                                            "name": "Coordinate",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "numberType",
                                              "numberType": {}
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
                      },
                      {
                        "name": "not",
                        "description": "Returns objects where the query is not satisfied.",
                        "generalDescription": null,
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
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "lt": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "doesNotIntersectBoundingBox": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "relativeDateRange": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "wildcard": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "withinDistanceOf": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "withinBoundingBox": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "not": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "intersectsBoundingBox": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "and": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "containsAllTermsInOrderPrefixLastTerm": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "gte": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "containsAllTermsInOrder": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "withinPolygon": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "intersectsPolygon": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "lte": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "or": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "in": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "doesNotIntersectPolygon": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "eq": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "containsAllTerms": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "gt": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "contains": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "regex": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "isNull": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "containsAnyTerm": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "interval": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "geoShapeV2": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "startsWith": {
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
                        "name": "intersectsBoundingBox",
                        "description": "Returns objects where the specified field intersects the bounding box provided. Allows you to specify a property \nto query on by a variety of means. Either `field` or `propertyIdentifier` must be supplied, but not both.\n",
                        "generalDescription": null,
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
                            "name": "propertyIdentifier",
                            "description": "An identifier used to select properties or struct fields.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                                "name": "property",
                                "description": "A property api name that references properties to query on.",
                                "generalDescription": null,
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
                                "name": "structField",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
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
                                "name": "propertyWithLoadLevel",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "propertyIdentifier",
                                    "description": "An identifier used to select properties or struct fields.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "structField": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyWithLoadLevel": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "titleProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "primaryKeyProperty": {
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
                                    "name": "loadLevel",
                                    "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "applyReducersAndExtractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "applyReducers": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "noLoadLevel": {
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
                                        "name": "applyReducersAndExtractMainValue",
                                        "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "applyReducers",
                                        "description": "Returns a single value of an array as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "extractMainValue",
                                        "description": "Returns the main value of a struct as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "noLoadLevel",
                                        "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                                "name": "titleProperty",
                                "description": "Specifies the title property of an object type which is present on all object types.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "primaryKeyProperty",
                                "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                            "name": "value",
                            "description": "The top left and bottom right coordinate points that make up the bounding box.\n",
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
                                "name": "topLeft",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "Point": {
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
                                    "name": "Point",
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
                                        "name": "coordinates",
                                        "description": "GeoJSon fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "Coordinate",
                                            "listItemType": {
                                              "type": "numberType",
                                              "numberType": {}
                                            }
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": [
                                          {
                                            "name": "Coordinate",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "numberType",
                                              "numberType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": null,
                                            "children": []
                                          }
                                        ]
                                      },
                                      {
                                        "name": "bbox",
                                        "description": "A GeoJSON object MAY have a member named \"bbox\" to include\ninformation on the coordinate range for its Geometries, Features, or\nFeatureCollections. The value of the bbox member MUST be an array of\nlength 2*n where n is the number of dimensions represented in the\ncontained geometries, with all axes of the most southwesterly point\nfollowed by all axes of the more northeasterly point. The axes order\nof a bbox follows the axes order of geometries.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "Coordinate",
                                            "listItemType": {
                                              "type": "numberType",
                                              "numberType": {}
                                            }
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": [
                                          {
                                            "name": "Coordinate",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "numberType",
                                              "numberType": {}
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
                                "name": "bottomRight",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "Point": {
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
                                    "name": "Point",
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
                                        "name": "coordinates",
                                        "description": "GeoJSon fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "Coordinate",
                                            "listItemType": {
                                              "type": "numberType",
                                              "numberType": {}
                                            }
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": [
                                          {
                                            "name": "Coordinate",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "numberType",
                                              "numberType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": null,
                                            "children": []
                                          }
                                        ]
                                      },
                                      {
                                        "name": "bbox",
                                        "description": "A GeoJSON object MAY have a member named \"bbox\" to include\ninformation on the coordinate range for its Geometries, Features, or\nFeatureCollections. The value of the bbox member MUST be an array of\nlength 2*n where n is the number of dimensions represented in the\ncontained geometries, with all axes of the most southwesterly point\nfollowed by all axes of the more northeasterly point. The axes order\nof a bbox follows the axes order of geometries.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "Coordinate",
                                            "listItemType": {
                                              "type": "numberType",
                                              "numberType": {}
                                            }
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": [
                                          {
                                            "name": "Coordinate",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "numberType",
                                              "numberType": {}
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
                      },
                      {
                        "name": "and",
                        "description": "Returns objects where every query is satisfied.",
                        "generalDescription": null,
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
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "SearchJsonQueryV2",
                                "listItemType": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "lt": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "doesNotIntersectBoundingBox": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "relativeDateRange": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "wildcard": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "withinDistanceOf": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "withinBoundingBox": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "not": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "intersectsBoundingBox": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "and": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "containsAllTermsInOrderPrefixLastTerm": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "gte": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "containsAllTermsInOrder": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "withinPolygon": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "intersectsPolygon": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "lte": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "or": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "in": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "doesNotIntersectPolygon": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "eq": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "containsAllTerms": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "gt": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "contains": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "regex": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "isNull": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "containsAnyTerm": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "interval": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "geoShapeV2": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "startsWith": {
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
                                "name": "SearchJsonQueryV2",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "lt": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "doesNotIntersectBoundingBox": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "relativeDateRange": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "wildcard": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "withinDistanceOf": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "withinBoundingBox": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "not": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "intersectsBoundingBox": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "and": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "containsAllTermsInOrderPrefixLastTerm": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "gte": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "containsAllTermsInOrder": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "withinPolygon": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "intersectsPolygon": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "lte": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "or": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "in": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "doesNotIntersectPolygon": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "eq": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "containsAllTerms": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "gt": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "contains": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "regex": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "isNull": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "containsAnyTerm": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "interval": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "geoShapeV2": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "startsWith": {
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
                        "name": "containsAllTermsInOrderPrefixLastTerm",
                        "description": "Returns objects where the specified field contains all of the terms in the order provided, \nbut they do have to be adjacent to each other.\nThe last term can be a partial prefix match. Allows you to specify a property to query on\nby a variety of means. Either `field` or `propertyIdentifier` can be supplied, but not both.\n",
                        "generalDescription": null,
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
                            "name": "propertyIdentifier",
                            "description": "An identifier used to select properties or struct fields.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                                "name": "property",
                                "description": "A property api name that references properties to query on.",
                                "generalDescription": null,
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
                                "name": "structField",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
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
                                "name": "propertyWithLoadLevel",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "propertyIdentifier",
                                    "description": "An identifier used to select properties or struct fields.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "structField": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyWithLoadLevel": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "titleProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "primaryKeyProperty": {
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
                                    "name": "loadLevel",
                                    "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "applyReducersAndExtractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "applyReducers": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "noLoadLevel": {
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
                                        "name": "applyReducersAndExtractMainValue",
                                        "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "applyReducers",
                                        "description": "Returns a single value of an array as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "extractMainValue",
                                        "description": "Returns the main value of a struct as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "noLoadLevel",
                                        "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                                "name": "titleProperty",
                                "description": "Specifies the title property of an object type which is present on all object types.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "primaryKeyProperty",
                                "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                            "name": "analyzerSelection",
                            "description": "Selects the analyzed field variant used for full-text and phrase queries.\n\nThe base analyzer searches the field using the analyzer it was indexed with. The base analyzer is used when the\noptional `analyzerSelection` is omitted.\nThe phonetic analyzer searches the field's phonetic indexing to match similar-sounding terms.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "BASE_ANALYZER",
                                  "PHONETIC_ANALYZER"
                                ]
                              }
                            },
                            "required": false,
                            "format": null,
                            "example": "",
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
                            "example": "foo bar",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "gte",
                        "description": "Returns objects where the specified field is greater than or equal to a value. Allows you to specify a property \nto query on by a variety of means. Either `field` or `propertyIdentifier` must be supplied, but not both.\n",
                        "generalDescription": null,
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
                            "name": "propertyIdentifier",
                            "description": "An identifier used to select properties or struct fields.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                                "name": "property",
                                "description": "A property api name that references properties to query on.",
                                "generalDescription": null,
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
                                "name": "structField",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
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
                                "name": "propertyWithLoadLevel",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "propertyIdentifier",
                                    "description": "An identifier used to select properties or struct fields.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "structField": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyWithLoadLevel": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "titleProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "primaryKeyProperty": {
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
                                    "name": "loadLevel",
                                    "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "applyReducersAndExtractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "applyReducers": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "noLoadLevel": {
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
                                        "name": "applyReducersAndExtractMainValue",
                                        "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "applyReducers",
                                        "description": "Returns a single value of an array as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "extractMainValue",
                                        "description": "Returns the main value of a struct as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "noLoadLevel",
                                        "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                                "name": "titleProperty",
                                "description": "Specifies the title property of an object type which is present on all object types.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "primaryKeyProperty",
                                "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                            "name": "value",
                            "description": "Represents the value of a property in the following format.\n\n| Type                                                                                                                      | JSON encoding                                               | Example                                                                                            |\n|---------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|----------------------------------------------------------------------------------------------------|\n| Array                                                                                                                     | array                                                       | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                    |\n| [Attachment](/docs/foundry/api/v2/ontologies-v2-resources/attachment-properties/attachment-property-basics/)              | JSON encoded `AttachmentProperty` object                    | `{\"rid\":\"ri.blobster.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"}`                       |\n| Boolean                                                                                                                   | boolean                                                     | `true`                                                                                             |\n| Byte                                                                                                                      | number                                                      | `31`                                                                                               |\n| CipherText                                                                                                                | string                                                      | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"`                                                                                                                                                                                        |        \n| Date                                                                                                                      | ISO 8601 extended local date string                         | `\"2021-05-01\"`                                                                                     |\n| Decimal                                                                                                                   | string                                                      | `\"2.718281828\"`                                                                                    |\n| Double                                                                                                                    | number                                                      | `3.14159265`                                                                                       |\n| Float                                                                                                                     | number                                                      | `3.14159265`                                                                                       |\n| GeoPoint                                                                                                                  | geojson                                                     | `{\"type\":\"Point\",\"coordinates\":[102.0,0.5]}`                                                       |\n| GeoShape                                                                                                                  | geojson                                                     | `{\"type\":\"LineString\",\"coordinates\":[[102.0,0.0],[103.0,1.0],[104.0,0.0],[105.0,1.0]]}`            |\n| Integer                                                                                                                   | number                                                      | `238940`                                                                                           |\n| Long                                                                                                                      | string                                                      | `\"58319870951433\"`                                                                                 |\n| [MediaReference](/docs/foundry/api/v2/ontologies-v2-resources/media-reference-properties/media-reference-property-basics/)| JSON encoded `MediaReference` object                        | `{\"mimeType\":\"application/pdf\",\"reference\":{\"type\":\"mediaSetViewItem\",\"mediaSetViewItem\":{\"mediaSetRid\":\"ri.mio.main.media-set.4153d42f-ca4b-4e42-8ca5-8e6aa7edb642\",\"mediaSetViewRid\":\"ri.mio.main.view.82a798ad-d637-4595-acc6-987bcf16629b\",\"mediaItemRid\":\"ri.mio.main.media-item.001ec98b-1620-4814-9e17-8e9c4e536225\"}}}`                       |\n| Secured Property Value                                                                                                    | JSON encoded `SecuredPropertyValue` object                  | `{\"value\": 10, \"propertySecurityIndex\" : 5}`                                                       |\n| Short                                                                                                                     | number                                                      | `8739`                                                                                             |\n| String                                                                                                                    | string                                                      | `\"Call me Ishmael\"`                                                                                |\n| Struct                                                                                                                    | JSON object of struct field API name -> value               | {\"firstName\": \"Alex\", \"lastName\": \"Karp\"}                                                          |\n| Timestamp                                                                                                                 | ISO 8601 extended offset date-time string in UTC zone       | `\"2021-01-04T05:00:00Z\"`                                                                           |\n| [Timeseries](/docs/foundry/api/v2/ontologies-v2-resources/time-series-properties/time-series-property-basics/)            | JSON encoded `TimeseriesProperty` object or seriesId string | `{\"seriesId\": \"wellPressureSeriesId\", \"syncRid\": ri.time-series-catalog.main.sync.04f5ac1f-91bf-44f9-a51f-4f34e06e42df\"}` or `{\"templateRid\": \"ri.codex-emu.main.template.367cac64-e53b-4653-b111-f61856a63df9\", \"templateVersion\": \"0.0.0\"}` or `\"wellPressureSeriesId\"`|                                                                           |\n| Vector                                                                                                                    | array                                                       | `[0.1, 0.3, 0.02, 0.05 , 0.8, 0.4]`                                                                |\n\nNote that for backwards compatibility, the Boolean, Byte, Double, Float, Integer, and Short types can also be encoded as JSON strings.\n",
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
                        "name": "containsAllTermsInOrder",
                        "description": "Returns objects where the specified field contains all of the terms in the order provided,\nbut they do have to be adjacent to each other. Allows you to specify a property to query on\nby a variety of means. Either `field` or `propertyIdentifier` must be supplied, but not both.\n",
                        "generalDescription": null,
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
                            "name": "propertyIdentifier",
                            "description": "An identifier used to select properties or struct fields.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                                "name": "property",
                                "description": "A property api name that references properties to query on.",
                                "generalDescription": null,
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
                                "name": "structField",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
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
                                "name": "propertyWithLoadLevel",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "propertyIdentifier",
                                    "description": "An identifier used to select properties or struct fields.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "structField": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyWithLoadLevel": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "titleProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "primaryKeyProperty": {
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
                                    "name": "loadLevel",
                                    "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "applyReducersAndExtractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "applyReducers": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "noLoadLevel": {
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
                                        "name": "applyReducersAndExtractMainValue",
                                        "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "applyReducers",
                                        "description": "Returns a single value of an array as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "extractMainValue",
                                        "description": "Returns the main value of a struct as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "noLoadLevel",
                                        "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                                "name": "titleProperty",
                                "description": "Specifies the title property of an object type which is present on all object types.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "primaryKeyProperty",
                                "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                            "name": "analyzerSelection",
                            "description": "Selects the analyzed field variant used for full-text and phrase queries.\n\nThe base analyzer searches the field using the analyzer it was indexed with. The base analyzer is used when the\noptional `analyzerSelection` is omitted.\nThe phonetic analyzer searches the field's phonetic indexing to match similar-sounding terms.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "BASE_ANALYZER",
                                  "PHONETIC_ANALYZER"
                                ]
                              }
                            },
                            "required": false,
                            "format": null,
                            "example": "",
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
                            "example": "foo bar",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "withinPolygon",
                        "description": "Returns objects where the specified field contains a point within the polygon provided. Allows you to specify a \nproperty to query on by a variety of means. Either `field` or `propertyIdentifier` must be supplied, but not \nboth.\n",
                        "generalDescription": null,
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
                            "name": "propertyIdentifier",
                            "description": "An identifier used to select properties or struct fields.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                                "name": "property",
                                "description": "A property api name that references properties to query on.",
                                "generalDescription": null,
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
                                "name": "structField",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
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
                                "name": "propertyWithLoadLevel",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "propertyIdentifier",
                                    "description": "An identifier used to select properties or struct fields.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "structField": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyWithLoadLevel": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "titleProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "primaryKeyProperty": {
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
                                    "name": "loadLevel",
                                    "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "applyReducersAndExtractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "applyReducers": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "noLoadLevel": {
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
                                        "name": "applyReducersAndExtractMainValue",
                                        "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "applyReducers",
                                        "description": "Returns a single value of an array as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "extractMainValue",
                                        "description": "Returns the main value of a struct as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "noLoadLevel",
                                        "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                                "name": "titleProperty",
                                "description": "Specifies the title property of an object type which is present on all object types.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "primaryKeyProperty",
                                "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                            "name": "value",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "Polygon": {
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
                                "name": "Polygon",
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
                                    "name": "coordinates",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "LinearRing",
                                        "listItemType": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "Position",
                                            "listItemType": {
                                              "type": "listType",
                                              "listType": {
                                                "listItemAlias": "Coordinate",
                                                "listItemType": {
                                                  "type": "numberType",
                                                  "numberType": {}
                                                }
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
                                        "name": "LinearRing",
                                        "description": "A linear ring is a closed LineString with four or more positions.\n\nThe first and last positions are equivalent, and they MUST contain\nidentical values; their representation SHOULD also be identical.\n\nA linear ring is the boundary of a surface or the boundary of a hole in\na surface.\n\nA linear ring MUST follow the right-hand rule with respect to the area\nit bounds, i.e., exterior rings are counterclockwise, and holes are\nclockwise.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "Position",
                                            "listItemType": {
                                              "type": "listType",
                                              "listType": {
                                                "listItemAlias": "Coordinate",
                                                "listItemType": {
                                                  "type": "numberType",
                                                  "numberType": {}
                                                }
                                              }
                                            }
                                          }
                                        },
                                        "required": true,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "Position",
                                            "description": "GeoJSon fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "listType",
                                              "listType": {
                                                "listItemAlias": "Coordinate",
                                                "listItemType": {
                                                  "type": "numberType",
                                                  "numberType": {}
                                                }
                                              }
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": null,
                                            "children": [
                                              {
                                                "name": "Coordinate",
                                                "description": null,
                                                "generalDescription": null,
                                                "type": {
                                                  "type": "numberType",
                                                  "numberType": {}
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
                                    "name": "bbox",
                                    "description": "A GeoJSON object MAY have a member named \"bbox\" to include\ninformation on the coordinate range for its Geometries, Features, or\nFeatureCollections. The value of the bbox member MUST be an array of\nlength 2*n where n is the number of dimensions represented in the\ncontained geometries, with all axes of the most southwesterly point\nfollowed by all axes of the more northeasterly point. The axes order\nof a bbox follows the axes order of geometries.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "Coordinate",
                                        "listItemType": {
                                          "type": "numberType",
                                          "numberType": {}
                                        }
                                      }
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "",
                                    "children": [
                                      {
                                        "name": "Coordinate",
                                        "description": null,
                                        "generalDescription": null,
                                        "type": {
                                          "type": "numberType",
                                          "numberType": {}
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
                        "name": "intersectsPolygon",
                        "description": "Returns objects where the specified field intersects the polygon provided. Allows you to specify a property to \nquery on by a variety of means. Either `field` or `propertyIdentifier` must be supplied, but not both.\n",
                        "generalDescription": null,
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
                            "name": "propertyIdentifier",
                            "description": "An identifier used to select properties or struct fields.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                                "name": "property",
                                "description": "A property api name that references properties to query on.",
                                "generalDescription": null,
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
                                "name": "structField",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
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
                                "name": "propertyWithLoadLevel",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "propertyIdentifier",
                                    "description": "An identifier used to select properties or struct fields.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "structField": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyWithLoadLevel": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "titleProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "primaryKeyProperty": {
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
                                    "name": "loadLevel",
                                    "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "applyReducersAndExtractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "applyReducers": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "noLoadLevel": {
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
                                        "name": "applyReducersAndExtractMainValue",
                                        "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "applyReducers",
                                        "description": "Returns a single value of an array as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "extractMainValue",
                                        "description": "Returns the main value of a struct as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "noLoadLevel",
                                        "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                                "name": "titleProperty",
                                "description": "Specifies the title property of an object type which is present on all object types.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "primaryKeyProperty",
                                "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                            "name": "value",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "Polygon": {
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
                                "name": "Polygon",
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
                                    "name": "coordinates",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "LinearRing",
                                        "listItemType": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "Position",
                                            "listItemType": {
                                              "type": "listType",
                                              "listType": {
                                                "listItemAlias": "Coordinate",
                                                "listItemType": {
                                                  "type": "numberType",
                                                  "numberType": {}
                                                }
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
                                        "name": "LinearRing",
                                        "description": "A linear ring is a closed LineString with four or more positions.\n\nThe first and last positions are equivalent, and they MUST contain\nidentical values; their representation SHOULD also be identical.\n\nA linear ring is the boundary of a surface or the boundary of a hole in\na surface.\n\nA linear ring MUST follow the right-hand rule with respect to the area\nit bounds, i.e., exterior rings are counterclockwise, and holes are\nclockwise.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "Position",
                                            "listItemType": {
                                              "type": "listType",
                                              "listType": {
                                                "listItemAlias": "Coordinate",
                                                "listItemType": {
                                                  "type": "numberType",
                                                  "numberType": {}
                                                }
                                              }
                                            }
                                          }
                                        },
                                        "required": true,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "Position",
                                            "description": "GeoJSon fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "listType",
                                              "listType": {
                                                "listItemAlias": "Coordinate",
                                                "listItemType": {
                                                  "type": "numberType",
                                                  "numberType": {}
                                                }
                                              }
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": null,
                                            "children": [
                                              {
                                                "name": "Coordinate",
                                                "description": null,
                                                "generalDescription": null,
                                                "type": {
                                                  "type": "numberType",
                                                  "numberType": {}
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
                                    "name": "bbox",
                                    "description": "A GeoJSON object MAY have a member named \"bbox\" to include\ninformation on the coordinate range for its Geometries, Features, or\nFeatureCollections. The value of the bbox member MUST be an array of\nlength 2*n where n is the number of dimensions represented in the\ncontained geometries, with all axes of the most southwesterly point\nfollowed by all axes of the more northeasterly point. The axes order\nof a bbox follows the axes order of geometries.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "Coordinate",
                                        "listItemType": {
                                          "type": "numberType",
                                          "numberType": {}
                                        }
                                      }
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "",
                                    "children": [
                                      {
                                        "name": "Coordinate",
                                        "description": null,
                                        "generalDescription": null,
                                        "type": {
                                          "type": "numberType",
                                          "numberType": {}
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
                        "name": "lte",
                        "description": "Returns objects where the specified field is less than or equal to a value. Allows you to specify a property to \nquery on by a variety of means. Either `field` or `propertyIdentifier` must be supplied, but not both.\n",
                        "generalDescription": null,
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
                            "name": "propertyIdentifier",
                            "description": "An identifier used to select properties or struct fields.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                                "name": "property",
                                "description": "A property api name that references properties to query on.",
                                "generalDescription": null,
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
                                "name": "structField",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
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
                                "name": "propertyWithLoadLevel",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "propertyIdentifier",
                                    "description": "An identifier used to select properties or struct fields.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "structField": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyWithLoadLevel": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "titleProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "primaryKeyProperty": {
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
                                    "name": "loadLevel",
                                    "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "applyReducersAndExtractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "applyReducers": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "noLoadLevel": {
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
                                        "name": "applyReducersAndExtractMainValue",
                                        "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "applyReducers",
                                        "description": "Returns a single value of an array as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "extractMainValue",
                                        "description": "Returns the main value of a struct as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "noLoadLevel",
                                        "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                                "name": "titleProperty",
                                "description": "Specifies the title property of an object type which is present on all object types.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "primaryKeyProperty",
                                "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                            "name": "value",
                            "description": "Represents the value of a property in the following format.\n\n| Type                                                                                                                      | JSON encoding                                               | Example                                                                                            |\n|---------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|----------------------------------------------------------------------------------------------------|\n| Array                                                                                                                     | array                                                       | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                    |\n| [Attachment](/docs/foundry/api/v2/ontologies-v2-resources/attachment-properties/attachment-property-basics/)              | JSON encoded `AttachmentProperty` object                    | `{\"rid\":\"ri.blobster.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"}`                       |\n| Boolean                                                                                                                   | boolean                                                     | `true`                                                                                             |\n| Byte                                                                                                                      | number                                                      | `31`                                                                                               |\n| CipherText                                                                                                                | string                                                      | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"`                                                                                                                                                                                        |        \n| Date                                                                                                                      | ISO 8601 extended local date string                         | `\"2021-05-01\"`                                                                                     |\n| Decimal                                                                                                                   | string                                                      | `\"2.718281828\"`                                                                                    |\n| Double                                                                                                                    | number                                                      | `3.14159265`                                                                                       |\n| Float                                                                                                                     | number                                                      | `3.14159265`                                                                                       |\n| GeoPoint                                                                                                                  | geojson                                                     | `{\"type\":\"Point\",\"coordinates\":[102.0,0.5]}`                                                       |\n| GeoShape                                                                                                                  | geojson                                                     | `{\"type\":\"LineString\",\"coordinates\":[[102.0,0.0],[103.0,1.0],[104.0,0.0],[105.0,1.0]]}`            |\n| Integer                                                                                                                   | number                                                      | `238940`                                                                                           |\n| Long                                                                                                                      | string                                                      | `\"58319870951433\"`                                                                                 |\n| [MediaReference](/docs/foundry/api/v2/ontologies-v2-resources/media-reference-properties/media-reference-property-basics/)| JSON encoded `MediaReference` object                        | `{\"mimeType\":\"application/pdf\",\"reference\":{\"type\":\"mediaSetViewItem\",\"mediaSetViewItem\":{\"mediaSetRid\":\"ri.mio.main.media-set.4153d42f-ca4b-4e42-8ca5-8e6aa7edb642\",\"mediaSetViewRid\":\"ri.mio.main.view.82a798ad-d637-4595-acc6-987bcf16629b\",\"mediaItemRid\":\"ri.mio.main.media-item.001ec98b-1620-4814-9e17-8e9c4e536225\"}}}`                       |\n| Secured Property Value                                                                                                    | JSON encoded `SecuredPropertyValue` object                  | `{\"value\": 10, \"propertySecurityIndex\" : 5}`                                                       |\n| Short                                                                                                                     | number                                                      | `8739`                                                                                             |\n| String                                                                                                                    | string                                                      | `\"Call me Ishmael\"`                                                                                |\n| Struct                                                                                                                    | JSON object of struct field API name -> value               | {\"firstName\": \"Alex\", \"lastName\": \"Karp\"}                                                          |\n| Timestamp                                                                                                                 | ISO 8601 extended offset date-time string in UTC zone       | `\"2021-01-04T05:00:00Z\"`                                                                           |\n| [Timeseries](/docs/foundry/api/v2/ontologies-v2-resources/time-series-properties/time-series-property-basics/)            | JSON encoded `TimeseriesProperty` object or seriesId string | `{\"seriesId\": \"wellPressureSeriesId\", \"syncRid\": ri.time-series-catalog.main.sync.04f5ac1f-91bf-44f9-a51f-4f34e06e42df\"}` or `{\"templateRid\": \"ri.codex-emu.main.template.367cac64-e53b-4653-b111-f61856a63df9\", \"templateVersion\": \"0.0.0\"}` or `\"wellPressureSeriesId\"`|                                                                           |\n| Vector                                                                                                                    | array                                                       | `[0.1, 0.3, 0.02, 0.05 , 0.8, 0.4]`                                                                |\n\nNote that for backwards compatibility, the Boolean, Byte, Double, Float, Integer, and Short types can also be encoded as JSON strings.\n",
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
                        "name": "or",
                        "description": "Returns objects where at least 1 query is satisfied.",
                        "generalDescription": null,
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
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "SearchJsonQueryV2",
                                "listItemType": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "lt": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "doesNotIntersectBoundingBox": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "relativeDateRange": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "wildcard": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "withinDistanceOf": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "withinBoundingBox": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "not": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "intersectsBoundingBox": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "and": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "containsAllTermsInOrderPrefixLastTerm": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "gte": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "containsAllTermsInOrder": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "withinPolygon": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "intersectsPolygon": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "lte": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "or": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "in": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "doesNotIntersectPolygon": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "eq": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "containsAllTerms": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "gt": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "contains": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "regex": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "isNull": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "containsAnyTerm": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "interval": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "geoShapeV2": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "startsWith": {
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
                                "name": "SearchJsonQueryV2",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "lt": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "doesNotIntersectBoundingBox": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "relativeDateRange": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "wildcard": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "withinDistanceOf": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "withinBoundingBox": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "not": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "intersectsBoundingBox": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "and": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "containsAllTermsInOrderPrefixLastTerm": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "gte": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "containsAllTermsInOrder": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "withinPolygon": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "intersectsPolygon": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "lte": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "or": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "in": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "doesNotIntersectPolygon": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "eq": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "containsAllTerms": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "gt": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "contains": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "regex": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "isNull": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "containsAnyTerm": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "interval": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "geoShapeV2": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "startsWith": {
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
                        "name": "in",
                        "description": "Returns objects where the specified field equals any of the provided values. Allows you to\nspecify a property to query on by a variety of means. If an empty array is provided as the value, then the filter will match all objects\nin the object set. Either `field` or `propertyIdentifier` must be supplied, but not both.\n\nFor string properties, full term matching only works when **Selectable** is enabled for the property in Ontology Manager.\n",
                        "generalDescription": null,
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
                            "name": "propertyIdentifier",
                            "description": "An identifier used to select properties or struct fields.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                                "name": "property",
                                "description": "A property api name that references properties to query on.",
                                "generalDescription": null,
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
                                "name": "structField",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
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
                                "name": "propertyWithLoadLevel",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "propertyIdentifier",
                                    "description": "An identifier used to select properties or struct fields.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "structField": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyWithLoadLevel": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "titleProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "primaryKeyProperty": {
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
                                    "name": "loadLevel",
                                    "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "applyReducersAndExtractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "applyReducers": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "noLoadLevel": {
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
                                        "name": "applyReducersAndExtractMainValue",
                                        "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "applyReducers",
                                        "description": "Returns a single value of an array as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "extractMainValue",
                                        "description": "Returns the main value of a struct as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "noLoadLevel",
                                        "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                                "name": "titleProperty",
                                "description": "Specifies the title property of an object type which is present on all object types.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "primaryKeyProperty",
                                "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                            "name": "value",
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
                      },
                      {
                        "name": "doesNotIntersectPolygon",
                        "description": "Returns objects where the specified field does not intersect the polygon provided. Allows you to specify a \nproperty to query on by a variety of means. Either `field` or `propertyIdentifier` must be supplied, but not \nboth.\n",
                        "generalDescription": null,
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
                            "name": "propertyIdentifier",
                            "description": "An identifier used to select properties or struct fields.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                                "name": "property",
                                "description": "A property api name that references properties to query on.",
                                "generalDescription": null,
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
                                "name": "structField",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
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
                                "name": "propertyWithLoadLevel",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "propertyIdentifier",
                                    "description": "An identifier used to select properties or struct fields.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "structField": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyWithLoadLevel": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "titleProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "primaryKeyProperty": {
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
                                    "name": "loadLevel",
                                    "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "applyReducersAndExtractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "applyReducers": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "noLoadLevel": {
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
                                        "name": "applyReducersAndExtractMainValue",
                                        "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "applyReducers",
                                        "description": "Returns a single value of an array as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "extractMainValue",
                                        "description": "Returns the main value of a struct as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "noLoadLevel",
                                        "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                                "name": "titleProperty",
                                "description": "Specifies the title property of an object type which is present on all object types.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "primaryKeyProperty",
                                "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                            "name": "value",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "Polygon": {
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
                                "name": "Polygon",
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
                                    "name": "coordinates",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "LinearRing",
                                        "listItemType": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "Position",
                                            "listItemType": {
                                              "type": "listType",
                                              "listType": {
                                                "listItemAlias": "Coordinate",
                                                "listItemType": {
                                                  "type": "numberType",
                                                  "numberType": {}
                                                }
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
                                        "name": "LinearRing",
                                        "description": "A linear ring is a closed LineString with four or more positions.\n\nThe first and last positions are equivalent, and they MUST contain\nidentical values; their representation SHOULD also be identical.\n\nA linear ring is the boundary of a surface or the boundary of a hole in\na surface.\n\nA linear ring MUST follow the right-hand rule with respect to the area\nit bounds, i.e., exterior rings are counterclockwise, and holes are\nclockwise.\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "Position",
                                            "listItemType": {
                                              "type": "listType",
                                              "listType": {
                                                "listItemAlias": "Coordinate",
                                                "listItemType": {
                                                  "type": "numberType",
                                                  "numberType": {}
                                                }
                                              }
                                            }
                                          }
                                        },
                                        "required": true,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "Position",
                                            "description": "GeoJSon fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "listType",
                                              "listType": {
                                                "listItemAlias": "Coordinate",
                                                "listItemType": {
                                                  "type": "numberType",
                                                  "numberType": {}
                                                }
                                              }
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": null,
                                            "children": [
                                              {
                                                "name": "Coordinate",
                                                "description": null,
                                                "generalDescription": null,
                                                "type": {
                                                  "type": "numberType",
                                                  "numberType": {}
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
                                    "name": "bbox",
                                    "description": "A GeoJSON object MAY have a member named \"bbox\" to include\ninformation on the coordinate range for its Geometries, Features, or\nFeatureCollections. The value of the bbox member MUST be an array of\nlength 2*n where n is the number of dimensions represented in the\ncontained geometries, with all axes of the most southwesterly point\nfollowed by all axes of the more northeasterly point. The axes order\nof a bbox follows the axes order of geometries.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "Coordinate",
                                        "listItemType": {
                                          "type": "numberType",
                                          "numberType": {}
                                        }
                                      }
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "",
                                    "children": [
                                      {
                                        "name": "Coordinate",
                                        "description": null,
                                        "generalDescription": null,
                                        "type": {
                                          "type": "numberType",
                                          "numberType": {}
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
                        "name": "eq",
                        "description": "Returns objects where the specified field is equal to a value. Allows you to specify a property to query on\nby a variety of means. Either `field` or `propertyIdentifier` must be supplied, but not both.\n\nFor string properties, full term matching only works when **Selectable** is enabled for the property in Ontology Manager.\n",
                        "generalDescription": null,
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
                            "name": "propertyIdentifier",
                            "description": "An identifier used to select properties or struct fields.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                                "name": "property",
                                "description": "A property api name that references properties to query on.",
                                "generalDescription": null,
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
                                "name": "structField",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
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
                                "name": "propertyWithLoadLevel",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "propertyIdentifier",
                                    "description": "An identifier used to select properties or struct fields.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "structField": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyWithLoadLevel": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "titleProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "primaryKeyProperty": {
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
                                    "name": "loadLevel",
                                    "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "applyReducersAndExtractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "applyReducers": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "noLoadLevel": {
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
                                        "name": "applyReducersAndExtractMainValue",
                                        "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "applyReducers",
                                        "description": "Returns a single value of an array as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "extractMainValue",
                                        "description": "Returns the main value of a struct as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "noLoadLevel",
                                        "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                                "name": "titleProperty",
                                "description": "Specifies the title property of an object type which is present on all object types.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "primaryKeyProperty",
                                "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                            "name": "value",
                            "description": "Represents the value of a property in the following format.\n\n| Type                                                                                                                      | JSON encoding                                               | Example                                                                                            |\n|---------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|----------------------------------------------------------------------------------------------------|\n| Array                                                                                                                     | array                                                       | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                    |\n| [Attachment](/docs/foundry/api/v2/ontologies-v2-resources/attachment-properties/attachment-property-basics/)              | JSON encoded `AttachmentProperty` object                    | `{\"rid\":\"ri.blobster.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"}`                       |\n| Boolean                                                                                                                   | boolean                                                     | `true`                                                                                             |\n| Byte                                                                                                                      | number                                                      | `31`                                                                                               |\n| CipherText                                                                                                                | string                                                      | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"`                                                                                                                                                                                        |        \n| Date                                                                                                                      | ISO 8601 extended local date string                         | `\"2021-05-01\"`                                                                                     |\n| Decimal                                                                                                                   | string                                                      | `\"2.718281828\"`                                                                                    |\n| Double                                                                                                                    | number                                                      | `3.14159265`                                                                                       |\n| Float                                                                                                                     | number                                                      | `3.14159265`                                                                                       |\n| GeoPoint                                                                                                                  | geojson                                                     | `{\"type\":\"Point\",\"coordinates\":[102.0,0.5]}`                                                       |\n| GeoShape                                                                                                                  | geojson                                                     | `{\"type\":\"LineString\",\"coordinates\":[[102.0,0.0],[103.0,1.0],[104.0,0.0],[105.0,1.0]]}`            |\n| Integer                                                                                                                   | number                                                      | `238940`                                                                                           |\n| Long                                                                                                                      | string                                                      | `\"58319870951433\"`                                                                                 |\n| [MediaReference](/docs/foundry/api/v2/ontologies-v2-resources/media-reference-properties/media-reference-property-basics/)| JSON encoded `MediaReference` object                        | `{\"mimeType\":\"application/pdf\",\"reference\":{\"type\":\"mediaSetViewItem\",\"mediaSetViewItem\":{\"mediaSetRid\":\"ri.mio.main.media-set.4153d42f-ca4b-4e42-8ca5-8e6aa7edb642\",\"mediaSetViewRid\":\"ri.mio.main.view.82a798ad-d637-4595-acc6-987bcf16629b\",\"mediaItemRid\":\"ri.mio.main.media-item.001ec98b-1620-4814-9e17-8e9c4e536225\"}}}`                       |\n| Secured Property Value                                                                                                    | JSON encoded `SecuredPropertyValue` object                  | `{\"value\": 10, \"propertySecurityIndex\" : 5}`                                                       |\n| Short                                                                                                                     | number                                                      | `8739`                                                                                             |\n| String                                                                                                                    | string                                                      | `\"Call me Ishmael\"`                                                                                |\n| Struct                                                                                                                    | JSON object of struct field API name -> value               | {\"firstName\": \"Alex\", \"lastName\": \"Karp\"}                                                          |\n| Timestamp                                                                                                                 | ISO 8601 extended offset date-time string in UTC zone       | `\"2021-01-04T05:00:00Z\"`                                                                           |\n| [Timeseries](/docs/foundry/api/v2/ontologies-v2-resources/time-series-properties/time-series-property-basics/)            | JSON encoded `TimeseriesProperty` object or seriesId string | `{\"seriesId\": \"wellPressureSeriesId\", \"syncRid\": ri.time-series-catalog.main.sync.04f5ac1f-91bf-44f9-a51f-4f34e06e42df\"}` or `{\"templateRid\": \"ri.codex-emu.main.template.367cac64-e53b-4653-b111-f61856a63df9\", \"templateVersion\": \"0.0.0\"}` or `\"wellPressureSeriesId\"`|                                                                           |\n| Vector                                                                                                                    | array                                                       | `[0.1, 0.3, 0.02, 0.05 , 0.8, 0.4]`                                                                |\n\nNote that for backwards compatibility, the Boolean, Byte, Double, Float, Integer, and Short types can also be encoded as JSON strings.\n",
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
                        "name": "containsAllTerms",
                        "description": "Returns objects where the specified field contains all of the whitespace separated words in any\norder in the provided value. This query supports fuzzy matching. Allows you to specify a property to query on\nby a variety of means. Either `field` or `propertyIdentifier` must be supplied, but not both.\n\nWhen `analyzerSelection` selects the phonetic analyzer, `fuzzy` must be omitted or set to `false`.\n",
                        "generalDescription": null,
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
                            "name": "propertyIdentifier",
                            "description": "An identifier used to select properties or struct fields.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                                "name": "property",
                                "description": "A property api name that references properties to query on.",
                                "generalDescription": null,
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
                                "name": "structField",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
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
                                "name": "propertyWithLoadLevel",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "propertyIdentifier",
                                    "description": "An identifier used to select properties or struct fields.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "structField": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyWithLoadLevel": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "titleProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "primaryKeyProperty": {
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
                                    "name": "loadLevel",
                                    "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "applyReducersAndExtractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "applyReducers": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "noLoadLevel": {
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
                                        "name": "applyReducersAndExtractMainValue",
                                        "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "applyReducers",
                                        "description": "Returns a single value of an array as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "extractMainValue",
                                        "description": "Returns the main value of a struct as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "noLoadLevel",
                                        "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                                "name": "titleProperty",
                                "description": "Specifies the title property of an object type which is present on all object types.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "primaryKeyProperty",
                                "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                            "name": "analyzerSelection",
                            "description": "Selects the analyzed field variant used for full-text and phrase queries.\n\nThe base analyzer searches the field using the analyzer it was indexed with. The base analyzer is used when the\noptional `analyzerSelection` is omitted.\nThe phonetic analyzer searches the field's phonetic indexing to match similar-sounding terms.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "BASE_ANALYZER",
                                  "PHONETIC_ANALYZER"
                                ]
                              }
                            },
                            "required": false,
                            "format": null,
                            "example": "",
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
                            "example": "foo bar",
                            "children": []
                          },
                          {
                            "name": "fuzzy",
                            "description": "Setting fuzzy to `true` allows approximate matching in search queries that support it.",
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
                        "name": "gt",
                        "description": "Returns objects where the specified field is greater than a value. Allows you to specify a property to query on\nby a variety of means. Either `field` or `propertyIdentifier` must be supplied, but not both.\n",
                        "generalDescription": null,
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
                            "name": "propertyIdentifier",
                            "description": "An identifier used to select properties or struct fields.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                                "name": "property",
                                "description": "A property api name that references properties to query on.",
                                "generalDescription": null,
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
                                "name": "structField",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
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
                                "name": "propertyWithLoadLevel",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "propertyIdentifier",
                                    "description": "An identifier used to select properties or struct fields.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "structField": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyWithLoadLevel": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "titleProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "primaryKeyProperty": {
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
                                    "name": "loadLevel",
                                    "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "applyReducersAndExtractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "applyReducers": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "noLoadLevel": {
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
                                        "name": "applyReducersAndExtractMainValue",
                                        "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "applyReducers",
                                        "description": "Returns a single value of an array as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "extractMainValue",
                                        "description": "Returns the main value of a struct as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "noLoadLevel",
                                        "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                                "name": "titleProperty",
                                "description": "Specifies the title property of an object type which is present on all object types.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "primaryKeyProperty",
                                "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                            "name": "value",
                            "description": "Represents the value of a property in the following format.\n\n| Type                                                                                                                      | JSON encoding                                               | Example                                                                                            |\n|---------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|----------------------------------------------------------------------------------------------------|\n| Array                                                                                                                     | array                                                       | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                    |\n| [Attachment](/docs/foundry/api/v2/ontologies-v2-resources/attachment-properties/attachment-property-basics/)              | JSON encoded `AttachmentProperty` object                    | `{\"rid\":\"ri.blobster.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"}`                       |\n| Boolean                                                                                                                   | boolean                                                     | `true`                                                                                             |\n| Byte                                                                                                                      | number                                                      | `31`                                                                                               |\n| CipherText                                                                                                                | string                                                      | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"`                                                                                                                                                                                        |        \n| Date                                                                                                                      | ISO 8601 extended local date string                         | `\"2021-05-01\"`                                                                                     |\n| Decimal                                                                                                                   | string                                                      | `\"2.718281828\"`                                                                                    |\n| Double                                                                                                                    | number                                                      | `3.14159265`                                                                                       |\n| Float                                                                                                                     | number                                                      | `3.14159265`                                                                                       |\n| GeoPoint                                                                                                                  | geojson                                                     | `{\"type\":\"Point\",\"coordinates\":[102.0,0.5]}`                                                       |\n| GeoShape                                                                                                                  | geojson                                                     | `{\"type\":\"LineString\",\"coordinates\":[[102.0,0.0],[103.0,1.0],[104.0,0.0],[105.0,1.0]]}`            |\n| Integer                                                                                                                   | number                                                      | `238940`                                                                                           |\n| Long                                                                                                                      | string                                                      | `\"58319870951433\"`                                                                                 |\n| [MediaReference](/docs/foundry/api/v2/ontologies-v2-resources/media-reference-properties/media-reference-property-basics/)| JSON encoded `MediaReference` object                        | `{\"mimeType\":\"application/pdf\",\"reference\":{\"type\":\"mediaSetViewItem\",\"mediaSetViewItem\":{\"mediaSetRid\":\"ri.mio.main.media-set.4153d42f-ca4b-4e42-8ca5-8e6aa7edb642\",\"mediaSetViewRid\":\"ri.mio.main.view.82a798ad-d637-4595-acc6-987bcf16629b\",\"mediaItemRid\":\"ri.mio.main.media-item.001ec98b-1620-4814-9e17-8e9c4e536225\"}}}`                       |\n| Secured Property Value                                                                                                    | JSON encoded `SecuredPropertyValue` object                  | `{\"value\": 10, \"propertySecurityIndex\" : 5}`                                                       |\n| Short                                                                                                                     | number                                                      | `8739`                                                                                             |\n| String                                                                                                                    | string                                                      | `\"Call me Ishmael\"`                                                                                |\n| Struct                                                                                                                    | JSON object of struct field API name -> value               | {\"firstName\": \"Alex\", \"lastName\": \"Karp\"}                                                          |\n| Timestamp                                                                                                                 | ISO 8601 extended offset date-time string in UTC zone       | `\"2021-01-04T05:00:00Z\"`                                                                           |\n| [Timeseries](/docs/foundry/api/v2/ontologies-v2-resources/time-series-properties/time-series-property-basics/)            | JSON encoded `TimeseriesProperty` object or seriesId string | `{\"seriesId\": \"wellPressureSeriesId\", \"syncRid\": ri.time-series-catalog.main.sync.04f5ac1f-91bf-44f9-a51f-4f34e06e42df\"}` or `{\"templateRid\": \"ri.codex-emu.main.template.367cac64-e53b-4653-b111-f61856a63df9\", \"templateVersion\": \"0.0.0\"}` or `\"wellPressureSeriesId\"`|                                                                           |\n| Vector                                                                                                                    | array                                                       | `[0.1, 0.3, 0.02, 0.05 , 0.8, 0.4]`                                                                |\n\nNote that for backwards compatibility, the Boolean, Byte, Double, Float, Integer, and Short types can also be encoded as JSON strings.\n",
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
                        "name": "contains",
                        "description": "Returns objects where the specified array contains a value. Allows you to specify a property to query on by a \nvariety of means. Either `field` or `propertyIdentifier` must be supplied, but not both.\n",
                        "generalDescription": null,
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
                            "name": "propertyIdentifier",
                            "description": "An identifier used to select properties or struct fields.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                                "name": "property",
                                "description": "A property api name that references properties to query on.",
                                "generalDescription": null,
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
                                "name": "structField",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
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
                                "name": "propertyWithLoadLevel",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "propertyIdentifier",
                                    "description": "An identifier used to select properties or struct fields.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "structField": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyWithLoadLevel": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "titleProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "primaryKeyProperty": {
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
                                    "name": "loadLevel",
                                    "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "applyReducersAndExtractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "applyReducers": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "noLoadLevel": {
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
                                        "name": "applyReducersAndExtractMainValue",
                                        "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "applyReducers",
                                        "description": "Returns a single value of an array as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "extractMainValue",
                                        "description": "Returns the main value of a struct as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "noLoadLevel",
                                        "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                                "name": "titleProperty",
                                "description": "Specifies the title property of an object type which is present on all object types.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "primaryKeyProperty",
                                "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                            "name": "value",
                            "description": "Represents the value of a property in the following format.\n\n| Type                                                                                                                      | JSON encoding                                               | Example                                                                                            |\n|---------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|----------------------------------------------------------------------------------------------------|\n| Array                                                                                                                     | array                                                       | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                    |\n| [Attachment](/docs/foundry/api/v2/ontologies-v2-resources/attachment-properties/attachment-property-basics/)              | JSON encoded `AttachmentProperty` object                    | `{\"rid\":\"ri.blobster.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"}`                       |\n| Boolean                                                                                                                   | boolean                                                     | `true`                                                                                             |\n| Byte                                                                                                                      | number                                                      | `31`                                                                                               |\n| CipherText                                                                                                                | string                                                      | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"`                                                                                                                                                                                        |        \n| Date                                                                                                                      | ISO 8601 extended local date string                         | `\"2021-05-01\"`                                                                                     |\n| Decimal                                                                                                                   | string                                                      | `\"2.718281828\"`                                                                                    |\n| Double                                                                                                                    | number                                                      | `3.14159265`                                                                                       |\n| Float                                                                                                                     | number                                                      | `3.14159265`                                                                                       |\n| GeoPoint                                                                                                                  | geojson                                                     | `{\"type\":\"Point\",\"coordinates\":[102.0,0.5]}`                                                       |\n| GeoShape                                                                                                                  | geojson                                                     | `{\"type\":\"LineString\",\"coordinates\":[[102.0,0.0],[103.0,1.0],[104.0,0.0],[105.0,1.0]]}`            |\n| Integer                                                                                                                   | number                                                      | `238940`                                                                                           |\n| Long                                                                                                                      | string                                                      | `\"58319870951433\"`                                                                                 |\n| [MediaReference](/docs/foundry/api/v2/ontologies-v2-resources/media-reference-properties/media-reference-property-basics/)| JSON encoded `MediaReference` object                        | `{\"mimeType\":\"application/pdf\",\"reference\":{\"type\":\"mediaSetViewItem\",\"mediaSetViewItem\":{\"mediaSetRid\":\"ri.mio.main.media-set.4153d42f-ca4b-4e42-8ca5-8e6aa7edb642\",\"mediaSetViewRid\":\"ri.mio.main.view.82a798ad-d637-4595-acc6-987bcf16629b\",\"mediaItemRid\":\"ri.mio.main.media-item.001ec98b-1620-4814-9e17-8e9c4e536225\"}}}`                       |\n| Secured Property Value                                                                                                    | JSON encoded `SecuredPropertyValue` object                  | `{\"value\": 10, \"propertySecurityIndex\" : 5}`                                                       |\n| Short                                                                                                                     | number                                                      | `8739`                                                                                             |\n| String                                                                                                                    | string                                                      | `\"Call me Ishmael\"`                                                                                |\n| Struct                                                                                                                    | JSON object of struct field API name -> value               | {\"firstName\": \"Alex\", \"lastName\": \"Karp\"}                                                          |\n| Timestamp                                                                                                                 | ISO 8601 extended offset date-time string in UTC zone       | `\"2021-01-04T05:00:00Z\"`                                                                           |\n| [Timeseries](/docs/foundry/api/v2/ontologies-v2-resources/time-series-properties/time-series-property-basics/)            | JSON encoded `TimeseriesProperty` object or seriesId string | `{\"seriesId\": \"wellPressureSeriesId\", \"syncRid\": ri.time-series-catalog.main.sync.04f5ac1f-91bf-44f9-a51f-4f34e06e42df\"}` or `{\"templateRid\": \"ri.codex-emu.main.template.367cac64-e53b-4653-b111-f61856a63df9\", \"templateVersion\": \"0.0.0\"}` or `\"wellPressureSeriesId\"`|                                                                           |\n| Vector                                                                                                                    | array                                                       | `[0.1, 0.3, 0.02, 0.05 , 0.8, 0.4]`                                                                |\n\nNote that for backwards compatibility, the Boolean, Byte, Double, Float, Integer, and Short types can also be encoded as JSON strings.\n",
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
                        "name": "regex",
                        "description": "Returns objects where the specified field matches the regex pattern provided. This applies to the non-analyzed\nform of text fields. Supported operators:\n  - `.` matches any character.\n  - `?` repeats the previous character 0 or 1 times.\n  - `+` repeats the previous character 1 or more times.\n  - `*` repeats the previous character 0 or more times.\n  - `{}` defines the minimum and maximum number of times the preceding character can repeat. `{2}` means the\n    previous character must repeat only twice, `{2,}` means the previous character must repeat at least twice,\n    and `{2,4}` means the previous character must repeat between 2-4 times.\n  - `|` is the OR operator.\n  - `()` forms a group within an expression such that the group can be treated as a single character.\n  - `[]` matches a single one of the characters contained inside the brackets, meaning [abc] matches `a`, `b` or\n    `c`. Unless `-` is the first character or escaped with `\\` (in which case it is treated as a normal character),\n    `-` can be used inside the bracket to create a range of characters, meaning [a-c] matches `a`, `b`, or `c`.\n    If the character sequence inside the brackets begins with `^`, the set of characters is negated, meaning\n    [^abc] does not match `a`, `b`, or `c`. Otherwise, `^` is treated as a normal character.\n  - `\"` creates groups of string literals.\n  - `\\` is used as an escape character. However, \\d and \\D match digit and non-digit characters respectively, \\s \n  and \\S match whitespace and non whitespace characters respectively, and \\w and \\W match word and non word \n  characters respectively.\n\nEither `field` or `propertyIdentifier` can be supplied, but not both.\n",
                        "generalDescription": null,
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
                            "name": "propertyIdentifier",
                            "description": "An identifier used to select properties or struct fields.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                                "name": "property",
                                "description": "A property api name that references properties to query on.",
                                "generalDescription": null,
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
                                "name": "structField",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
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
                                "name": "propertyWithLoadLevel",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "propertyIdentifier",
                                    "description": "An identifier used to select properties or struct fields.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "structField": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyWithLoadLevel": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "titleProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "primaryKeyProperty": {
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
                                    "name": "loadLevel",
                                    "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "applyReducersAndExtractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "applyReducers": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "noLoadLevel": {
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
                                        "name": "applyReducersAndExtractMainValue",
                                        "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "applyReducers",
                                        "description": "Returns a single value of an array as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "extractMainValue",
                                        "description": "Returns the main value of a struct as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "noLoadLevel",
                                        "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                                "name": "titleProperty",
                                "description": "Specifies the title property of an object type which is present on all object types.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "primaryKeyProperty",
                                "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                            "name": "value",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": ".*fo?o*",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "isNull",
                        "description": "Returns objects based on the existence of the specified field. Allows you to specify a property to query on\nby a variety of means. Either `field` or `propertyIdentifier` must be supplied, but not both.\n",
                        "generalDescription": null,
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
                            "name": "propertyIdentifier",
                            "description": "An identifier used to select properties or struct fields.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                                "name": "property",
                                "description": "A property api name that references properties to query on.",
                                "generalDescription": null,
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
                                "name": "structField",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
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
                                "name": "propertyWithLoadLevel",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "propertyIdentifier",
                                    "description": "An identifier used to select properties or struct fields.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "structField": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyWithLoadLevel": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "titleProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "primaryKeyProperty": {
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
                                    "name": "loadLevel",
                                    "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "applyReducersAndExtractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "applyReducers": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "noLoadLevel": {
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
                                        "name": "applyReducersAndExtractMainValue",
                                        "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "applyReducers",
                                        "description": "Returns a single value of an array as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "extractMainValue",
                                        "description": "Returns the main value of a struct as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "noLoadLevel",
                                        "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                                "name": "titleProperty",
                                "description": "Specifies the title property of an object type which is present on all object types.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "primaryKeyProperty",
                                "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                            "name": "value",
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
                          }
                        ]
                      },
                      {
                        "name": "containsAnyTerm",
                        "description": "Returns objects where the specified field contains any of the whitespace separated words in any \norder in the provided value. This query supports fuzzy matching. Allows you to specify a property to query on\nby a variety of means. Either `field` or `propertyIdentifier` must be supplied, but not both.\n\nWhen `analyzerSelection` selects the phonetic analyzer, `fuzzy` must be omitted or set to `false`.\n",
                        "generalDescription": null,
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
                            "name": "propertyIdentifier",
                            "description": "An identifier used to select properties or struct fields.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                                "name": "property",
                                "description": "A property api name that references properties to query on.",
                                "generalDescription": null,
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
                                "name": "structField",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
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
                                "name": "propertyWithLoadLevel",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "propertyIdentifier",
                                    "description": "An identifier used to select properties or struct fields.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "structField": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyWithLoadLevel": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "titleProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "primaryKeyProperty": {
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
                                    "name": "loadLevel",
                                    "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "applyReducersAndExtractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "applyReducers": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "noLoadLevel": {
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
                                        "name": "applyReducersAndExtractMainValue",
                                        "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "applyReducers",
                                        "description": "Returns a single value of an array as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "extractMainValue",
                                        "description": "Returns the main value of a struct as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "noLoadLevel",
                                        "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                                "name": "titleProperty",
                                "description": "Specifies the title property of an object type which is present on all object types.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "primaryKeyProperty",
                                "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                            "name": "analyzerSelection",
                            "description": "Selects the analyzed field variant used for full-text and phrase queries.\n\nThe base analyzer searches the field using the analyzer it was indexed with. The base analyzer is used when the\noptional `analyzerSelection` is omitted.\nThe phonetic analyzer searches the field's phonetic indexing to match similar-sounding terms.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "BASE_ANALYZER",
                                  "PHONETIC_ANALYZER"
                                ]
                              }
                            },
                            "required": false,
                            "format": null,
                            "example": "",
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
                            "example": "foo bar",
                            "children": []
                          },
                          {
                            "name": "fuzzy",
                            "description": "Setting fuzzy to `true` allows approximate matching in search queries that support it.",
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
                        "name": "interval",
                        "description": "Returns objects where the specified field matches the sub-rule provided. This applies to the analyzed form of \ntext fields. Either `field` or `propertyIdentifier` can be supplied, but not both.\n",
                        "generalDescription": null,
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
                            "name": "propertyIdentifier",
                            "description": "An identifier used to select properties or struct fields.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                                "name": "property",
                                "description": "A property api name that references properties to query on.",
                                "generalDescription": null,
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
                                "name": "structField",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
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
                                "name": "propertyWithLoadLevel",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "propertyIdentifier",
                                    "description": "An identifier used to select properties or struct fields.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "structField": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyWithLoadLevel": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "titleProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "primaryKeyProperty": {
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
                                    "name": "loadLevel",
                                    "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "applyReducersAndExtractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "applyReducers": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "noLoadLevel": {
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
                                        "name": "applyReducersAndExtractMainValue",
                                        "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "applyReducers",
                                        "description": "Returns a single value of an array as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "extractMainValue",
                                        "description": "Returns the main value of a struct as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "noLoadLevel",
                                        "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                                "name": "titleProperty",
                                "description": "Specifies the title property of an object type which is present on all object types.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "primaryKeyProperty",
                                "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                            "name": "rule",
                            "description": "Sub-rule used for evaluating an IntervalQuery",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "allOf": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "match": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "anyOf": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "prefixOnLastToken": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "fuzzy": {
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
                                "name": "allOf",
                                "description": "Matches intervals satisfying all the rules in the query\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "rules",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "IntervalQueryRule",
                                        "listItemType": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "allOf": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "match": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "anyOf": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "prefixOnLastToken": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "fuzzy": {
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
                                        "name": "IntervalQueryRule",
                                        "description": "Sub-rule used for evaluating an IntervalQuery",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "allOf": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "match": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "anyOf": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "prefixOnLastToken": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "fuzzy": {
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
                                  },
                                  {
                                    "name": "maxGaps",
                                    "description": "The maximum gaps between the intervals produced by the sub-rules. If not set, then gaps are not considered.\n",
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
                                    "name": "ordered",
                                    "description": "If true, the matched intervals must occur in order.",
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
                                "name": "match",
                                "description": "Matches intervals containing the terms in the query\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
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
                                    "name": "maxGaps",
                                    "description": "The maximum gaps between matched terms in the interval. For example, in the text \"quick brown fox\",\nthe terms \"quick\" and \"fox\" have a gap of one. If not set, then gaps are not considered.\n",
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
                                    "name": "ordered",
                                    "description": "If true, the matched terms must occur in order.",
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
                                "name": "anyOf",
                                "description": "Matches intervals satisfying any of the rules in the query\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "rules",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "IntervalQueryRule",
                                        "listItemType": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "allOf": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "match": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "anyOf": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "prefixOnLastToken": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "fuzzy": {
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
                                        "name": "IntervalQueryRule",
                                        "description": "Sub-rule used for evaluating an IntervalQuery",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "allOf": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "match": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "anyOf": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "prefixOnLastToken": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "fuzzy": {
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
                                "name": "prefixOnLastToken",
                                "description": "Matches intervals containing all the terms, using exact match for all but the last term, and prefix match for\nthe last term. Ordering of the terms in the query is preserved.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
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
                                  }
                                ]
                              },
                              {
                                "name": "fuzzy",
                                "description": "Matches intervals containing terms that are similar to the provided term, within an edit distance\ndefined by fuzziness. An edit is a single character change needed to make a term match, including\ncharacter insertion, deletion, substitution, or transposition of two adjacent characters.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "term",
                                    "description": "The term to match.",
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
                                    "name": "fuzziness",
                                    "description": "Maximum edit distance allowed for matching. Valid values are 0, 1, or 2. Defaults to 2.\n",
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
                      },
                      {
                        "name": "geoShapeV2",
                        "description": "Returns objects where the specified field satisfies the provided geometry query with the given spatial operator.\nSupports both envelope (bounding box) and GeoJSON geometries for filtering geopoint or geoshape properties.\nEither `field` or `propertyIdentifier` can be supplied, but not both.\n",
                        "generalDescription": null,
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
                            "name": "propertyIdentifier",
                            "description": "An identifier used to select properties or struct fields.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                                "name": "property",
                                "description": "A property api name that references properties to query on.",
                                "generalDescription": null,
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
                                "name": "structField",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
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
                                "name": "propertyWithLoadLevel",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "propertyIdentifier",
                                    "description": "An identifier used to select properties or struct fields.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "structField": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyWithLoadLevel": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "titleProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "primaryKeyProperty": {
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
                                    "name": "loadLevel",
                                    "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "applyReducersAndExtractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "applyReducers": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "noLoadLevel": {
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
                                        "name": "applyReducersAndExtractMainValue",
                                        "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "applyReducers",
                                        "description": "Returns a single value of an array as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "extractMainValue",
                                        "description": "Returns the main value of a struct as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "noLoadLevel",
                                        "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                                "name": "titleProperty",
                                "description": "Specifies the title property of an object type which is present on all object types.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "primaryKeyProperty",
                                "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                            "name": "geometry",
                            "description": "Geometry specification for a GeoShapeV2Query. Supports bounding box envelopes and arbitrary GeoJSON geometries.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "envelope": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "geoJson": {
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
                                "name": "envelope",
                                "description": "The top left and bottom right coordinate points that make up the bounding box.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "topLeft",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "Point": {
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
                                        "name": "Point",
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
                                            "name": "coordinates",
                                            "description": "GeoJSon fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "listType",
                                              "listType": {
                                                "listItemAlias": "Coordinate",
                                                "listItemType": {
                                                  "type": "numberType",
                                                  "numberType": {}
                                                }
                                              }
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": "",
                                            "children": [
                                              {
                                                "name": "Coordinate",
                                                "description": null,
                                                "generalDescription": null,
                                                "type": {
                                                  "type": "numberType",
                                                  "numberType": {}
                                                },
                                                "required": true,
                                                "format": null,
                                                "example": null,
                                                "children": []
                                              }
                                            ]
                                          },
                                          {
                                            "name": "bbox",
                                            "description": "A GeoJSON object MAY have a member named \"bbox\" to include\ninformation on the coordinate range for its Geometries, Features, or\nFeatureCollections. The value of the bbox member MUST be an array of\nlength 2*n where n is the number of dimensions represented in the\ncontained geometries, with all axes of the most southwesterly point\nfollowed by all axes of the more northeasterly point. The axes order\nof a bbox follows the axes order of geometries.\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "listType",
                                              "listType": {
                                                "listItemAlias": "Coordinate",
                                                "listItemType": {
                                                  "type": "numberType",
                                                  "numberType": {}
                                                }
                                              }
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": "",
                                            "children": [
                                              {
                                                "name": "Coordinate",
                                                "description": null,
                                                "generalDescription": null,
                                                "type": {
                                                  "type": "numberType",
                                                  "numberType": {}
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
                                    "name": "bottomRight",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "Point": {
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
                                        "name": "Point",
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
                                            "name": "coordinates",
                                            "description": "GeoJSon fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "listType",
                                              "listType": {
                                                "listItemAlias": "Coordinate",
                                                "listItemType": {
                                                  "type": "numberType",
                                                  "numberType": {}
                                                }
                                              }
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": "",
                                            "children": [
                                              {
                                                "name": "Coordinate",
                                                "description": null,
                                                "generalDescription": null,
                                                "type": {
                                                  "type": "numberType",
                                                  "numberType": {}
                                                },
                                                "required": true,
                                                "format": null,
                                                "example": null,
                                                "children": []
                                              }
                                            ]
                                          },
                                          {
                                            "name": "bbox",
                                            "description": "A GeoJSON object MAY have a member named \"bbox\" to include\ninformation on the coordinate range for its Geometries, Features, or\nFeatureCollections. The value of the bbox member MUST be an array of\nlength 2*n where n is the number of dimensions represented in the\ncontained geometries, with all axes of the most southwesterly point\nfollowed by all axes of the more northeasterly point. The axes order\nof a bbox follows the axes order of geometries.\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "listType",
                                              "listType": {
                                                "listItemAlias": "Coordinate",
                                                "listItemType": {
                                                  "type": "numberType",
                                                  "numberType": {}
                                                }
                                              }
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": "",
                                            "children": [
                                              {
                                                "name": "Coordinate",
                                                "description": null,
                                                "generalDescription": null,
                                                "type": {
                                                  "type": "numberType",
                                                  "numberType": {}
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
                                "name": "geoJson",
                                "description": "A GeoJSON geometry specification.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "geoJson",
                                    "description": "A GeoJSON geometry string. Supported geometry types include Point, MultiPoint, LineString,\nMultiLineString, Polygon, MultiPolygon, and GeometryCollection.\n",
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
                            "name": "spatialFilterMode",
                            "description": "The spatial relation operator for a GeoShapeV2Query. INTERSECTS matches objects that intersect the provided\ngeometry, DISJOINT matches objects that do not intersect the provided geometry, WITHIN matches objects that\nlie within the provided geometry, and CONTAINS matches objects that contain the provided geometry.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "INTERSECTS",
                                  "DISJOINT",
                                  "WITHIN",
                                  "CONTAINS"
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
                        "name": "startsWith",
                        "description": "Deprecated alias for `containsAllTermsInOrderPrefixLastTerm`, which is preferred because the name `startsWith` is misleading.\nReturns objects where the specified field starts with the provided value. Allows you to specify a property to \nquery on by a variety of means. Either `field` or `propertyIdentifier` must be supplied, but not both.\n",
                        "generalDescription": null,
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
                            "name": "propertyIdentifier",
                            "description": "An identifier used to select properties or struct fields.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "property": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "structField": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "propertyWithLoadLevel": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "titleProperty": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "primaryKeyProperty": {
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
                                "name": "property",
                                "description": "A property api name that references properties to query on.",
                                "generalDescription": null,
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
                                "name": "structField",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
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
                                "name": "propertyWithLoadLevel",
                                "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "propertyIdentifier",
                                    "description": "An identifier used to select properties or struct fields.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "property": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "structField": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "propertyWithLoadLevel": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "titleProperty": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "primaryKeyProperty": {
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
                                    "name": "loadLevel",
                                    "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "applyReducersAndExtractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "applyReducers": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "extractMainValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "noLoadLevel": {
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
                                        "name": "applyReducersAndExtractMainValue",
                                        "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "applyReducers",
                                        "description": "Returns a single value of an array as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "extractMainValue",
                                        "description": "Returns the main value of a struct as configured in the ontology.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "noLoadLevel",
                                        "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                                "name": "titleProperty",
                                "description": "Specifies the title property of an object type which is present on all object types.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "primaryKeyProperty",
                                "description": "Specifies the primary key property of an object type which is present on all object types.",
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
                            "name": "analyzerSelection",
                            "description": "Selects the analyzed field variant used for full-text and phrase queries.\n\nThe base analyzer searches the field using the analyzer it was indexed with. The base analyzer is used when the\noptional `analyzerSelection` is omitted.\nThe phonetic analyzer searches the field's phonetic indexing to match similar-sounding terms.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "BASE_ANALYZER",
                                  "PHONETIC_ANALYZER"
                                ]
                              }
                            },
                            "required": false,
                            "format": null,
                            "example": "",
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
                            "example": "foo",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "interfaceBase",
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
                    "name": "interfaceType",
                    "description": "An object set with objects that implement the interface with the given interface API name. The objects in \nthe object set will only have properties that implement properties of the given interface, unless you set the includeAllBaseObjectProperties flag.\n",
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
                    "name": "includeAllBaseObjectProperties",
                    "description": "A flag that will return all of the underlying object properties for the objects that implement the interface. \nThis includes properties that don't explicitly implement an SPT on the interface.\n",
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
                "name": "asBaseObjectTypes",
                "description": "Casts the objects in the object set to their base type and thus ensures objects are returned with all of their\nproperties in the resulting object set, not just the properties that implement interface properties.\n",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "objectSet",
                    "description": "Represents the definition of an `ObjectSet` in the `Ontology`.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "searchAround": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "static": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "intersect": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "withProperties": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "interfaceLinkSearchAround": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "subtract": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "nearestNeighbors": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "union": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "asType": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "methodInput": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "reference": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "filter": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "interfaceBase": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "asBaseObjectTypes": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "base": {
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
                "name": "base",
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
                    "name": "objectType",
                    "description": "The API name of the object type.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "exampleAircraft",
                    "children": []
                  }
                ]
              }
            ]
          },
          {
            "name": "orderBy",
            "description": "Specifies the ordering of search results by a field and an ordering direction, or by relevance.\nIf the `fields` array is provided, `orderType` is automatically set to `fields`.\nIf this object is omitted entirely, the ordering is unspecified.\n\nSetting `orderType` to `relevance` requests that results are sorted by decreasing relevance score.\nFor queries that include text search filters (e.g. `containsAllTerms`, `containsAnyTerm`,\n`containsAllTermsInOrder`, `containsAllTermsInOrderPrefixLastTerm`) or `nearestNeighbors`, the\nrelevance score reflects how well each object matches the query. For other queries, the ordering\nis unspecified.\n\nWhen paging through results ordered by relevance, ordering is not guaranteed to be consistent\nacross pages: an object may appear on multiple pages or be skipped entirely. Use a single page\nwhen result completeness is required.\n\nRelevance ordering can be expensive and should only be used when required.\n",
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
                "name": "orderType",
                "description": null,
                "generalDescription": null,
                "type": {
                  "type": "enumType",
                  "enumType": {
                    "items": [
                      "fields",
                      "relevance"
                    ]
                  }
                },
                "required": false,
                "format": null,
                "example": "",
                "children": []
              },
              {
                "name": "fields",
                "description": null,
                "generalDescription": null,
                "type": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "SearchOrderingV2",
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
                    "name": "SearchOrderingV2",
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
                        "name": "field",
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
                        "name": "direction",
                        "description": "Specifies the ordering direction (can be either `asc` or `desc`)",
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
            "name": "select",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "SelectedPropertyApiName",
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
                "name": "SelectedPropertyApiName",
                "description": "By default, whenever an object is requested, all of its properties are returned, except for properties of the \nfollowing types:\n- Vector\n\nThe response can be filtered to only include certain properties using the `properties` query parameter. Note\nthat ontology object set endpoints refer to this parameter as `select`.\n\nProperties to include can be specified in one of two ways.\n\n- A comma delimited list as the value for the `properties` query parameter\n  `properties={property1ApiName},{property2ApiName}`\n- Multiple `properties` query parameters.\n  `properties={property1ApiName}&properties={property2ApiName}`\n\nThe primary key of the object will always be returned even if it wasn't specified in the `properties` values.\n\nUnknown properties specified in the `properties` list will result in a `PropertiesNotFound` error.\n\nTo find the API name for your property, use the `Get object type` endpoint or check the **Ontology Manager**.\n",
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
            "name": "selectV2",
            "description": "The identifiers of the properties to include in the response. Only selectV2 or select should be populated,\nbut not both.\n",
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "PropertyIdentifier",
                "listItemType": {
                  "type": "unionType",
                  "unionType": {
                    "subTypes": {
                      "property": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "structField": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "propertyWithLoadLevel": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "titleProperty": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "primaryKeyProperty": {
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
                "name": "PropertyIdentifier",
                "description": "An identifier used to select properties or struct fields.",
                "generalDescription": null,
                "type": {
                  "type": "unionType",
                  "unionType": {
                    "subTypes": {
                      "property": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "structField": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "propertyWithLoadLevel": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "titleProperty": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "primaryKeyProperty": {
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
                    "name": "property",
                    "description": "A property api name that references properties to query on.",
                    "generalDescription": null,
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
                    "name": "structField",
                    "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                    "generalDescription": null,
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
                    "name": "propertyWithLoadLevel",
                    "description": "A combination of a property identifier and the load level to apply to the property. You can select a reduced\nvalue for arrays and the main value for structs. If the provided load level cannot be applied to the property\ntype, then it will be ignored. This selector is experimental and may not work in filters or sorts.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": null,
                    "children": [
                      {
                        "name": "propertyIdentifier",
                        "description": "An identifier used to select properties or struct fields.",
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "property": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "structField": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "propertyWithLoadLevel": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "titleProperty": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "primaryKeyProperty": {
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
                        "name": "loadLevel",
                        "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "applyReducersAndExtractMainValue": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "applyReducers": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "extractMainValue": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "noLoadLevel": {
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
                            "name": "applyReducersAndExtractMainValue",
                            "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": []
                          },
                          {
                            "name": "applyReducers",
                            "description": "Returns a single value of an array as configured in the ontology.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": []
                          },
                          {
                            "name": "extractMainValue",
                            "description": "Returns the main value of a struct as configured in the ontology.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": []
                          },
                          {
                            "name": "noLoadLevel",
                            "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
                    "name": "titleProperty",
                    "description": "Specifies the title property of an object type which is present on all object types.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": null,
                    "children": []
                  },
                  {
                    "name": "primaryKeyProperty",
                    "description": "Specifies the primary key property of an object type which is present on all object types.",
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
            "name": "defaultLoadLevel",
            "description": "The load level of the property:\n- APPLY_REDUCERS: Returns a single value of an array as configured in the ontology.\n- EXTRACT_MAIN_VALUE: Returns the main value of a struct as configured in the ontology.\n- APPLY_REDUCERS_AND_EXTRACT_MAIN_VALUE: Performs both to return the reduced main value.\n- NO_LOAD_LEVEL: Returns the property as-is, without applying reducers or extracting a struct main value.\n",
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "applyReducersAndExtractMainValue": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "applyReducers": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "extractMainValue": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "noLoadLevel": {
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
                "name": "applyReducersAndExtractMainValue",
                "description": "Performs both apply reducers and extract main value to return the reduced main value.",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": []
              },
              {
                "name": "applyReducers",
                "description": "Returns a single value of an array as configured in the ontology.",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": []
              },
              {
                "name": "extractMainValue",
                "description": "Returns the main value of a struct as configured in the ontology.",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": []
              },
              {
                "name": "noLoadLevel",
                "description": "Returns the property as-is, without applying reducers or extracting a struct main value. Useful as an\nexplicit per-property load level (via `PropertyWithLoadLevelSelector`) to opt a property out of a\n`defaultLoadLevel`.\n",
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
            "name": "loadOntologyDefinedDerivedProperties",
            "description": "A flag to load ontology-defined derived properties (OTDPs) in the response. Defaults to false.\nOnly applies when no explicit property selection (`select`/`selectV2`) is provided; when specific\nproperties are selected, this flag has no effect and the selected properties are always returned.\n\nThis flag does not affect interface properties that are implemented by an OTDP on an\nobject type; those are always returned regardless of this flag.\n\nThis feature is experimental and not yet generally available.\n",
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
            "name": "excludeRid",
            "description": "A flag to exclude the retrieval of the `$rid` property.\nSetting this to true may improve performance of this endpoint for object types in OSV2.\n",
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
            "name": "loadPropertySecurities",
            "description": "A flag to load the securities for all properties.\nSetting this flag to true will return a list of securities in the `propertySecurities` field of the response.\nReturned objects will return all properties as Secured Property Values, which provide the property data\nas well an index into the `propertySecurities` list.\nThis feature is experimental and not yet generally available.\n",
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
            "name": "snapshot",
            "description": "A flag to use snapshot consistency when paging.\nSetting this to true will give you a consistent view from before you start paging through the results, ensuring you do not get duplicate or missing items.\nSetting this to false will let new results enter as you page, but you may encounter duplicate or missing items.\nThis defaults to false if not specified, which means you will always get the latest results.\n",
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
            "name": "includeComputeUsage",
            "description": "Indicates whether the response should include compute usage details for the request. This feature is currently\nonly available for OSDK applications.\nNote: Enabling this flag may slow down query performance and is not recommended for use in production.\n",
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
            "name": "referenceSigningOptions",
            "description": "Options for signing references in the response.",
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
                "name": "signMediaReferences",
                "description": "Deprecated and ignored. Media references backed by a media set view are signed by default:\nthe response includes a `token` on each `MediaReference` value that can be used to access the\nreferenced media item directly, enabling item-level access control (the caller needs access to\nthe object whose property holds the reference, not view access on the parent media set).\n\nThis field no longer has any effect; setting it to true or false is ignored. Arrays of media\nreferences are not signed.\n",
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
          }
        ]
      },
      "example": "{\"selectV2\":[{\"type\":\"property\",\"apiName\":\"first\"},{\"type\":\"property\",\"apiName\":\"identifier\"}],\"objectSet\":{\"type\":\"interfaceBase\",\"interfaceType\":\"Person\"},\"pageSize\":10000,\"pageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}"
    },
    "response": {
      "body": {
        "name": "LoadObjectSetV2MultipleObjectTypesResponse",
        "description": "Success response.",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"$rid\":\"ri.phonograph2-objects.main.object.5b5dbc28-7f05-4e83-a33a-1e5b851\",\"$primaryKey\":50030,\"$apiName\":\"Employee\",\"employeeId\":50030,\"employeeName\":\"John\"},{\"$rid\":\"ri.phonograph2-objects.main.object.88a6fccb-f333-46d6-a07e-7725c5f18b61\",\"$primaryKey\":20090,\"$apiName\":\"Employee\",\"employeeId\":20090,\"employeeName\":\"John\"},{\"$rid\":\"ri.phonograph2-objects.main.object.88a6fccb-f333-46d6-a07e-7725c5f18b71\",\"$primaryKey\":23,\"$apiName\":\"Athlete\",\"jerseyNumber\":23,\"firstName\":\"Michael\"}],\"totalCount\":\"3\",\"interfaceToObjectTypeMappings\":{\"Person\":{\"Employee\":{\"first\":\"employeeName\",\"identifier\":\"employeeId\"},\"Athlete\":{\"first\":\"firstName\",\"identifier\":\"jerseyNumber\"}}}}",
        "children": [
          {
            "name": "data",
            "description": "The list of objects in the current page.",
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "OntologyObjectV2",
                "listItemType": {
                  "type": "mapType",
                  "mapType": {
                    "mapKeyAlias": "PropertyApiName",
                    "mapKeyType": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "mapValueAlias": "PropertyValue",
                    "mapValueType": {
                      "type": "anyType",
                      "anyType": {}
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
                "name": "OntologyObjectV2",
                "description": "Represents an object in the Ontology.",
                "generalDescription": null,
                "type": {
                  "type": "mapType",
                  "mapType": {
                    "mapKeyAlias": "PropertyApiName",
                    "mapKeyType": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "mapValueAlias": "PropertyValue",
                    "mapValueType": {
                      "type": "anyType",
                      "anyType": {}
                    }
                  }
                },
                "required": true,
                "format": null,
                "example": null,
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
          },
          {
            "name": "totalCount",
            "description": "The total number of items across all pages.\n",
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
            "example": "7587",
            "children": []
          },
          {
            "name": "interfaceToObjectTypeMappings",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "InterfaceTypeApiName",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "InterfaceToObjectTypeMappings",
                "mapValueType": {
                  "type": "mapType",
                  "mapType": {
                    "mapKeyAlias": "ObjectTypeApiName",
                    "mapKeyType": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "mapValueAlias": "InterfaceToObjectTypeMapping",
                    "mapValueType": {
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
                "name": "InterfaceToObjectTypeMappings",
                "description": "Map from object type to the interface-to-object-type mapping for that object type.",
                "generalDescription": null,
                "type": {
                  "type": "mapType",
                  "mapType": {
                    "mapKeyAlias": "ObjectTypeApiName",
                    "mapKeyType": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "mapValueAlias": "InterfaceToObjectTypeMapping",
                    "mapValueType": {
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
                    }
                  }
                },
                "required": true,
                "format": null,
                "example": null,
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
                    "format": {
                      "type": "stringFormat",
                      "stringFormat": {}
                    },
                    "example": null,
                    "children": []
                  },
                  {
                    "name": "InterfaceToObjectTypeMapping",
                    "description": "Represents an implementation of an interface (the mapping of interface property to local property).",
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
                    "required": true,
                    "format": null,
                    "example": null,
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
              }
            ]
          },
          {
            "name": "interfaceToObjectTypeMappingsV2",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "InterfaceTypeApiName",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "InterfaceToObjectTypeMappingsV2",
                "mapValueType": {
                  "type": "mapType",
                  "mapType": {
                    "mapKeyAlias": "ObjectTypeApiName",
                    "mapKeyType": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "mapValueAlias": "InterfaceToObjectTypeMappingV2",
                    "mapValueType": {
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
                "name": "InterfaceToObjectTypeMappingsV2",
                "description": "Map from object type to the interface property implementations of that object type.",
                "generalDescription": null,
                "type": {
                  "type": "mapType",
                  "mapType": {
                    "mapKeyAlias": "ObjectTypeApiName",
                    "mapKeyType": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "mapValueAlias": "InterfaceToObjectTypeMappingV2",
                    "mapValueType": {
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
                    }
                  }
                },
                "required": true,
                "format": null,
                "example": null,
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
                    "format": {
                      "type": "stringFormat",
                      "stringFormat": {}
                    },
                    "example": null,
                    "children": []
                  },
                  {
                    "name": "InterfaceToObjectTypeMappingV2",
                    "description": "Represents an implementation of an interface (the mapping of interface property to how it is implemented.\n",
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
                    "required": true,
                    "format": null,
                    "example": null,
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
                  }
                ]
              }
            ]
          },
          {
            "name": "computeUsage",
            "description": "A measurement of compute usage expressed in [compute-seconds](/docs/foundry/resource-management/usage-types#compute-second). For more information, please refer to the [Usage types](/docs/foundry/resource-management/usage-types) documentation.",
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
            "example": "3.7",
            "children": []
          },
          {
            "name": "propertySecurities",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "PropertySecurities",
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
                "name": "PropertySecurities",
                "description": "A disjunctive set of security results for a property value.\n",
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
                    "name": "disjunction",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "PropertySecurity",
                        "listItemType": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "propertyMarkingSummary": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "unsupportedPolicy": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "errorComputingSecurity": {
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
                        "name": "PropertySecurity",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "propertyMarkingSummary": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "unsupportedPolicy": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "errorComputingSecurity": {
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
                            "name": "propertyMarkingSummary",
                            "description": "All marking requirements applicable to a property value.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "conjunctive",
                                "description": "The conjunctive set of markings required to access the property value. \nAll markings from a conjunctive set must be met for access.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "MarkingId",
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
                                    "name": "MarkingId",
                                    "description": "The id of a classification or mandatory marking.",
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
                                "name": "disjunctive",
                                "description": "The disjunctive set of markings required to access the property value.\nDisjunctive markings are represented as a conjunctive list of disjunctive sets.\nThe top-level set is a conjunction of sets, where each inner set should be \ntreated as a unit where any marking within the set can satisfy the set.\nAll sets within the top level set should be satisfied.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "array",
                                    "listItemType": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "MarkingId",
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
                                    "name": "array",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "MarkingId",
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
                                        "name": "MarkingId",
                                        "description": "The id of a classification or mandatory marking.",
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
                                "name": "containerConjunctive",
                                "description": "The conjunctive set of markings for the container of this property value,\nsuch as the project of a dataset. These markings may differ from the marking\non the actual property value, but still must be satisfied for accessing the property    \n    \nAll markings from a conjunctive set must be met for access.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "MarkingId",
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
                                    "name": "MarkingId",
                                    "description": "The id of a classification or mandatory marking.",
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
                                "name": "containerDisjunctive",
                                "description": "The disjunctive set of markings for the container of this property value,\nsuch as the project of a dataset. These markings may differ from the marking\non the actual property value, but still must be satisfied for accessing the property        \nAll markings from a conjunctive set must be met for access.\n\nDisjunctive markings are represented as a conjunctive list of disjunctive sets.\nThe top-level set is a conjunction of sets, where each inner set should be \ntreated as a unit where any marking within the set can satisfy the set.\nAll sets within the top level set should be satisfied.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "array",
                                    "listItemType": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "MarkingId",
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
                                    "name": "array",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "MarkingId",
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
                                        "name": "MarkingId",
                                        "description": "The id of a classification or mandatory marking.",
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
                            "name": "unsupportedPolicy",
                            "description": "Indicates the property is backed by a restricted view that does not support property securities.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": []
                          },
                          {
                            "name": "errorComputingSecurity",
                            "description": "Indicates the server was not able to load the securities of the property.",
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
          },
          {
            "name": "objectSetEntities",
            "description": "The concrete object types referenced while evaluating the complete object set, including object types\nimplementing referenced interfaces and types used by link traversals or derived properties.\nThese types are identified by API name and may not have objects in the returned page.\nEntity information can change and should be refreshed when reloading the set.\nThis field is only returned on the first page when entity information is available.\nAn omitted field indicates unavailable dependency information.\n",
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
              }
            ]
          }
        ]
      },
      "example": "{\"data\":[{\"$rid\":\"ri.phonograph2-objects.main.object.5b5dbc28-7f05-4e83-a33a-1e5b851\",\"$primaryKey\":50030,\"$apiName\":\"Employee\",\"employeeId\":50030,\"employeeName\":\"John\"},{\"$rid\":\"ri.phonograph2-objects.main.object.88a6fccb-f333-46d6-a07e-7725c5f18b61\",\"$primaryKey\":20090,\"$apiName\":\"Employee\",\"employeeId\":20090,\"employeeName\":\"John\"},{\"$rid\":\"ri.phonograph2-objects.main.object.88a6fccb-f333-46d6-a07e-7725c5f18b71\",\"$primaryKey\":23,\"$apiName\":\"Athlete\",\"jerseyNumber\":23,\"firstName\":\"Michael\"}],\"totalCount\":\"3\",\"interfaceToObjectTypeMappings\":{\"Person\":{\"Employee\":{\"first\":\"employeeName\",\"identifier\":\"employeeId\"},\"Athlete\":{\"first\":\"firstName\",\"identifier\":\"jerseyNumber\"}}}}"
    },
    "errorResponses": []
  }
}
```
