---
title: "Get Media Item Metadata"
source_url: "https://www.palantir.com/docs/foundry/api/v2/media-sets-v2-resources/media-sets/get-media-item-metadata/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Media Item Metadata

`GET /api/v2/mediasets/{mediaSetRid}/items/{mediaItemRid}/metadata`

Operation: `v2.getMediaItemMetadata`

Gets detailed metadata about the media item, including type-specific information
such as dimensions for images, duration for audio/video, page count for documents, etc.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getMediaItemMetadata",
    "path": "/api/v2/mediasets/{mediaSetRid}/items/{mediaItemRid}/metadata",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Gets detailed metadata about the media item, including type-specific information\nsuch as dimensions for images, duration for audio/video, page count for documents, etc.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-read`.\n",
    "scopes": [
      {
        "name": "api:mediasets-read"
      }
    ],
    "pathParameters": [
      {
        "name": "mediaSetRid",
        "description": "The RID of the media set.\n",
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
        "name": "mediaItemRid",
        "description": "The RID of the media item.\n",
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
    ],
    "queryParameters": [],
    "request": null,
    "response": {
      "body": {
        "name": "MediaItemMetadata",
        "description": "Detailed metadata about a media item, including type-specific information such as dimensions for images,\nduration for audio/video, page count for documents, etc.\n",
        "generalDescription": null,
        "type": {
          "type": "unionType",
          "unionType": {
            "subTypes": {
              "cad": {
                "type": "objectType",
                "objectType": {}
              },
              "document": {
                "type": "objectType",
                "objectType": {}
              },
              "imagery": {
                "type": "objectType",
                "objectType": {}
              },
              "spreadsheet": {
                "type": "objectType",
                "objectType": {}
              },
              "untyped": {
                "type": "objectType",
                "objectType": {}
              },
              "audio": {
                "type": "objectType",
                "objectType": {}
              },
              "model3d": {
                "type": "objectType",
                "objectType": {}
              },
              "video": {
                "type": "objectType",
                "objectType": {}
              },
              "dicom": {
                "type": "objectType",
                "objectType": {}
              },
              "email": {
                "type": "objectType",
                "objectType": {}
              }
            }
          }
        },
        "required": true,
        "format": null,
        "example": "{\"type\":\"imagery\",\"format\":\"PNG\",\"dimensions\":{\"width\":1920,\"height\":1080},\"sizeBytes\":2048576,\"sizeBytesLong\":\"2048576\"}",
        "children": [
          {
            "name": "cad",
            "description": "Metadata for CAD media items.",
            "generalDescription": null,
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
                "description": "The format of a CAD media item.",
                "generalDescription": null,
                "type": {
                  "type": "enumType",
                  "enumType": {
                    "items": [
                      "STEP"
                    ]
                  }
                },
                "required": true,
                "format": null,
                "example": "",
                "children": []
              },
              {
                "name": "sizeBytes",
                "description": "Deprecated: use `sizeBytesLong`. Saturates at 2,147,483,647 for items of 2 GiB or larger.\n",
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
                "name": "sizeBytesLong",
                "description": "The size of the media item in bytes.",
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
                "example": "72526847",
                "children": []
              },
              {
                "name": "units",
                "description": "Units declared in a CAD file.",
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
                    "name": "lengthUnit",
                    "description": "Raw declared length unit name, for example MILLIMETRE, METRE, INCH, or FOOT. Consumers should match\ncase-insensitively and tolerate unknown values.\n",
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
            "name": "document",
            "description": "Metadata for document media items.",
            "generalDescription": null,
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
                "description": "The format of a document media item.",
                "generalDescription": null,
                "type": {
                  "type": "enumType",
                  "enumType": {
                    "items": [
                      "PDF",
                      "DOC",
                      "DOCX",
                      "TXT",
                      "PPTX",
                      "RTF"
                    ]
                  }
                },
                "required": true,
                "format": null,
                "example": "",
                "children": []
              },
              {
                "name": "pages",
                "description": "The number of pages in the document.",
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
                "name": "sizeBytes",
                "description": "Deprecated: use `sizeBytesLong`. Saturates at 2,147,483,647 for items of 2 GiB or larger.\n",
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
                "name": "sizeBytesLong",
                "description": "The size of the media item in bytes.",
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
                "example": "72526847",
                "children": []
              },
              {
                "name": "title",
                "description": "The title of the document, if available.",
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
                "name": "author",
                "description": "The author of the document, if available.",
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
            "name": "imagery",
            "description": "Metadata for imagery (image) media items.",
            "generalDescription": null,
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
                "description": "The format of an imagery media item.",
                "generalDescription": null,
                "type": {
                  "type": "enumType",
                  "enumType": {
                    "items": [
                      "BMP",
                      "TIFF",
                      "NITF",
                      "JP2K",
                      "JPG",
                      "PNG",
                      "WEBP"
                    ]
                  }
                },
                "required": true,
                "format": null,
                "example": "",
                "children": []
              },
              {
                "name": "dimensions",
                "description": "The dimensions of an image.",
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
                    "name": "width",
                    "description": "The width of the image in pixels.",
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
                    "name": "height",
                    "description": "The height of the image in pixels.",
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
                "name": "bands",
                "description": "Information about the bands of the image, if available.",
                "generalDescription": null,
                "type": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "BandInfo",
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
                    "name": "BandInfo",
                    "description": "Information about a band in an image.",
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
                        "name": "dataType",
                        "description": "The data type of a band.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "UNDEFINED",
                              "BYTE",
                              "UINT16",
                              "INT16",
                              "UINT32",
                              "INT32",
                              "FLOAT32",
                              "FLOAT64",
                              "COMPLEX_INT16",
                              "COMPLEX_INT32",
                              "COMPLEX_FLOAT32",
                              "COMPLEX_FLOAT64",
                              "UINT64",
                              "INT64",
                              "INT8"
                            ]
                          }
                        },
                        "required": false,
                        "format": null,
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "colorInterpretation",
                        "description": "The color interpretation of a band.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "UNDEFINED",
                              "GRAY",
                              "PALETTE_INDEX",
                              "RED",
                              "GREEN",
                              "BLUE",
                              "ALPHA",
                              "HUE",
                              "SATURATION",
                              "LIGHTNESS",
                              "CYAN",
                              "MAGENTA",
                              "YELLOW",
                              "BLACK",
                              "Y_CB_CR_SPACE_Y",
                              "Y_CB_CR_SPACE_CB",
                              "Y_CB_CR_SPACE_CR"
                            ]
                          }
                        },
                        "required": false,
                        "format": null,
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "paletteInterpretation",
                        "description": "The palette interpretation of a band.",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "GRAY",
                              "RGB",
                              "RGBA",
                              "CMYK",
                              "HLS"
                            ]
                          }
                        },
                        "required": false,
                        "format": null,
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "unitInterpretation",
                        "description": "The unit interpretation for a band.",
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
                            "name": "unit",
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
                            "name": "scale",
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
                            "name": "offset",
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
                      }
                    ]
                  }
                ]
              },
              {
                "name": "attributes",
                "description": "The metadata attributes described in the image header in the form of a map <domain, <key, value>>.\nFor the default domain, or when the domain is not specified, the domain key will be the empty string (\"\").\n",
                "generalDescription": null,
                "type": {
                  "type": "mapType",
                  "mapType": {
                    "mapKeyAlias": "ImageAttributeDomain",
                    "mapKeyType": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "mapValueAlias": "map",
                    "mapValueType": {
                      "type": "mapType",
                      "mapType": {
                        "mapKeyAlias": "ImageAttributeKey",
                        "mapKeyType": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "mapValueAlias": "string",
                        "mapValueType": {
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
                    "name": "ImageAttributeDomain",
                    "description": "The domain of an image attribute.",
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
                    "name": "map",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "mapType",
                      "mapType": {
                        "mapKeyAlias": "ImageAttributeKey",
                        "mapKeyType": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "mapValueAlias": "string",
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
                        "name": "ImageAttributeKey",
                        "description": "The key of an image attribute within a domain.",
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
                  }
                ]
              },
              {
                "name": "iccProfile",
                "description": "The base64-encoded ICC profile for the image, if available.",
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
                "name": "geo",
                "description": "Embedded geo-referencing data for an image.",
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
                    "name": "crs",
                    "description": "The coordinate reference system for geo-referenced imagery.",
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
                        "name": "wkt",
                        "description": "The Well-Known Text representation of the CRS.",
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
                    "name": "geotransform",
                    "description": "An affine transformation for geo-referencing.",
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
                        "name": "xTranslate",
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
                        "name": "xScale",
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
                        "name": "xShear",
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
                        "name": "yTranslate",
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
                        "name": "yShear",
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
                        "name": "yScale",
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
                    "name": "gcpInfo",
                    "description": "A list of ground control points for geo-referencing.",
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
                        "name": "gcps",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "GroundControlPoint",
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
                            "name": "GroundControlPoint",
                            "description": "A ground control point for geo-referencing.",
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
                                "name": "pixX",
                                "description": "The pixel X coordinate.",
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
                                "name": "pixY",
                                "description": "The pixel Y coordinate.",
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
                                "name": "projX",
                                "description": "The projected X coordinate.",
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
                                "name": "projY",
                                "description": "The projected Y coordinate.",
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
                                "name": "projZ",
                                "description": "The projected Z coordinate.",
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
                          }
                        ]
                      }
                    ]
                  },
                  {
                    "name": "gpsData",
                    "description": "GPS location metadata extracted from EXIF data embedded in the image.",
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
                        "name": "latitude",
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
                        "name": "longitude",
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
                        "name": "altitude",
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
                  }
                ]
              },
              {
                "name": "pages",
                "description": "The number of pages associated with this image. Usually 1, but may be more for some formats\n(multi-page TIFFs, for example).\n",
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
                "name": "orientation",
                "description": "The orientation information as encoded in EXIF metadata.",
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
                    "name": "rotationAngle",
                    "description": "The rotation angle from EXIF orientation.",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "DEGREE_90",
                          "DEGREE_180",
                          "DEGREE_270",
                          "UNKNOWN"
                        ]
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": []
                  },
                  {
                    "name": "flipAxis",
                    "description": "The flip axis from EXIF orientation.",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "HORIZONTAL",
                          "VERTICAL",
                          "UNKNOWN"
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
                "name": "sizeBytes",
                "description": "Deprecated: use `sizeBytesLong`. Saturates at 2,147,483,647 for items of 2 GiB or larger.\n",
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
                "name": "sizeBytesLong",
                "description": "The size of the media item in bytes.",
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
                "example": "72526847",
                "children": []
              }
            ]
          },
          {
            "name": "spreadsheet",
            "description": "Metadata for spreadsheet media items.",
            "generalDescription": null,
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
                "description": "The format of a spreadsheet media item.",
                "generalDescription": null,
                "type": {
                  "type": "enumType",
                  "enumType": {
                    "items": [
                      "CSV",
                      "XLSX"
                    ]
                  }
                },
                "required": true,
                "format": null,
                "example": "",
                "children": []
              },
              {
                "name": "sheetNames",
                "description": "The names of the sheets in the spreadsheet.",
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
                "name": "sizeBytes",
                "description": "Deprecated: use `sizeBytesLong`. Saturates at 2,147,483,647 for items of 2 GiB or larger.\n",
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
                "name": "sizeBytesLong",
                "description": "The size of the media item in bytes.",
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
                "example": "72526847",
                "children": []
              },
              {
                "name": "title",
                "description": "The title of the spreadsheet, if available.",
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
                "name": "author",
                "description": "The author of the spreadsheet, if available.",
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
            "name": "untyped",
            "description": "Metadata for untyped media items (media items without a recognized type).",
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": false,
            "format": null,
            "example": null,
            "children": [
              {
                "name": "sizeBytes",
                "description": "Deprecated: use `sizeBytesLong`. Saturates at 2,147,483,647 for items of 2 GiB or larger.\n",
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
                "name": "sizeBytesLong",
                "description": "The size of the media item in bytes.",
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
                "example": "72526847",
                "children": []
              }
            ]
          },
          {
            "name": "audio",
            "description": "Metadata for audio media items.",
            "generalDescription": null,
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
                "description": "The format of an audio media item.",
                "generalDescription": null,
                "type": {
                  "type": "enumType",
                  "enumType": {
                    "items": [
                      "FLAC",
                      "MP2",
                      "MP3",
                      "MP4",
                      "NIST_SPHERE",
                      "OGG",
                      "WAV",
                      "WEBM"
                    ]
                  }
                },
                "required": true,
                "format": null,
                "example": "",
                "children": []
              },
              {
                "name": "specification",
                "description": "Technical specifications for audio media items.",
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
                    "name": "bitRate",
                    "description": "Approximate (average) bits per second of the audio, rounded up in case of a fractional average bits per second.\n",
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
                    "name": "durationSeconds",
                    "description": "Approximate duration of the audio, in seconds with up to two decimal digits (rounded up).\n",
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
                    "name": "numberOfChannels",
                    "description": "Number of audio channels in the audio stream.",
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
                "name": "sizeBytes",
                "description": "Deprecated: use `sizeBytesLong`. Saturates at 2,147,483,647 for items of 2 GiB or larger.\n",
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
                "name": "sizeBytesLong",
                "description": "The size of the media item in bytes.",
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
                "example": "72526847",
                "children": []
              }
            ]
          },
          {
            "name": "model3d",
            "description": "Metadata for 3D model media items.",
            "generalDescription": null,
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
                "description": "The format of a 3D model media item.",
                "generalDescription": null,
                "type": {
                  "type": "enumType",
                  "enumType": {
                    "items": [
                      "LAS",
                      "PLY",
                      "OBJ"
                    ]
                  }
                },
                "required": true,
                "format": null,
                "example": "",
                "children": []
              },
              {
                "name": "modelType",
                "description": "The type of 3D model representation.",
                "generalDescription": null,
                "type": {
                  "type": "enumType",
                  "enumType": {
                    "items": [
                      "POINT_CLOUD",
                      "MESH"
                    ]
                  }
                },
                "required": true,
                "format": null,
                "example": "",
                "children": []
              },
              {
                "name": "sizeBytes",
                "description": "Deprecated: use `sizeBytesLong`. Saturates at 2,147,483,647 for items of 2 GiB or larger.\n",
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
                "name": "sizeBytesLong",
                "description": "The size of the media item in bytes.",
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
                "example": "72526847",
                "children": []
              }
            ]
          },
          {
            "name": "video",
            "description": "Metadata for video media items.",
            "generalDescription": null,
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
                "description": "The format of a video media item.",
                "generalDescription": null,
                "type": {
                  "type": "enumType",
                  "enumType": {
                    "items": [
                      "MP4",
                      "MKV",
                      "MOV",
                      "TS",
                      "WEBM"
                    ]
                  }
                },
                "required": true,
                "format": null,
                "example": "",
                "children": []
              },
              {
                "name": "specification",
                "description": "Technical specifications for video media items.",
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
                    "name": "bitRate",
                    "description": "Approximate (average) bits per second of the video, rounded up in case of a fractional average bits per second.\n",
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
                    "name": "durationSeconds",
                    "description": "Approximate duration of the video, in seconds with up to two decimal digits (rounded up).\n",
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
                "name": "sizeBytes",
                "description": "Deprecated: use `sizeBytesLong`. Saturates at 2,147,483,647 for items of 2 GiB or larger.\n",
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
                "name": "sizeBytesLong",
                "description": "The size of the media item in bytes.",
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
                "example": "72526847",
                "children": []
              }
            ]
          },
          {
            "name": "dicom",
            "description": "Metadata for DICOM (Digital Imaging and Communications in Medicine) media items.",
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": false,
            "format": null,
            "example": null,
            "children": [
              {
                "name": "metaInformation",
                "description": "DICOM meta information.",
                "generalDescription": null,
                "type": {
                  "type": "unionType",
                  "unionType": {
                    "subTypes": {
                      "v1": {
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
                    "name": "v1",
                    "description": "DICOM meta information version 1.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": null,
                    "children": [
                      {
                        "name": "mediaStorageSop",
                        "description": "The Media Storage SOP (Service-Object Pair) Class UID, which identifies \nthe type of DICOM object stored (e.g., CT Image, MR Image).\n",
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
                        "name": "mediaStorageSopInstance",
                        "description": "The Media Storage SOP Instance UID.",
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
                        "name": "transferSyntax",
                        "description": "The Transfer Syntax UID, which specifies how the DICOM data is encoded \n(e.g., compression method, byte ordering).\n",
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
                "name": "mediaType",
                "description": "The type of DICOM media.",
                "generalDescription": null,
                "type": {
                  "type": "enumType",
                  "enumType": {
                    "items": [
                      "IMAGE",
                      "MULTI_FRAME_IMAGE",
                      "VIDEO",
                      "STRUCTURED_REPORT"
                    ]
                  }
                },
                "required": true,
                "format": null,
                "example": "",
                "children": []
              },
              {
                "name": "commonDataElements",
                "description": "Common DICOM data elements.",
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
                    "name": "numberFrames",
                    "description": "The number of frames in the DICOM file.",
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
                    "name": "modality",
                    "description": "DICOM modality code. A list of modalities and their meanings can be found in the DICOM specification. \nhttps://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.3.html#sect_C.7.3.1.1.1\n",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "AR",
                          "ASMT",
                          "AU",
                          "BDUS",
                          "BI",
                          "BMD",
                          "CR",
                          "CT",
                          "CTPROTOCOL",
                          "DG",
                          "DOC",
                          "DX",
                          "ECG",
                          "EPS",
                          "ES",
                          "FID",
                          "GM",
                          "HC",
                          "HD",
                          "IO",
                          "IOL",
                          "IVOCT",
                          "IVUS",
                          "KER",
                          "KO",
                          "LEN",
                          "LS",
                          "MG",
                          "MR",
                          "M3D",
                          "NM",
                          "OAM",
                          "OCT",
                          "OP",
                          "OPM",
                          "OPT",
                          "OPTBSV",
                          "OPTENF",
                          "OPV",
                          "OSS",
                          "OT",
                          "PLAN",
                          "PR",
                          "PT",
                          "PX",
                          "REG",
                          "RESP",
                          "RF",
                          "RG",
                          "RTDOSE",
                          "RTIMAGE",
                          "RTINTENT",
                          "RTPLAN",
                          "RTRAD",
                          "RTRECORD",
                          "RTSEGANN",
                          "RTSTRUCT",
                          "RWV",
                          "SEG",
                          "SM",
                          "SMR",
                          "SR",
                          "SRF",
                          "STAIN",
                          "TEXTUREMAP",
                          "TG",
                          "US",
                          "VA",
                          "XA",
                          "XC",
                          "AS",
                          "CD",
                          "CF",
                          "CP",
                          "CS",
                          "DD",
                          "DF",
                          "DM",
                          "DS",
                          "EC",
                          "FA",
                          "FS",
                          "LP",
                          "MA",
                          "MS",
                          "OPR",
                          "ST",
                          "VF"
                        ]
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": []
                  },
                  {
                    "name": "patientId",
                    "description": "The patient ID.",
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
                    "name": "studyId",
                    "description": "The study ID.",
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
                    "name": "studyUid",
                    "description": "The study UID.",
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
                    "name": "seriesUid",
                    "description": "The series UID.",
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
                    "name": "studyTime",
                    "description": "The study time.",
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
                    "example": "",
                    "children": []
                  },
                  {
                    "name": "seriesTime",
                    "description": "The series time.",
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
                    "example": "",
                    "children": []
                  }
                ]
              },
              {
                "name": "otherDataElements",
                "description": "The data elements for a particular DICOM file outside of the media contained within it and the\ndata elements within the commonDataElements field.\n",
                "generalDescription": null,
                "type": {
                  "type": "mapType",
                  "mapType": {
                    "mapKeyAlias": "DicomDataElementKey",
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
                    "name": "DicomDataElementKey",
                    "description": "The key of a DICOM data element.",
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
                "name": "sizeBytes",
                "description": "Deprecated: use `sizeBytesLong`. Saturates at 2,147,483,647 for items of 2 GiB or larger.\n",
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
                "name": "sizeBytesLong",
                "description": "The size of the media item in bytes.",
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
                "example": "72526847",
                "children": []
              }
            ]
          },
          {
            "name": "email",
            "description": "Metadata for email media items.",
            "generalDescription": null,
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
                "description": "The format of an email media item.",
                "generalDescription": null,
                "type": {
                  "type": "enumType",
                  "enumType": {
                    "items": [
                      "EML"
                    ]
                  }
                },
                "required": true,
                "format": null,
                "example": "",
                "children": []
              },
              {
                "name": "sizeBytes",
                "description": "Deprecated: use `sizeBytesLong`. Saturates at 2,147,483,647 for items of 2 GiB or larger.\n",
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
                "name": "sizeBytesLong",
                "description": "The size of the media item in bytes.",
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
                "example": "72526847",
                "children": []
              },
              {
                "name": "sender",
                "description": "The sender(s) of the email.",
                "generalDescription": null,
                "type": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "Mailbox",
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
                    "name": "Mailbox",
                    "description": "An email mailbox with an optional display name and email address.",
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
                        "description": "The display name of the mailbox.",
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
                        "name": "emailAddress",
                        "description": "The email address of the mailbox.",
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
                "name": "date",
                "description": "The date the email was sent.",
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
                "name": "attachmentCount",
                "description": "The number of attachments in the email.",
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
                "name": "to",
                "description": "The recipient(s) of the email.",
                "generalDescription": null,
                "type": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "MailboxOrGroup",
                    "listItemType": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "mailbox": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "group": {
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
                    "name": "MailboxOrGroup",
                    "description": "Either a mailbox or a group of mailboxes.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "mailbox": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "group": {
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
                        "name": "mailbox",
                        "description": "A wrapper for a mailbox in the MailboxOrGroup union.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "mailbox",
                            "description": "An email mailbox with an optional display name and email address.",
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
                                "name": "displayName",
                                "description": "The display name of the mailbox.",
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
                                "name": "emailAddress",
                                "description": "The email address of the mailbox.",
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
                        "name": "group",
                        "description": "A wrapper for a group in the MailboxOrGroup union.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "group",
                            "description": "A named group of mailboxes.",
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
                                "name": "groupName",
                                "description": "The name of the group.",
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
                                "name": "mailboxes",
                                "description": "The mailboxes in the group.",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "Mailbox",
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
                                    "name": "Mailbox",
                                    "description": "An email mailbox with an optional display name and email address.",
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
                                        "description": "The display name of the mailbox.",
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
                                        "name": "emailAddress",
                                        "description": "The email address of the mailbox.",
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
              {
                "name": "cc",
                "description": "The CC recipient(s) of the email.",
                "generalDescription": null,
                "type": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "MailboxOrGroup",
                    "listItemType": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "mailbox": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "group": {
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
                    "name": "MailboxOrGroup",
                    "description": "Either a mailbox or a group of mailboxes.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "mailbox": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "group": {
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
                        "name": "mailbox",
                        "description": "A wrapper for a mailbox in the MailboxOrGroup union.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "mailbox",
                            "description": "An email mailbox with an optional display name and email address.",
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
                                "name": "displayName",
                                "description": "The display name of the mailbox.",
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
                                "name": "emailAddress",
                                "description": "The email address of the mailbox.",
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
                        "name": "group",
                        "description": "A wrapper for a group in the MailboxOrGroup union.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "group",
                            "description": "A named group of mailboxes.",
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
                                "name": "groupName",
                                "description": "The name of the group.",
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
                                "name": "mailboxes",
                                "description": "The mailboxes in the group.",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "Mailbox",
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
                                    "name": "Mailbox",
                                    "description": "An email mailbox with an optional display name and email address.",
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
                                        "description": "The display name of the mailbox.",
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
                                        "name": "emailAddress",
                                        "description": "The email address of the mailbox.",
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
              {
                "name": "subject",
                "description": "The subject of the email.",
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
                "name": "attachments",
                "description": "The attachments of the email.",
                "generalDescription": null,
                "type": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "EmailAttachment",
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
                    "name": "EmailAttachment",
                    "description": "Metadata about an email attachment.",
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
                        "name": "attachmentIndex",
                        "description": "The index of the attachment in the email.",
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
                        "name": "fileName",
                        "description": "The file name of the attachment, if available.",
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
                        "name": "mimeType",
                        "description": "The verified MIME type of the attachment.",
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
      "example": "{\"type\":\"imagery\",\"format\":\"PNG\",\"dimensions\":{\"width\":1920,\"height\":1080},\"sizeBytes\":2048576,\"sizeBytesLong\":\"2048576\"}"
    },
    "errorResponses": []
  }
}
```
