---
title: "Render Invocation Object"
source_url: "https://www.palantir.com/docs/foundry/api/v2/map-rendering-v2-resources/invocation-objects/render-invocation-object/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Render Invocation Object

`PUT /api/v2/mapRendering/invocationObject/render`

Operation: `v2.renderInvocationObject`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:map-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.renderInvocationObject",
    "path": "/api/v2/mapRendering/invocationObject/render",
    "operationType": {
      "type": "put",
      "put": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:map-read`.\n",
    "scopes": [
      {
        "name": "api:map-read"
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
        "name": "RenderInvocationObjectRequest",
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
            "name": "capabilities",
            "description": "The render capability of the client. Renderables will be returned in the best possible format that's supported\nby the client.\n",
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": true,
            "format": null,
            "example": "{\"supportedRenderableContent\":[\"GEOMETRY\"]}",
            "children": [
              {
                "name": "supportedRenderableContent",
                "description": null,
                "generalDescription": null,
                "type": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "RenderableContentType",
                    "listItemType": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "GEOMETRY",
                          "RASTER_TILES_WEB_MERCATOR"
                        ]
                      }
                    }
                  }
                },
                "required": false,
                "format": null,
                "example": "",
                "children": [
                  {
                    "name": "RenderableContentType",
                    "description": "Available renderable content types:\n  - `GEOMETRY`: Base geometry type.\n       Corresponds to [GeometryRenderableContent](#/components/schemas/GeometryRenderableContent).\n  - `RASTER_TILES_WEB_MERCATOR`: Web Mercator (EPSG:3857) projection raster tiles.\n       Corresponds to [RasterTilesRenderableContent](#/components/schemas/RasterTilesRenderableContent).\n",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "GEOMETRY",
                          "RASTER_TILES_WEB_MERCATOR"
                        ]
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
            "name": "invocations",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "Invocation",
                "listItemType": {
                  "type": "objectType",
                  "objectType": {}
                }
              }
            },
            "required": false,
            "format": null,
            "example": "[{\"id\":\"InvocationOne\",\"sourcingOnly\":false,\"objects\":{\"type\":\"objectSet\",\"objectSetRid\":\"ri.object-set.main.versioned-object-set.51060b6a-42de-4a2c-8a03-cc5e80a1b610\"},\"renderer\":{\"type\":\"standard\",\"get\":{}}}]",
            "children": [
              {
                "name": "Invocation",
                "description": "Represents a request to render a set of Foundry objects. This includes information on how the objects should be\nrendered.\n",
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
                    "description": "Client supplied session-unique identifier for a specific invocation of a render function.",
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
                    "name": "sourcingOnly",
                    "description": null,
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
                    "name": "objects",
                    "description": "Reference to a set of Foundry objects.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "objectSet": {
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
                        "name": "objectSet",
                        "description": "Reference to a Foundry object set. Versioned object sets are currently not supported.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "objectSetRid",
                            "description": "The RID of a Foundry object set.",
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
                    "name": "renderer",
                    "description": "Reference that can be resolved into a renderer object. The renderer object includes configuration settings for\nrendering the objects.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "standard": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "rendererSet": {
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
                        "description": "The standard built in renderer. Renders the objects with service defined default styling derived from the object\ntype icon set in ontology manager.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "get",
                            "description": null,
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
                        "name": "rendererSet",
                        "description": "A renderer resolved from a renderer set.",
                        "generalDescription": null,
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
                            "description": "Reference to a renderer set.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "defaults": {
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
                                "name": "defaults",
                                "description": "The default renderer set configured for the given input type.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "inputType",
                                    "description": "The type of objects that a renderer set can render.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "interfaceType": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "objectType": {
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
                                        "name": "interfaceType",
                                        "description": "A renderer set input of a Foundry interface type.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "interfaceTypeRid",
                                            "description": "A unique identifier of a Foundry interface type.",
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
                                        "name": "objectType",
                                        "description": "A renderer set input of a Foundry object type.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "objectTypeRid",
                                            "description": "The unique Resource Identifier (RID) of a Foundry object type.",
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
                                            "example": "ri.ontology.main.object-type.1d57a96a-4ef7-8594-8fca-01ccd4f90cce",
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
      "example": "{\"capabilities\":{\"supportedRenderableContent\":[\"GEOMETRY\"]},\"invocations\":[{\"id\":\"InvocationOne\",\"sourcingOnly\":false,\"objects\":{\"type\":\"objectSet\",\"objectSetRid\":\"ri.object-set.main.versioned-object-set.51060b6a-42de-4a2c-8a03-cc5e80a1b610\"},\"renderer\":{\"type\":\"standard\",\"get\":{}}}]}"
    },
    "response": {
      "body": {
        "name": "RenderObjectsResponse",
        "description": "The renderables, sourcings, and invocation states produced by the requested invocations.",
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
            "name": "renderables",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "Renderable",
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
                "name": "Renderable",
                "description": "A set of RenderableContent that represents a property of a Foundry object (i.e. the sourcing) for an invocation.",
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
                    "description": "Globally unique ID for a renderable within a session. The ID is opaque and not meant to be parsed in any way.\n",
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
                    "name": "invocation",
                    "description": "Client supplied session-unique identifier for a specific invocation of a render function.",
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
                    "name": "sourcing",
                    "description": "Globally unique ID for the sourcing within a session. The ID is opaque and not meant to be parsed in any way.\n",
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
                    "name": "content",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "mapType",
                      "mapType": {
                        "mapKeyAlias": "RenderablePartId",
                        "mapKeyType": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "mapValueAlias": "RenderableContent",
                        "mapValueType": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "geometry": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "rasterTilesWebMercator": {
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
                        "name": "RenderablePartId",
                        "description": "Locally unique identifier for a part of a renderable.\n",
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
                        "name": "RenderableContent",
                        "description": "Represents a set of geopositioned geometries and their corresponding style to be rendered on to a map.",
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "geometry": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "rasterTilesWebMercator": {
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
                            "name": "geometry",
                            "description": "Renderable content represented with GeoJson geometry.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "geometry",
                                "description": "GeoJSON object\n\nThe coordinate reference system for all GeoJSON coordinates is a\ngeographic coordinate reference system, using the World Geodetic System\n1984 (WGS 84) datum, with longitude and latitude units of decimal\ndegrees.\nThis is equivalent to the coordinate reference system identified by the\nOpen Geospatial Consortium (OGC) URN\nAn OPTIONAL third-position element SHALL be the height in meters above\nor below the WGS 84 reference ellipsoid.\nIn the absence of elevation values, applications sensitive to height or\ndepth SHOULD interpret positions as being at local ground or sea level.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "MultiPoint": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "GeometryCollection": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "MultiLineString": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "FeatureCollection": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "LineString": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "MultiPolygon": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "Point": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "Polygon": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "Feature": {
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
                                    "name": "MultiPoint",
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
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": [
                                          {
                                            "name": "Position",
                                            "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                  },
                                  {
                                    "name": "GeometryCollection",
                                    "description": "GeoJSON geometry collection\n\nGeometryCollections composed of a single part or a number of parts of a\nsingle type SHOULD be avoided when that single part or a single object\nof multipart type (MultiPoint, MultiLineString, or MultiPolygon) could\nbe used instead.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": null,
                                    "children": [
                                      {
                                        "name": "geometries",
                                        "description": null,
                                        "generalDescription": null,
                                        "type": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "Geometry",
                                            "listItemType": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "MultiPoint": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "GeometryCollection": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "MultiLineString": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "LineString": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "MultiPolygon": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "Point": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "Polygon": {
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
                                            "name": "Geometry",
                                            "description": "Abstract type for all GeoJSON object except Feature and FeatureCollection",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "MultiPoint": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "GeometryCollection": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "MultiLineString": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "LineString": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "MultiPolygon": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "Point": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "Polygon": {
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
                                                "name": "MultiPoint",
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
                                                    "required": false,
                                                    "format": null,
                                                    "example": "",
                                                    "children": [
                                                      {
                                                        "name": "Position",
                                                        "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                              },
                                              {
                                                "name": "GeometryCollection",
                                                "description": "GeoJSON geometry collection\n\nGeometryCollections composed of a single part or a number of parts of a\nsingle type SHOULD be avoided when that single part or a single object\nof multipart type (MultiPoint, MultiLineString, or MultiPolygon) could\nbe used instead.\n",
                                                "generalDescription": null,
                                                "type": {
                                                  "type": "objectType",
                                                  "objectType": {}
                                                },
                                                "required": false,
                                                "format": null,
                                                "example": null,
                                                "children": []
                                              },
                                              {
                                                "name": "MultiLineString",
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
                                                        "listItemAlias": "LineStringCoordinates",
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
                                                        "name": "LineStringCoordinates",
                                                        "description": "GeoJSON fundamental geometry construct, array of two or more positions.\n",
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
                                                            "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                              },
                                              {
                                                "name": "LineString",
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
                                                    "description": "GeoJSON fundamental geometry construct, array of two or more positions.\n",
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
                                                    "required": false,
                                                    "format": null,
                                                    "example": "",
                                                    "children": [
                                                      {
                                                        "name": "Position",
                                                        "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                              },
                                              {
                                                "name": "MultiPolygon",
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
                                                        "listItemAlias": "array",
                                                        "listItemType": {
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
                                                        "required": true,
                                                        "format": null,
                                                        "example": null,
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
                                                                "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                              },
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
                                                    "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                              },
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
                                                            "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                  },
                                  {
                                    "name": "MultiLineString",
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
                                            "listItemAlias": "LineStringCoordinates",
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
                                            "name": "LineStringCoordinates",
                                            "description": "GeoJSON fundamental geometry construct, array of two or more positions.\n",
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
                                                "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                  },
                                  {
                                    "name": "FeatureCollection",
                                    "description": "GeoJSON 'FeatureCollection' object",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": null,
                                    "children": [
                                      {
                                        "name": "features",
                                        "description": null,
                                        "generalDescription": null,
                                        "type": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "FeatureCollectionTypes",
                                            "listItemType": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "Feature": {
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
                                            "name": "FeatureCollectionTypes",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "Feature": {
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
                                                "name": "Feature",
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
                                                    "name": "geometry",
                                                    "description": "Abstract type for all GeoJSON object except Feature and FeatureCollection",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "unionType",
                                                      "unionType": {
                                                        "subTypes": {
                                                          "MultiPoint": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "GeometryCollection": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "MultiLineString": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "LineString": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "MultiPolygon": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "Point": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "Polygon": {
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
                                                        "name": "MultiPoint",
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
                                                            "required": false,
                                                            "format": null,
                                                            "example": "",
                                                            "children": [
                                                              {
                                                                "name": "Position",
                                                                "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                                      },
                                                      {
                                                        "name": "GeometryCollection",
                                                        "description": "GeoJSON geometry collection\n\nGeometryCollections composed of a single part or a number of parts of a\nsingle type SHOULD be avoided when that single part or a single object\nof multipart type (MultiPoint, MultiLineString, or MultiPolygon) could\nbe used instead.\n",
                                                        "generalDescription": null,
                                                        "type": {
                                                          "type": "objectType",
                                                          "objectType": {}
                                                        },
                                                        "required": false,
                                                        "format": null,
                                                        "example": null,
                                                        "children": [
                                                          {
                                                            "name": "geometries",
                                                            "description": null,
                                                            "generalDescription": null,
                                                            "type": {
                                                              "type": "listType",
                                                              "listType": {
                                                                "listItemAlias": "Geometry",
                                                                "listItemType": {
                                                                  "type": "unionType",
                                                                  "unionType": {
                                                                    "subTypes": {
                                                                      "MultiPoint": {
                                                                        "type": "objectType",
                                                                        "objectType": {}
                                                                      },
                                                                      "GeometryCollection": {
                                                                        "type": "objectType",
                                                                        "objectType": {}
                                                                      },
                                                                      "MultiLineString": {
                                                                        "type": "objectType",
                                                                        "objectType": {}
                                                                      },
                                                                      "LineString": {
                                                                        "type": "objectType",
                                                                        "objectType": {}
                                                                      },
                                                                      "MultiPolygon": {
                                                                        "type": "objectType",
                                                                        "objectType": {}
                                                                      },
                                                                      "Point": {
                                                                        "type": "objectType",
                                                                        "objectType": {}
                                                                      },
                                                                      "Polygon": {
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
                                                                "name": "Geometry",
                                                                "description": "Abstract type for all GeoJSON object except Feature and FeatureCollection",
                                                                "generalDescription": null,
                                                                "type": {
                                                                  "type": "unionType",
                                                                  "unionType": {
                                                                    "subTypes": {
                                                                      "MultiPoint": {
                                                                        "type": "objectType",
                                                                        "objectType": {}
                                                                      },
                                                                      "GeometryCollection": {
                                                                        "type": "objectType",
                                                                        "objectType": {}
                                                                      },
                                                                      "MultiLineString": {
                                                                        "type": "objectType",
                                                                        "objectType": {}
                                                                      },
                                                                      "LineString": {
                                                                        "type": "objectType",
                                                                        "objectType": {}
                                                                      },
                                                                      "MultiPolygon": {
                                                                        "type": "objectType",
                                                                        "objectType": {}
                                                                      },
                                                                      "Point": {
                                                                        "type": "objectType",
                                                                        "objectType": {}
                                                                      },
                                                                      "Polygon": {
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
                                                      },
                                                      {
                                                        "name": "MultiLineString",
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
                                                                "listItemAlias": "LineStringCoordinates",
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
                                                                "name": "LineStringCoordinates",
                                                                "description": "GeoJSON fundamental geometry construct, array of two or more positions.\n",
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
                                                                    "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                                      },
                                                      {
                                                        "name": "LineString",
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
                                                            "description": "GeoJSON fundamental geometry construct, array of two or more positions.\n",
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
                                                            "required": false,
                                                            "format": null,
                                                            "example": "",
                                                            "children": [
                                                              {
                                                                "name": "Position",
                                                                "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                                      },
                                                      {
                                                        "name": "MultiPolygon",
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
                                                                "listItemAlias": "array",
                                                                "listItemType": {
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
                                                                "required": true,
                                                                "format": null,
                                                                "example": null,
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
                                                                        "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                                      },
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
                                                            "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                                      },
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
                                                                    "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                                  },
                                                  {
                                                    "name": "properties",
                                                    "description": "A `Feature` object has a member with the name \"properties\".  The\nvalue of the properties member is an object (any JSON object or a\nJSON null value).\n",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "mapType",
                                                      "mapType": {
                                                        "mapKeyAlias": "FeaturePropertyKey",
                                                        "mapKeyType": {
                                                          "type": "stringType",
                                                          "stringType": {}
                                                        },
                                                        "mapValueAlias": "any",
                                                        "mapValueType": {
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
                                                        "name": "FeaturePropertyKey",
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
                                                      }
                                                    ]
                                                  },
                                                  {
                                                    "name": "id",
                                                    "description": "If a `Feature` has a commonly used identifier, that identifier\nSHOULD be included as a member of the Feature object with the name\n\"id\", and the value of this member is either a JSON string or\nnumber.\n",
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
                                  },
                                  {
                                    "name": "LineString",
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
                                        "description": "GeoJSON fundamental geometry construct, array of two or more positions.\n",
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
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": [
                                          {
                                            "name": "Position",
                                            "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                  },
                                  {
                                    "name": "MultiPolygon",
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
                                            "listItemAlias": "array",
                                            "listItemType": {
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
                                            "required": true,
                                            "format": null,
                                            "example": null,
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
                                                    "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                  },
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
                                        "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                  },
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
                                                "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                  },
                                  {
                                    "name": "Feature",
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
                                        "name": "geometry",
                                        "description": "Abstract type for all GeoJSON object except Feature and FeatureCollection",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "MultiPoint": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "GeometryCollection": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "MultiLineString": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "LineString": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "MultiPolygon": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "Point": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "Polygon": {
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
                                            "name": "MultiPoint",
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
                                                "required": false,
                                                "format": null,
                                                "example": "",
                                                "children": [
                                                  {
                                                    "name": "Position",
                                                    "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                          },
                                          {
                                            "name": "GeometryCollection",
                                            "description": "GeoJSON geometry collection\n\nGeometryCollections composed of a single part or a number of parts of a\nsingle type SHOULD be avoided when that single part or a single object\nof multipart type (MultiPoint, MultiLineString, or MultiPolygon) could\nbe used instead.\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "objectType",
                                              "objectType": {}
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": null,
                                            "children": [
                                              {
                                                "name": "geometries",
                                                "description": null,
                                                "generalDescription": null,
                                                "type": {
                                                  "type": "listType",
                                                  "listType": {
                                                    "listItemAlias": "Geometry",
                                                    "listItemType": {
                                                      "type": "unionType",
                                                      "unionType": {
                                                        "subTypes": {
                                                          "MultiPoint": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "GeometryCollection": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "MultiLineString": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "LineString": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "MultiPolygon": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "Point": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "Polygon": {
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
                                                    "name": "Geometry",
                                                    "description": "Abstract type for all GeoJSON object except Feature and FeatureCollection",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "unionType",
                                                      "unionType": {
                                                        "subTypes": {
                                                          "MultiPoint": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "GeometryCollection": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "MultiLineString": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "LineString": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "MultiPolygon": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "Point": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "Polygon": {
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
                                          },
                                          {
                                            "name": "MultiLineString",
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
                                                    "listItemAlias": "LineStringCoordinates",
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
                                                    "name": "LineStringCoordinates",
                                                    "description": "GeoJSON fundamental geometry construct, array of two or more positions.\n",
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
                                                        "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                          },
                                          {
                                            "name": "LineString",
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
                                                "description": "GeoJSON fundamental geometry construct, array of two or more positions.\n",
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
                                                "required": false,
                                                "format": null,
                                                "example": "",
                                                "children": [
                                                  {
                                                    "name": "Position",
                                                    "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                          },
                                          {
                                            "name": "MultiPolygon",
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
                                                    "listItemAlias": "array",
                                                    "listItemType": {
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
                                                    "required": true,
                                                    "format": null,
                                                    "example": null,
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
                                                            "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                          },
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
                                                "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                          },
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
                                                        "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                      },
                                      {
                                        "name": "properties",
                                        "description": "A `Feature` object has a member with the name \"properties\".  The\nvalue of the properties member is an object (any JSON object or a\nJSON null value).\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "mapType",
                                          "mapType": {
                                            "mapKeyAlias": "FeaturePropertyKey",
                                            "mapKeyType": {
                                              "type": "stringType",
                                              "stringType": {}
                                            },
                                            "mapValueAlias": "any",
                                            "mapValueType": {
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
                                            "name": "FeaturePropertyKey",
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
                                          }
                                        ]
                                      },
                                      {
                                        "name": "id",
                                        "description": "If a `Feature` has a commonly used identifier, that identifier\nSHOULD be included as a member of the Feature object with the name\n\"id\", and the value of this member is either a JSON string or\nnumber.\n",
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
                                "name": "style",
                                "description": "Styling information for GeoJson geometry objects.",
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
                                    "name": "symbolStyle",
                                    "description": "Symbol to be rendered as part of the renderable content.",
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
                                        "name": "symbol",
                                        "description": "Information used load the symbol from the Symbol loading apis.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "solid": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "sdf": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "generic": {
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
                                            "name": "solid",
                                            "description": "Object for RGB value to use as union",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "objectType",
                                              "objectType": {}
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": null,
                                            "children": [
                                              {
                                                "name": "rgb",
                                                "description": "RGB values of the color encoded in hex as '#RRGGBB'",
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
                                            "name": "sdf",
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
                                                "name": "id",
                                                "description": "Unique identifier for a SDF symbol that can be used to fetch the SDF as a PNG.",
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
                                                "name": "color",
                                                "description": "Color to be applied to some component of a renderable.",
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
                                                    "name": "rgb",
                                                    "description": "RGB values of the color encoded in hex as '#RRGGBB'",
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
                                                    "name": "alpha",
                                                    "description": "Alpha value of the color in the [0, 255] range.",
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
                                          },
                                          {
                                            "name": "generic",
                                            "description": "Base generic symbol. Clients should always support rendering this symbol type.",
                                            "generalDescription": null,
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
                                                "description": "Unique identifier for a symbol that can be used to fetch the symbol as a PNG using loadGenericSymbol endpoint.\nThe ID is opaque and not meant to be parsed in any way.\n",
                                                "generalDescription": null,
                                                "type": {
                                                  "type": "stringType",
                                                  "stringType": {}
                                                },
                                                "required": true,
                                                "format": null,
                                                "example": "temp",
                                                "children": []
                                              }
                                            ]
                                          }
                                        ]
                                      },
                                      {
                                        "name": "size",
                                        "description": "Size in virtual pixels, accounting for high DPI displays. For browser applications these are CSS pixels or\ndevicePixelRatio.\n",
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
                                      },
                                      {
                                        "name": "opacity",
                                        "description": "Alpha value of the color in the [0, 255] range.",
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
                                    "name": "strokeStyle",
                                    "description": "Color to be applied to some component of a renderable.",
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
                                        "name": "color",
                                        "description": "This property is deprecated as reading it no longer encapsulates the full picture of a style. Opt to use pattern and opacity instead when possible.",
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
                                            "name": "rgb",
                                            "description": "RGB values of the color encoded in hex as '#RRGGBB'",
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
                                            "name": "alpha",
                                            "description": "Alpha value of the color in the [0, 255] range.",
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
                                        "name": "width",
                                        "description": "Size in virtual pixels, accounting for high DPI displays. For browser applications these are CSS pixels or\ndevicePixelRatio.\n",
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
                                      },
                                      {
                                        "name": "pattern",
                                        "description": "Information used load the symbol from the Symbol loading apis.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "solid": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "sdf": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "generic": {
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
                                            "name": "solid",
                                            "description": "Object for RGB value to use as union",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "objectType",
                                              "objectType": {}
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": null,
                                            "children": [
                                              {
                                                "name": "rgb",
                                                "description": "RGB values of the color encoded in hex as '#RRGGBB'",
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
                                            "name": "sdf",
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
                                                "name": "id",
                                                "description": "Unique identifier for a SDF symbol that can be used to fetch the SDF as a PNG.",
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
                                                "name": "color",
                                                "description": "Color to be applied to some component of a renderable.",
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
                                                    "name": "rgb",
                                                    "description": "RGB values of the color encoded in hex as '#RRGGBB'",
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
                                                    "name": "alpha",
                                                    "description": "Alpha value of the color in the [0, 255] range.",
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
                                          },
                                          {
                                            "name": "generic",
                                            "description": "Base generic symbol. Clients should always support rendering this symbol type.",
                                            "generalDescription": null,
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
                                                "description": "Unique identifier for a symbol that can be used to fetch the symbol as a PNG using loadGenericSymbol endpoint.\nThe ID is opaque and not meant to be parsed in any way.\n",
                                                "generalDescription": null,
                                                "type": {
                                                  "type": "stringType",
                                                  "stringType": {}
                                                },
                                                "required": true,
                                                "format": null,
                                                "example": "temp",
                                                "children": []
                                              }
                                            ]
                                          }
                                        ]
                                      },
                                      {
                                        "name": "opacity",
                                        "description": "Alpha value of the color in the [0, 255] range.",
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
                                    "name": "fillStyle",
                                    "description": "Fill to be applied to some component of a renderable.",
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
                                        "name": "color",
                                        "description": "This property is deprecated as reading it no longer encapsulates the full picture of a style. Opt to use pattern and opacity instead when possible.",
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
                                            "name": "rgb",
                                            "description": "RGB values of the color encoded in hex as '#RRGGBB'",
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
                                            "name": "alpha",
                                            "description": "Alpha value of the color in the [0, 255] range.",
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
                                        "name": "pattern",
                                        "description": "Information used load the symbol from the Symbol loading apis.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "solid": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "sdf": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "generic": {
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
                                            "name": "solid",
                                            "description": "Object for RGB value to use as union",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "objectType",
                                              "objectType": {}
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": null,
                                            "children": [
                                              {
                                                "name": "rgb",
                                                "description": "RGB values of the color encoded in hex as '#RRGGBB'",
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
                                            "name": "sdf",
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
                                                "name": "id",
                                                "description": "Unique identifier for a SDF symbol that can be used to fetch the SDF as a PNG.",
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
                                                "name": "color",
                                                "description": "Color to be applied to some component of a renderable.",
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
                                                    "name": "rgb",
                                                    "description": "RGB values of the color encoded in hex as '#RRGGBB'",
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
                                                    "name": "alpha",
                                                    "description": "Alpha value of the color in the [0, 255] range.",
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
                                          },
                                          {
                                            "name": "generic",
                                            "description": "Base generic symbol. Clients should always support rendering this symbol type.",
                                            "generalDescription": null,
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
                                                "description": "Unique identifier for a symbol that can be used to fetch the symbol as a PNG using loadGenericSymbol endpoint.\nThe ID is opaque and not meant to be parsed in any way.\n",
                                                "generalDescription": null,
                                                "type": {
                                                  "type": "stringType",
                                                  "stringType": {}
                                                },
                                                "required": true,
                                                "format": null,
                                                "example": "temp",
                                                "children": []
                                              }
                                            ]
                                          }
                                        ]
                                      },
                                      {
                                        "name": "opacity",
                                        "description": "Alpha value of the color in the [0, 255] range.",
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
                                    "name": "labelStyle",
                                    "description": "Text to be rendered as part of the renderable content.",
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
                                        "name": "color",
                                        "description": "Color to be applied to some component of a renderable.",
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
                                            "name": "rgb",
                                            "description": "RGB values of the color encoded in hex as '#RRGGBB'",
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
                                            "name": "alpha",
                                            "description": "Alpha value of the color in the [0, 255] range.",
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
                                        "name": "text",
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
                                        "name": "size",
                                        "description": "Size in virtual pixels, accounting for high DPI displays. For browser applications these are CSS pixels or\ndevicePixelRatio.\n",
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
                                  }
                                ]
                              }
                            ]
                          },
                          {
                            "name": "rasterTilesWebMercator",
                            "description": "Renderable content represented with raster tiles in the Web Mercator (EPSG:3857) projection, laid out with the\nsingle root tile, (z=0, x=0, y=0), covering the whole world. Construct the url using the url template supplied\nto load the raster tile.\nSee https://wiki.openstreetmap.org/wiki/Slippy_map_tilenames.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "url",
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
                                "name": "tileDisplayResolution",
                                "description": "Size in virtual pixels, accounting for high DPI displays. For browser applications these are CSS pixels or\ndevicePixelRatio.\n",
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
                              },
                              {
                                "name": "coveringGeometry",
                                "description": "GeoJSON object\n\nThe coordinate reference system for all GeoJSON coordinates is a\ngeographic coordinate reference system, using the World Geodetic System\n1984 (WGS 84) datum, with longitude and latitude units of decimal\ndegrees.\nThis is equivalent to the coordinate reference system identified by the\nOpen Geospatial Consortium (OGC) URN\nAn OPTIONAL third-position element SHALL be the height in meters above\nor below the WGS 84 reference ellipsoid.\nIn the absence of elevation values, applications sensitive to height or\ndepth SHOULD interpret positions as being at local ground or sea level.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "MultiPoint": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "GeometryCollection": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "MultiLineString": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "FeatureCollection": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "LineString": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "MultiPolygon": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "Point": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "Polygon": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "Feature": {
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
                                    "name": "MultiPoint",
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
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": [
                                          {
                                            "name": "Position",
                                            "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                  },
                                  {
                                    "name": "GeometryCollection",
                                    "description": "GeoJSON geometry collection\n\nGeometryCollections composed of a single part or a number of parts of a\nsingle type SHOULD be avoided when that single part or a single object\nof multipart type (MultiPoint, MultiLineString, or MultiPolygon) could\nbe used instead.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": null,
                                    "children": [
                                      {
                                        "name": "geometries",
                                        "description": null,
                                        "generalDescription": null,
                                        "type": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "Geometry",
                                            "listItemType": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "MultiPoint": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "GeometryCollection": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "MultiLineString": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "LineString": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "MultiPolygon": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "Point": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "Polygon": {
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
                                            "name": "Geometry",
                                            "description": "Abstract type for all GeoJSON object except Feature and FeatureCollection",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "MultiPoint": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "GeometryCollection": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "MultiLineString": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "LineString": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "MultiPolygon": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "Point": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "Polygon": {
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
                                                "name": "MultiPoint",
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
                                                    "required": false,
                                                    "format": null,
                                                    "example": "",
                                                    "children": [
                                                      {
                                                        "name": "Position",
                                                        "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                              },
                                              {
                                                "name": "GeometryCollection",
                                                "description": "GeoJSON geometry collection\n\nGeometryCollections composed of a single part or a number of parts of a\nsingle type SHOULD be avoided when that single part or a single object\nof multipart type (MultiPoint, MultiLineString, or MultiPolygon) could\nbe used instead.\n",
                                                "generalDescription": null,
                                                "type": {
                                                  "type": "objectType",
                                                  "objectType": {}
                                                },
                                                "required": false,
                                                "format": null,
                                                "example": null,
                                                "children": []
                                              },
                                              {
                                                "name": "MultiLineString",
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
                                                        "listItemAlias": "LineStringCoordinates",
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
                                                        "name": "LineStringCoordinates",
                                                        "description": "GeoJSON fundamental geometry construct, array of two or more positions.\n",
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
                                                            "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                              },
                                              {
                                                "name": "LineString",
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
                                                    "description": "GeoJSON fundamental geometry construct, array of two or more positions.\n",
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
                                                    "required": false,
                                                    "format": null,
                                                    "example": "",
                                                    "children": [
                                                      {
                                                        "name": "Position",
                                                        "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                              },
                                              {
                                                "name": "MultiPolygon",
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
                                                        "listItemAlias": "array",
                                                        "listItemType": {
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
                                                        "required": true,
                                                        "format": null,
                                                        "example": null,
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
                                                                "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                              },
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
                                                    "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                              },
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
                                                            "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                  },
                                  {
                                    "name": "MultiLineString",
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
                                            "listItemAlias": "LineStringCoordinates",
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
                                            "name": "LineStringCoordinates",
                                            "description": "GeoJSON fundamental geometry construct, array of two or more positions.\n",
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
                                                "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                  },
                                  {
                                    "name": "FeatureCollection",
                                    "description": "GeoJSON 'FeatureCollection' object",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": null,
                                    "children": [
                                      {
                                        "name": "features",
                                        "description": null,
                                        "generalDescription": null,
                                        "type": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "FeatureCollectionTypes",
                                            "listItemType": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "Feature": {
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
                                            "name": "FeatureCollectionTypes",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "Feature": {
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
                                                "name": "Feature",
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
                                                    "name": "geometry",
                                                    "description": "Abstract type for all GeoJSON object except Feature and FeatureCollection",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "unionType",
                                                      "unionType": {
                                                        "subTypes": {
                                                          "MultiPoint": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "GeometryCollection": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "MultiLineString": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "LineString": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "MultiPolygon": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "Point": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "Polygon": {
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
                                                        "name": "MultiPoint",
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
                                                            "required": false,
                                                            "format": null,
                                                            "example": "",
                                                            "children": [
                                                              {
                                                                "name": "Position",
                                                                "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                                      },
                                                      {
                                                        "name": "GeometryCollection",
                                                        "description": "GeoJSON geometry collection\n\nGeometryCollections composed of a single part or a number of parts of a\nsingle type SHOULD be avoided when that single part or a single object\nof multipart type (MultiPoint, MultiLineString, or MultiPolygon) could\nbe used instead.\n",
                                                        "generalDescription": null,
                                                        "type": {
                                                          "type": "objectType",
                                                          "objectType": {}
                                                        },
                                                        "required": false,
                                                        "format": null,
                                                        "example": null,
                                                        "children": [
                                                          {
                                                            "name": "geometries",
                                                            "description": null,
                                                            "generalDescription": null,
                                                            "type": {
                                                              "type": "listType",
                                                              "listType": {
                                                                "listItemAlias": "Geometry",
                                                                "listItemType": {
                                                                  "type": "unionType",
                                                                  "unionType": {
                                                                    "subTypes": {
                                                                      "MultiPoint": {
                                                                        "type": "objectType",
                                                                        "objectType": {}
                                                                      },
                                                                      "GeometryCollection": {
                                                                        "type": "objectType",
                                                                        "objectType": {}
                                                                      },
                                                                      "MultiLineString": {
                                                                        "type": "objectType",
                                                                        "objectType": {}
                                                                      },
                                                                      "LineString": {
                                                                        "type": "objectType",
                                                                        "objectType": {}
                                                                      },
                                                                      "MultiPolygon": {
                                                                        "type": "objectType",
                                                                        "objectType": {}
                                                                      },
                                                                      "Point": {
                                                                        "type": "objectType",
                                                                        "objectType": {}
                                                                      },
                                                                      "Polygon": {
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
                                                                "name": "Geometry",
                                                                "description": "Abstract type for all GeoJSON object except Feature and FeatureCollection",
                                                                "generalDescription": null,
                                                                "type": {
                                                                  "type": "unionType",
                                                                  "unionType": {
                                                                    "subTypes": {
                                                                      "MultiPoint": {
                                                                        "type": "objectType",
                                                                        "objectType": {}
                                                                      },
                                                                      "GeometryCollection": {
                                                                        "type": "objectType",
                                                                        "objectType": {}
                                                                      },
                                                                      "MultiLineString": {
                                                                        "type": "objectType",
                                                                        "objectType": {}
                                                                      },
                                                                      "LineString": {
                                                                        "type": "objectType",
                                                                        "objectType": {}
                                                                      },
                                                                      "MultiPolygon": {
                                                                        "type": "objectType",
                                                                        "objectType": {}
                                                                      },
                                                                      "Point": {
                                                                        "type": "objectType",
                                                                        "objectType": {}
                                                                      },
                                                                      "Polygon": {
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
                                                      },
                                                      {
                                                        "name": "MultiLineString",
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
                                                                "listItemAlias": "LineStringCoordinates",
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
                                                                "name": "LineStringCoordinates",
                                                                "description": "GeoJSON fundamental geometry construct, array of two or more positions.\n",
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
                                                                    "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                                      },
                                                      {
                                                        "name": "LineString",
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
                                                            "description": "GeoJSON fundamental geometry construct, array of two or more positions.\n",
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
                                                            "required": false,
                                                            "format": null,
                                                            "example": "",
                                                            "children": [
                                                              {
                                                                "name": "Position",
                                                                "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                                      },
                                                      {
                                                        "name": "MultiPolygon",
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
                                                                "listItemAlias": "array",
                                                                "listItemType": {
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
                                                                "required": true,
                                                                "format": null,
                                                                "example": null,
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
                                                                        "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                                      },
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
                                                            "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                                      },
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
                                                                    "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                                  },
                                                  {
                                                    "name": "properties",
                                                    "description": "A `Feature` object has a member with the name \"properties\".  The\nvalue of the properties member is an object (any JSON object or a\nJSON null value).\n",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "mapType",
                                                      "mapType": {
                                                        "mapKeyAlias": "FeaturePropertyKey",
                                                        "mapKeyType": {
                                                          "type": "stringType",
                                                          "stringType": {}
                                                        },
                                                        "mapValueAlias": "any",
                                                        "mapValueType": {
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
                                                        "name": "FeaturePropertyKey",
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
                                                      }
                                                    ]
                                                  },
                                                  {
                                                    "name": "id",
                                                    "description": "If a `Feature` has a commonly used identifier, that identifier\nSHOULD be included as a member of the Feature object with the name\n\"id\", and the value of this member is either a JSON string or\nnumber.\n",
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
                                  },
                                  {
                                    "name": "LineString",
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
                                        "description": "GeoJSON fundamental geometry construct, array of two or more positions.\n",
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
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": [
                                          {
                                            "name": "Position",
                                            "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                  },
                                  {
                                    "name": "MultiPolygon",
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
                                            "listItemAlias": "array",
                                            "listItemType": {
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
                                            "required": true,
                                            "format": null,
                                            "example": null,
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
                                                    "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                  },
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
                                        "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                  },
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
                                                "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                  },
                                  {
                                    "name": "Feature",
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
                                        "name": "geometry",
                                        "description": "Abstract type for all GeoJSON object except Feature and FeatureCollection",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "MultiPoint": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "GeometryCollection": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "MultiLineString": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "LineString": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "MultiPolygon": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "Point": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "Polygon": {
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
                                            "name": "MultiPoint",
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
                                                "required": false,
                                                "format": null,
                                                "example": "",
                                                "children": [
                                                  {
                                                    "name": "Position",
                                                    "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                          },
                                          {
                                            "name": "GeometryCollection",
                                            "description": "GeoJSON geometry collection\n\nGeometryCollections composed of a single part or a number of parts of a\nsingle type SHOULD be avoided when that single part or a single object\nof multipart type (MultiPoint, MultiLineString, or MultiPolygon) could\nbe used instead.\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "objectType",
                                              "objectType": {}
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": null,
                                            "children": [
                                              {
                                                "name": "geometries",
                                                "description": null,
                                                "generalDescription": null,
                                                "type": {
                                                  "type": "listType",
                                                  "listType": {
                                                    "listItemAlias": "Geometry",
                                                    "listItemType": {
                                                      "type": "unionType",
                                                      "unionType": {
                                                        "subTypes": {
                                                          "MultiPoint": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "GeometryCollection": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "MultiLineString": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "LineString": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "MultiPolygon": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "Point": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "Polygon": {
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
                                                    "name": "Geometry",
                                                    "description": "Abstract type for all GeoJSON object except Feature and FeatureCollection",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "unionType",
                                                      "unionType": {
                                                        "subTypes": {
                                                          "MultiPoint": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "GeometryCollection": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "MultiLineString": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "LineString": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "MultiPolygon": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "Point": {
                                                            "type": "objectType",
                                                            "objectType": {}
                                                          },
                                                          "Polygon": {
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
                                          },
                                          {
                                            "name": "MultiLineString",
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
                                                    "listItemAlias": "LineStringCoordinates",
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
                                                    "name": "LineStringCoordinates",
                                                    "description": "GeoJSON fundamental geometry construct, array of two or more positions.\n",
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
                                                        "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                          },
                                          {
                                            "name": "LineString",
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
                                                "description": "GeoJSON fundamental geometry construct, array of two or more positions.\n",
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
                                                "required": false,
                                                "format": null,
                                                "example": "",
                                                "children": [
                                                  {
                                                    "name": "Position",
                                                    "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                          },
                                          {
                                            "name": "MultiPolygon",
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
                                                    "listItemAlias": "array",
                                                    "listItemType": {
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
                                                    "required": true,
                                                    "format": null,
                                                    "example": null,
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
                                                            "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                          },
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
                                                "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                          },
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
                                                        "description": "GeoJSON fundamental geometry construct.\n\nA position is an array of numbers. There MUST be two or more elements.\nThe first two elements are longitude and latitude, precisely in that order and using decimal numbers.\nAltitude or elevation MAY be included as an optional third element.\n\nImplementations SHOULD NOT extend positions beyond three elements\nbecause the semantics of extra elements are unspecified and ambiguous.\nHistorically, some implementations have used a fourth element to carry\na linear referencing measure (sometimes denoted as \"M\") or a numerical\ntimestamp, but in most situations a parser will not be able to properly\ninterpret these values. The interpretation and meaning of additional\nelements is beyond the scope of this specification, and additional\nelements MAY be ignored by parsers.\n",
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
                                      },
                                      {
                                        "name": "properties",
                                        "description": "A `Feature` object has a member with the name \"properties\".  The\nvalue of the properties member is an object (any JSON object or a\nJSON null value).\n",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "mapType",
                                          "mapType": {
                                            "mapKeyAlias": "FeaturePropertyKey",
                                            "mapKeyType": {
                                              "type": "stringType",
                                              "stringType": {}
                                            },
                                            "mapValueAlias": "any",
                                            "mapValueType": {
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
                                            "name": "FeaturePropertyKey",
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
                                          }
                                        ]
                                      },
                                      {
                                        "name": "id",
                                        "description": "If a `Feature` has a commonly used identifier, that identifier\nSHOULD be included as a member of the Feature object with the name\n\"id\", and the value of this member is either a JSON string or\nnumber.\n",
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
                                "name": "style",
                                "description": "Styling information for raster tiles.",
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
                                    "name": "opacity",
                                    "description": "Alpha value of the color in the [0, 255] range.",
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
                      }
                    ]
                  }
                ]
              }
            ]
          },
          {
            "name": "sourcings",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "Sourcing",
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
                "name": "Sourcing",
                "description": "A reference to an individual unit of data Renderables were derived from.\n",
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
                    "description": "Globally unique ID for the sourcing within a session. The ID is opaque and not meant to be parsed in any way.\n",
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
                    "name": "content",
                    "description": "Information used to locate the Sourcing and its metadata.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "object": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "objectV2": {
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
                        "name": "object",
                        "description": "Information that could be used to identify an unique Foundry object.\n",
                        "generalDescription": null,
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
                            "description": "A unique identifier of a Foundry object type.",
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
                            "name": "primaryKey",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "mapType",
                              "mapType": {
                                "mapKeyAlias": "FoundryObjectPropertyTypeRid",
                                "mapKeyType": {
                                  "type": "stringType",
                                  "stringType": {}
                                },
                                "mapValueAlias": "FoundryObjectPropertyValueUntyped",
                                "mapValueType": {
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
                                "name": "FoundryObjectPropertyTypeRid",
                                "description": "A unique identifier of a Foundry object property.",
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
                                "name": "FoundryObjectPropertyValueUntyped",
                                "description": "The value of a Foundry object's property. The type of the property value is not preserved.",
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
                        "name": "objectV2",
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
                            "description": "A unique identifier of a Foundry object type.",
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
                            "name": "objectRid",
                            "description": "A unique identifier of an object.",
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
                    "name": "title",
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
          },
          {
            "name": "invocationStates",
            "description": "The state of the requested invocations, keyed by the `id` supplied in the request's `invocations`.",
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "InvocationId",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "InvocationState",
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
                "name": "InvocationId",
                "description": "Client supplied session-unique identifier for a specific invocation of a render function.",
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
                "name": "InvocationState",
                "description": "The state of an invocation.",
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
                    "name": "status",
                    "description": "The status of an invocation component.\n  - `error`: The component is non-functional.\n  - `warn`: The component is partially functional.\n  - `okay`: The component is fully functional.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "okay": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "warn": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "error": {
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
                        "name": "okay",
                        "description": "The component is fully functional.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "warn",
                        "description": "The component is partially functional.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "error",
                        "description": "The component is non-functional.",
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
      "example": ""
    },
    "errorResponses": [
      {
        "name": "RenderInvocationObjectPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not render the InvocationObject.",
        "parameters": []
      }
    ]
  }
}
```
