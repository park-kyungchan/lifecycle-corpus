---
title: "Transform Media Item"
source_url: "https://www.palantir.com/docs/foundry/api/v2/media-sets-v2-resources/media-sets/transform-media-item/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Transform Media Item

`POST /api/v2/mediasets/{mediaSetRid}/items/{mediaItemRid}/transform`

Operation: `v2.transformMediaItem`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Initiates a transformation on a media item. Returns a job ID that can be used to check the status and retrieve 
the result of the transformation.

Transforming a media item requires that you are able to read the media item, either via `api:mediasets-read` or
via a `MediaItemReadToken`


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-transform`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.transformMediaItem",
    "path": "/api/v2/mediasets/{mediaSetRid}/items/{mediaItemRid}/transform",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nInitiates a transformation on a media item. Returns a job ID that can be used to check the status and retrieve \nthe result of the transformation.\n\nTransforming a media item requires that you are able to read the media item, either via `api:mediasets-read` or\nvia a `MediaItemReadToken`\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-transform`.\n",
    "scopes": [
      {
        "name": "api:mediasets-transform"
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
    "request": {
      "body": {
        "name": "TransformMediaItemRequest",
        "description": "Request to transform a media item.",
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
            "name": "transformation",
            "description": "A transformation to apply to a media item. Each variant specifies the type of transformation\nand any parameters required for the operation.\n",
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "emailToText": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "image": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "spreadsheetToText": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "videoToAudio": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "audioToText": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "emailToAttachment": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "videoToArchive": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "videoToText": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "imageToText": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "videoToImage": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "video": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "imageToDocument": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "dicomToImage": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "documentToDocument": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "documentToImage": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "imageToEmbedding": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "audio": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "documentToText": {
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
                "name": "emailToText",
                "description": "Extracts text content from email.",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "operation",
                    "description": "The operation to perform for email to text extraction.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "getEmailBody": {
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
                        "name": "getEmailBody",
                        "description": "Gets the email body in the specified format.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "outputFormat",
                            "description": "The output format for email body extraction.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "TEXT",
                                  "HTML"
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
                "name": "image",
                "description": "Transforms images with multiple operations applied in sequence.\nOperations are applied in the order they appear in the list.\n",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "encoding",
                    "description": "The output format for encoding imagery.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "jpg": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "tiff": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "png": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "webp": {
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
                        "name": "jpg",
                        "description": "JPEG image format.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "tiff",
                        "description": "TIFF image format.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "png",
                        "description": "PNG image format.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "webp",
                        "description": "WebP image format.",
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
                    "name": "operations",
                    "description": "The list of operations to apply to the image, in order.",
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "ImageOperation",
                        "listItemType": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "rotate": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "resizeToFitBoundingBox": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "encrypt": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "contrast": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "tile": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "resize": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "annotate": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "decrypt": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "crop": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "grayscale": {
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
                        "name": "ImageOperation",
                        "description": "An operation to perform on an image.",
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "rotate": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "resizeToFitBoundingBox": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "encrypt": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "contrast": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "tile": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "resize": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "annotate": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "decrypt": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "crop": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "grayscale": {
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
                            "name": "rotate",
                            "description": "Rotates an image clockwise by the specified angle.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "angle",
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
                                "required": true,
                                "format": null,
                                "example": "",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "resizeToFitBoundingBox",
                            "description": "Resizes an image to maximally fit within a bounding box while preserving aspect ratio.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "width",
                                "description": "The width of the bounding box in pixels.",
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
                                "description": "The height of the bounding box in pixels.",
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
                            "name": "encrypt",
                            "description": "Encrypts bounding boxes in an image using a commutative encryption algorithm.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "polygons",
                                "description": "The polygons defining the regions to encrypt.",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "ImageRegionPolygon",
                                    "listItemType": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "ImagePixelCoordinate",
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
                                    "name": "ImageRegionPolygon",
                                    "description": "Polygon drawn by connecting adjacent coordinates in the list with straight lines.\nA line is drawn between the last and first coordinates in the list to create a closed shape.\nUsed to define regions in an image for operations like encryption/decryption.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "ImagePixelCoordinate",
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
                                        "name": "ImagePixelCoordinate",
                                        "description": "Coordinate of a pixel in an image (x, y). Top left corner of the image is (0, 0).\n",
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
                                            "name": "x",
                                            "description": "Coordinate on the x-axis (width).",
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
                                            "name": "y",
                                            "description": "Coordinate on the y-axis (height).",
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
                                "name": "cipherLicenseRid",
                                "description": "The resource identifier for the cipher license.",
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
                            "name": "contrast",
                            "description": "Applies contrast adjustments to an image.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "contrastType",
                                "description": "The type of contrast adjustment to apply.",
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "equalize": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "rayleigh": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "binarize": {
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
                                    "name": "equalize",
                                    "description": "Equalizes the histogram of an image to improve contrast.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": null,
                                    "children": []
                                  },
                                  {
                                    "name": "rayleigh",
                                    "description": "Applies Rayleigh distribution-based contrast adjustment.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": null,
                                    "children": [
                                      {
                                        "name": "sigma",
                                        "description": "The scaling parameter for the Rayleigh distribution (0-1).",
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
                                    "name": "binarize",
                                    "description": "Binarize contrast operation.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": null,
                                    "children": [
                                      {
                                        "name": "threshold",
                                        "description": "The threshold value (0-255). Pixels with intensity below this value become black,\nothers become white. If not specified, the threshold is computed automatically.\n",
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
                            "name": "tile",
                            "description": "Generates Slippy map tiles (EPSG 3857) from a geo-embedded image.\nOnly supported for geo-embedded TIFF and NITF images with at most 100M square pixels.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "zoom",
                                "description": "The zoom level of the tile.",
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
                                "name": "x",
                                "description": "The x coordinate of the tile.",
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
                                "name": "y",
                                "description": "The y coordinate of the tile.",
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
                            "name": "resize",
                            "description": "Resizes an image to the specified dimensions.\nIf only one dimension is specified, the other is calculated to preserve aspect ratio.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "height",
                                "description": "The desired height in pixels.",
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
                                "name": "width",
                                "description": "The desired width in pixels.",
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
                                "name": "autoOrient",
                                "description": "Whether to automatically orient the image based on EXIF metadata.\n",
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
                            "name": "annotate",
                            "description": "Annotates an image with bounding boxes, labels, and colors.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "annotations",
                                "description": "The list of annotations to draw on the image.",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "Annotation",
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
                                    "name": "Annotation",
                                    "description": "An annotation to draw on an image.",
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
                                        "name": "geometry",
                                        "description": "The geometry for an annotation.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "boundingBox": {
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
                                            "name": "boundingBox",
                                            "description": "A rectangular bounding box geometry for annotations.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "objectType",
                                              "objectType": {}
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": null,
                                            "children": [
                                              {
                                                "name": "boundingBox",
                                                "description": "A rectangular bounding box for annotations.",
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
                                                    "name": "left",
                                                    "description": "The left coordinate of the bounding box.",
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
                                                    "name": "top",
                                                    "description": "The top coordinate of the bounding box.",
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
                                                    "name": "width",
                                                    "description": "The width of the bounding box.",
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
                                                    "name": "height",
                                                    "description": "The height of the bounding box.",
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
                                        "name": "label",
                                        "description": "An optional text label to display with the annotation.",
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
                                        "name": "color",
                                        "description": "An RGBA color value.",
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
                                            "name": "r",
                                            "description": "Red component (0-255).",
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
                                            "name": "g",
                                            "description": "Green component (0-255).",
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
                                            "name": "b",
                                            "description": "Blue component (0-255).",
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
                                            "name": "a",
                                            "description": "Alpha component (0-1, where 0 is transparent and 1 is opaque).",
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
                                        "name": "thickness",
                                        "description": "The thickness of the annotation lines.",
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
                                        "name": "fontSize",
                                        "description": "The font size for the label text.",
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
                            "name": "decrypt",
                            "description": "Decrypts bounding boxes in an image using a commutative encryption algorithm.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "polygons",
                                "description": "The polygons defining the regions to decrypt.",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "ImageRegionPolygon",
                                    "listItemType": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "ImagePixelCoordinate",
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
                                    "name": "ImageRegionPolygon",
                                    "description": "Polygon drawn by connecting adjacent coordinates in the list with straight lines.\nA line is drawn between the last and first coordinates in the list to create a closed shape.\nUsed to define regions in an image for operations like encryption/decryption.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "ImagePixelCoordinate",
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
                                        "name": "ImagePixelCoordinate",
                                        "description": "Coordinate of a pixel in an image (x, y). Top left corner of the image is (0, 0).\n",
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
                                            "name": "x",
                                            "description": "Coordinate on the x-axis (width).",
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
                                            "name": "y",
                                            "description": "Coordinate on the y-axis (height).",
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
                                "name": "cipherLicenseRid",
                                "description": "The resource identifier for the cipher license.",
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
                            "name": "crop",
                            "description": "Crops an image to a rectangular sub-window.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": null,
                            "children": [
                              {
                                "name": "xOffset",
                                "description": "The x offset in pixels from the left hand side of the image.",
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
                                "name": "yOffset",
                                "description": "The y offset in pixels from the top of the image.",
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
                                "name": "width",
                                "description": "The width of the cropping box in pixels.",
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
                                "description": "The height of the cropping box in pixels.",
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
                            "name": "grayscale",
                            "description": "Converts an image to grayscale.",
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
                "name": "spreadsheetToText",
                "description": "Converts spreadsheet data to text/JSON.",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "operation",
                    "description": "The operation to perform for spreadsheet to text conversion.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "convertSheetToJson": {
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
                        "name": "convertSheetToJson",
                        "description": "Converts a specified sheet to JSON format.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "sheetName",
                            "description": "The sheet name.",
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
                "name": "videoToAudio",
                "description": "Extracts audio from video.",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "encoding",
                    "description": "The output format for encoding audio.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "mp3": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "wav": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "ts": {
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
                        "name": "mp3",
                        "description": "MP3 audio format.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "wav",
                        "description": "WAV audio format with optional sample rate and channel layout.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "sampleRate",
                            "description": "The sample rate in Hz. Defaults to 44100 Hz if not specified.",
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
                            "name": "audioChannelLayout",
                            "description": "The audio channel layout configuration.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "numberOfChannels": {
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
                                "name": "numberOfChannels",
                                "description": "Specifies the number of audio channels. Defaults to 2 (stereo).",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "numberOfChannels",
                                    "description": "The number of audio channels.",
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
                        "name": "ts",
                        "description": "MPEG Transport Stream audio container format.",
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
                    "name": "operation",
                    "description": "The operation to perform for video to audio conversion.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "extractAudio": {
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
                        "name": "extractAudio",
                        "description": "Extracts the first audio stream from the video unchanged.",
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
                "name": "audioToText",
                "description": "Converts audio to text.",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "operation",
                    "description": "The operation to perform for audio to text conversion.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "transcribe": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "waveform": {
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
                        "name": "transcribe",
                        "description": "Transcribes speech in audio to text.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "language",
                            "description": "Language codes for audio transcription.\nIf not specified, the language will be auto-detected from the first 30 seconds of audio.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "AF",
                                  "AM",
                                  "AR",
                                  "AS",
                                  "AZ",
                                  "BA",
                                  "BE",
                                  "BG",
                                  "BN",
                                  "BO",
                                  "BR",
                                  "BS",
                                  "CA",
                                  "CS",
                                  "CY",
                                  "DA",
                                  "DE",
                                  "EL",
                                  "EN",
                                  "ES",
                                  "ET",
                                  "EU",
                                  "FA",
                                  "FI",
                                  "FO",
                                  "FR",
                                  "GL",
                                  "GU",
                                  "HA",
                                  "HAW",
                                  "HE",
                                  "HI",
                                  "HR",
                                  "HT",
                                  "HU",
                                  "HY",
                                  "ID",
                                  "IS",
                                  "IT",
                                  "JA",
                                  "JW",
                                  "KA",
                                  "KK",
                                  "KM",
                                  "KN",
                                  "KO",
                                  "LA",
                                  "LB",
                                  "LN",
                                  "LO",
                                  "LT",
                                  "LV",
                                  "MG",
                                  "MI",
                                  "MK",
                                  "ML",
                                  "MN",
                                  "MR",
                                  "MS",
                                  "MT",
                                  "MY",
                                  "NE",
                                  "NL",
                                  "NN",
                                  "NO",
                                  "OC",
                                  "PA",
                                  "PL",
                                  "PS",
                                  "PT",
                                  "RO",
                                  "RU",
                                  "SA",
                                  "SD",
                                  "SI",
                                  "SK",
                                  "SL",
                                  "SN",
                                  "SO",
                                  "SQ",
                                  "SR",
                                  "SU",
                                  "SV",
                                  "SW",
                                  "TA",
                                  "TE",
                                  "TG",
                                  "TH",
                                  "TK",
                                  "TL",
                                  "TR",
                                  "TT",
                                  "UK",
                                  "UR",
                                  "UZ",
                                  "VI",
                                  "YI",
                                  "YO",
                                  "YUE",
                                  "ZH",
                                  "AFRIKAANS",
                                  "ALBANIAN",
                                  "AMHARIC",
                                  "ARABIC",
                                  "ARMENIAN",
                                  "ASSAMESE",
                                  "AZERBAIJANI",
                                  "BASHKIR",
                                  "BASQUE",
                                  "BELARUSIAN",
                                  "BENGALI",
                                  "BOSNIAN",
                                  "BRETON",
                                  "BULGARIAN",
                                  "BURMESE",
                                  "CANTONESE",
                                  "CASTILIAN",
                                  "CATALAN",
                                  "CHINESE",
                                  "CROATIAN",
                                  "CZECH",
                                  "DANISH",
                                  "DUTCH",
                                  "ENGLISH",
                                  "ESTONIAN",
                                  "FAROESE",
                                  "FINNISH",
                                  "FLEMISH",
                                  "FRENCH",
                                  "GALICIAN",
                                  "GEORGIAN",
                                  "GERMAN",
                                  "GREEK",
                                  "GUJARATI",
                                  "HAITIAN",
                                  "HAITIAN_CREOLE",
                                  "HAUSA",
                                  "HAWAIIAN",
                                  "HEBREW",
                                  "HINDI",
                                  "HUNGARIAN",
                                  "ICELANDIC",
                                  "INDONESIAN",
                                  "ITALIAN",
                                  "JAPANESE",
                                  "JAVANESE",
                                  "KANNADA",
                                  "KAZAKH",
                                  "KHMER",
                                  "KOREAN",
                                  "LAO",
                                  "LATIN",
                                  "LATVIAN",
                                  "LETZEBURGESCH",
                                  "LINGALA",
                                  "LITHUANIAN",
                                  "LUXEMBOURGISH",
                                  "MACEDONIAN",
                                  "MALAGASY",
                                  "MALAY",
                                  "MALAYALAM",
                                  "MALTESE",
                                  "MANDARIN",
                                  "MAORI",
                                  "MARATHI",
                                  "MOLDAVIAN",
                                  "MOLDOVAN",
                                  "MONGOLIAN",
                                  "MYANMAR",
                                  "NEPALI",
                                  "NORWEGIAN",
                                  "NYNORSK",
                                  "OCCITAN",
                                  "PANJABI",
                                  "PASHTO",
                                  "PERSIAN",
                                  "POLISH",
                                  "PORTUGUESE",
                                  "PUNJABI",
                                  "PUSHTO",
                                  "ROMANIAN",
                                  "RUSSIAN",
                                  "SANSKRIT",
                                  "SERBIAN",
                                  "SHONA",
                                  "SINDHI",
                                  "SINHALA",
                                  "SINHALESE",
                                  "SLOVAK",
                                  "SLOVENIAN",
                                  "SOMALI",
                                  "SPANISH",
                                  "SUNDANESE",
                                  "SWAHILI",
                                  "SWEDISH",
                                  "TAGALOG",
                                  "TAJIK",
                                  "TAMIL",
                                  "TATAR",
                                  "TELUGU",
                                  "THAI",
                                  "TIBETAN",
                                  "TURKISH",
                                  "TURKMEN",
                                  "UKRAINIAN",
                                  "URDU",
                                  "UZBEK",
                                  "VALENCIAN",
                                  "VIETNAMESE",
                                  "WELSH",
                                  "YIDDISH",
                                  "YORUBA"
                                ]
                              }
                            },
                            "required": false,
                            "format": null,
                            "example": "",
                            "children": []
                          },
                          {
                            "name": "diarize",
                            "description": "Whether to perform speaker diarization. Defaults to false.\nNot supported in economical performance mode.\n",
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
                            "name": "outputFormat",
                            "description": "The output format for transcription results.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "plainTextNoSegmentData": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "json": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "pttml": {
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
                                "name": "plainTextNoSegmentData",
                                "description": "Plain text transcription output format.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "addTimestamps",
                                    "description": "Whether to include timestamps in the output.",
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
                                "name": "json",
                                "description": "JSON transcription output format.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "pttml",
                                "description": "PTTML (Palantir Timed Text Markup Language) transcription output format.",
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
                            "name": "performanceMode",
                            "description": "The performance mode for transcription.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MORE_ECONOMICAL",
                                  "MORE_PERFORMANT"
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
                        "name": "waveform",
                        "description": "Generates waveform visualization data from audio.\nReturns JSON with normalized doubles (0-1) representing amplitude.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "peaksPerSecond",
                            "description": "The number of peaks per second (1-1000).",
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
                "name": "emailToAttachment",
                "description": "Extracts attachments from email.",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "operation",
                    "description": "The operation to perform for email to attachment extraction.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "getEmailAttachment": {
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
                        "name": "getEmailAttachment",
                        "description": "Retrieves the bytes of an email attachment by index.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "mimeType",
                            "description": "The MIME type of the attachment. Must match the metadata attachment MIME type.\n",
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
                            "name": "attachmentIndex",
                            "description": "The attachment index.",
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
                "name": "videoToArchive",
                "description": "Extracts video frames to an archive format.",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "encoding",
                    "description": "The output format for encoding archives.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "tar": {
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
                        "name": "tar",
                        "description": "TAR archive format.",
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
                    "name": "operation",
                    "description": "The operation to perform for video to archive conversion.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "extractSceneFrames": {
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
                        "name": "extractSceneFrames",
                        "description": "Extracts all scene frames from a video as images in an archive.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "encoding",
                            "description": "The output format for encoding imagery.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "jpg": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "tiff": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "png": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "webp": {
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
                                "name": "jpg",
                                "description": "JPEG image format.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "tiff",
                                "description": "TIFF image format.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "png",
                                "description": "PNG image format.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "webp",
                                "description": "WebP image format.",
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
                            "name": "sceneScore",
                            "description": "The sensitivity threshold for scene detection.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MORE_SENSITIVE",
                                  "STANDARD",
                                  "LESS_SENSITIVE"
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
                "name": "videoToText",
                "description": "Extracts metadata from video as text/JSON.",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "operation",
                    "description": "The operation to perform for video to text conversion.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "getTimestampsForSceneFrames": {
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
                        "name": "getTimestampsForSceneFrames",
                        "description": "Returns a list of timestamps for scene frames in the video as JSON.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "sceneScore",
                            "description": "The sensitivity threshold for scene detection.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MORE_SENSITIVE",
                                  "STANDARD",
                                  "LESS_SENSITIVE"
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
                "name": "imageToText",
                "description": "Extracts text from images.",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "operation",
                    "description": "The operation to perform for image to text conversion.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "extractLayoutAwareTextV2": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "extractTextV2": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "extractLayoutAwareContent": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "ocr": {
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
                        "name": "extractLayoutAwareTextV2",
                        "description": "Extracts text blocks and bounding boxes from an image as structured JSON.\nReplaces the deprecated `imageToText.extractLayoutAwareContent` operation\n(`ImageExtractLayoutAwareContentOperation`). The block schema differs from the legacy\nresult, so consumers must update their result parsing when migrating.\nThe `format` option selects plain text, Markdown, or HTML for each block's content;\nthe result remains structured JSON.\n",
                        "generalDescription": null,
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
                            "description": "Format in which to return extracted text.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "TEXT",
                                  "MARKDOWN",
                                  "HTML"
                                ]
                              }
                            },
                            "required": false,
                            "format": null,
                            "example": "",
                            "children": []
                          },
                          {
                            "name": "languages",
                            "description": "List of OCR languages or scripts to use.",
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "OcrLanguageOrScript",
                                "listItemType": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "language": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "script": {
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
                                "name": "OcrLanguageOrScript",
                                "description": "Either a specific language or a script for OCR.",
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "language": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "script": {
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
                                    "name": "language",
                                    "description": "Wrapper for an OCR language.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": null,
                                    "children": [
                                      {
                                        "name": "language",
                                        "description": "Language codes for OCR.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "AFR",
                                              "AMH",
                                              "ARA",
                                              "ASM",
                                              "AZE",
                                              "AZE_CYRL",
                                              "BEL",
                                              "BEN",
                                              "BOD",
                                              "BOS",
                                              "BRE",
                                              "BUL",
                                              "CAT",
                                              "CEB",
                                              "CES",
                                              "CHI_SIM",
                                              "CHI_SIM_VERT",
                                              "CHI_TRA",
                                              "CHI_TRA_VERT",
                                              "CHR",
                                              "COS",
                                              "CYM",
                                              "DAN",
                                              "DEU",
                                              "DIV",
                                              "DZO",
                                              "ELL",
                                              "ENG",
                                              "ENM",
                                              "EPO",
                                              "EST",
                                              "EUS",
                                              "FAO",
                                              "FAS",
                                              "FIL",
                                              "FIN",
                                              "FRA",
                                              "FRM",
                                              "FRY",
                                              "GLA",
                                              "GLE",
                                              "GLG",
                                              "GRC",
                                              "GUJ",
                                              "HAT",
                                              "HEB",
                                              "HIN",
                                              "HRV",
                                              "HUN",
                                              "HYE",
                                              "IKU",
                                              "IND",
                                              "ISL",
                                              "ITA",
                                              "ITA_OLD",
                                              "JAV",
                                              "JPN",
                                              "JPN_VERT",
                                              "KAN",
                                              "KAT",
                                              "KAT_OLD",
                                              "KAZ",
                                              "KHM",
                                              "KIR",
                                              "KMR",
                                              "KOR",
                                              "KOR_VERT",
                                              "LAO",
                                              "LAT",
                                              "LAV",
                                              "LIT",
                                              "LTZ",
                                              "MAL",
                                              "MAR",
                                              "MKD",
                                              "MLT",
                                              "MON",
                                              "MRI",
                                              "MSA",
                                              "MYA",
                                              "NEP",
                                              "NLD",
                                              "NOR",
                                              "OCI",
                                              "ORI",
                                              "OSD",
                                              "PAN",
                                              "POL",
                                              "POR",
                                              "PUS",
                                              "QUE",
                                              "RON",
                                              "RUS",
                                              "SAN",
                                              "SIN",
                                              "SLK",
                                              "SLV",
                                              "SND",
                                              "SPA",
                                              "SPA_OLD",
                                              "SQI",
                                              "SRP",
                                              "SRP_LATN",
                                              "SUN",
                                              "SWA",
                                              "SWE",
                                              "SYR",
                                              "TAM",
                                              "TAT",
                                              "TEL",
                                              "TGK",
                                              "THA",
                                              "TIR",
                                              "TON",
                                              "TUR",
                                              "UIG",
                                              "UKR",
                                              "URD",
                                              "UZB",
                                              "UZB_CYRL",
                                              "VIE",
                                              "YID",
                                              "YOR"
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
                                    "name": "script",
                                    "description": "Wrapper for an OCR script.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": null,
                                    "children": [
                                      {
                                        "name": "script",
                                        "description": "Script codes for OCR.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "ARABIC",
                                              "ARMENIAN",
                                              "BENGALI",
                                              "CANADIAN_ABORIGINAL",
                                              "CHEROKEE",
                                              "CYRILLIC",
                                              "DEVANAGARI",
                                              "ETHIOPIC",
                                              "FRAKTUR",
                                              "GEORGIAN",
                                              "GREEK",
                                              "GUJARATI",
                                              "GURMUKHI",
                                              "HAN_SIMPLIFIED",
                                              "HAN_SIMPLIFIED_VERT",
                                              "HAN_TRADITIONAL",
                                              "HAN_TRADITIONAL_VERT",
                                              "HANGUL",
                                              "HANGUL_VERT",
                                              "HEBREW",
                                              "JAPANESE",
                                              "JAPANESE_VERT",
                                              "KANNADA",
                                              "KHMER",
                                              "LAO",
                                              "LATIN",
                                              "MALAYALAM",
                                              "MYANMAR",
                                              "ORIYA",
                                              "SINHALA",
                                              "SYRIAC",
                                              "TAMIL",
                                              "TELUGU",
                                              "THAANA",
                                              "THAI",
                                              "TIBETAN",
                                              "VIETNAMESE"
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
                          }
                        ]
                      },
                      {
                        "name": "extractTextV2",
                        "description": "Extracts text from an image and returns JSON containing combined text and per-page text.\nThe `format` option selects plain text, Markdown, or HTML.\nTo include text blocks and bounding boxes, use `imageToText.extractLayoutAwareTextV2`\n(`ExtractImageLayoutAwareTextV2Operation`) instead.\n",
                        "generalDescription": null,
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
                            "description": "Format in which to return extracted text.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "TEXT",
                                  "MARKDOWN",
                                  "HTML"
                                ]
                              }
                            },
                            "required": false,
                            "format": null,
                            "example": "",
                            "children": []
                          },
                          {
                            "name": "languages",
                            "description": "List of OCR languages or scripts to use.",
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "OcrLanguageOrScript",
                                "listItemType": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "language": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "script": {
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
                                "name": "OcrLanguageOrScript",
                                "description": "Either a specific language or a script for OCR.",
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "language": {
                                        "type": "objectType",
                                        "objectType": {}
                                      },
                                      "script": {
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
                                    "name": "language",
                                    "description": "Wrapper for an OCR language.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": null,
                                    "children": [
                                      {
                                        "name": "language",
                                        "description": "Language codes for OCR.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "AFR",
                                              "AMH",
                                              "ARA",
                                              "ASM",
                                              "AZE",
                                              "AZE_CYRL",
                                              "BEL",
                                              "BEN",
                                              "BOD",
                                              "BOS",
                                              "BRE",
                                              "BUL",
                                              "CAT",
                                              "CEB",
                                              "CES",
                                              "CHI_SIM",
                                              "CHI_SIM_VERT",
                                              "CHI_TRA",
                                              "CHI_TRA_VERT",
                                              "CHR",
                                              "COS",
                                              "CYM",
                                              "DAN",
                                              "DEU",
                                              "DIV",
                                              "DZO",
                                              "ELL",
                                              "ENG",
                                              "ENM",
                                              "EPO",
                                              "EST",
                                              "EUS",
                                              "FAO",
                                              "FAS",
                                              "FIL",
                                              "FIN",
                                              "FRA",
                                              "FRM",
                                              "FRY",
                                              "GLA",
                                              "GLE",
                                              "GLG",
                                              "GRC",
                                              "GUJ",
                                              "HAT",
                                              "HEB",
                                              "HIN",
                                              "HRV",
                                              "HUN",
                                              "HYE",
                                              "IKU",
                                              "IND",
                                              "ISL",
                                              "ITA",
                                              "ITA_OLD",
                                              "JAV",
                                              "JPN",
                                              "JPN_VERT",
                                              "KAN",
                                              "KAT",
                                              "KAT_OLD",
                                              "KAZ",
                                              "KHM",
                                              "KIR",
                                              "KMR",
                                              "KOR",
                                              "KOR_VERT",
                                              "LAO",
                                              "LAT",
                                              "LAV",
                                              "LIT",
                                              "LTZ",
                                              "MAL",
                                              "MAR",
                                              "MKD",
                                              "MLT",
                                              "MON",
                                              "MRI",
                                              "MSA",
                                              "MYA",
                                              "NEP",
                                              "NLD",
                                              "NOR",
                                              "OCI",
                                              "ORI",
                                              "OSD",
                                              "PAN",
                                              "POL",
                                              "POR",
                                              "PUS",
                                              "QUE",
                                              "RON",
                                              "RUS",
                                              "SAN",
                                              "SIN",
                                              "SLK",
                                              "SLV",
                                              "SND",
                                              "SPA",
                                              "SPA_OLD",
                                              "SQI",
                                              "SRP",
                                              "SRP_LATN",
                                              "SUN",
                                              "SWA",
                                              "SWE",
                                              "SYR",
                                              "TAM",
                                              "TAT",
                                              "TEL",
                                              "TGK",
                                              "THA",
                                              "TIR",
                                              "TON",
                                              "TUR",
                                              "UIG",
                                              "UKR",
                                              "URD",
                                              "UZB",
                                              "UZB_CYRL",
                                              "VIE",
                                              "YID",
                                              "YOR"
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
                                    "name": "script",
                                    "description": "Wrapper for an OCR script.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "objectType",
                                      "objectType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": null,
                                    "children": [
                                      {
                                        "name": "script",
                                        "description": "Script codes for OCR.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "ARABIC",
                                              "ARMENIAN",
                                              "BENGALI",
                                              "CANADIAN_ABORIGINAL",
                                              "CHEROKEE",
                                              "CYRILLIC",
                                              "DEVANAGARI",
                                              "ETHIOPIC",
                                              "FRAKTUR",
                                              "GEORGIAN",
                                              "GREEK",
                                              "GUJARATI",
                                              "GURMUKHI",
                                              "HAN_SIMPLIFIED",
                                              "HAN_SIMPLIFIED_VERT",
                                              "HAN_TRADITIONAL",
                                              "HAN_TRADITIONAL_VERT",
                                              "HANGUL",
                                              "HANGUL_VERT",
                                              "HEBREW",
                                              "JAPANESE",
                                              "JAPANESE_VERT",
                                              "KANNADA",
                                              "KHMER",
                                              "LAO",
                                              "LATIN",
                                              "MALAYALAM",
                                              "MYANMAR",
                                              "ORIYA",
                                              "SINHALA",
                                              "SYRIAC",
                                              "TAMIL",
                                              "TELUGU",
                                              "THAANA",
                                              "THAI",
                                              "TIBETAN",
                                              "VIETNAMESE"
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
                          }
                        ]
                      },
                      {
                        "name": "extractLayoutAwareContent",
                        "description": "Deprecated. Use `imageToText.extractLayoutAwareTextV2`\n(`ExtractImageLayoutAwareTextV2Operation`) instead.\nThe replacement uses a different block schema; update result parsing when migrating.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "parameters",
                            "description": "Parameters for layout-aware content extraction.",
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
                                "name": "languages",
                                "description": "The languages to use for extraction.",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "OcrLanguage",
                                    "listItemType": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "AFR",
                                          "AMH",
                                          "ARA",
                                          "ASM",
                                          "AZE",
                                          "AZE_CYRL",
                                          "BEL",
                                          "BEN",
                                          "BOD",
                                          "BOS",
                                          "BRE",
                                          "BUL",
                                          "CAT",
                                          "CEB",
                                          "CES",
                                          "CHI_SIM",
                                          "CHI_SIM_VERT",
                                          "CHI_TRA",
                                          "CHI_TRA_VERT",
                                          "CHR",
                                          "COS",
                                          "CYM",
                                          "DAN",
                                          "DEU",
                                          "DIV",
                                          "DZO",
                                          "ELL",
                                          "ENG",
                                          "ENM",
                                          "EPO",
                                          "EST",
                                          "EUS",
                                          "FAO",
                                          "FAS",
                                          "FIL",
                                          "FIN",
                                          "FRA",
                                          "FRM",
                                          "FRY",
                                          "GLA",
                                          "GLE",
                                          "GLG",
                                          "GRC",
                                          "GUJ",
                                          "HAT",
                                          "HEB",
                                          "HIN",
                                          "HRV",
                                          "HUN",
                                          "HYE",
                                          "IKU",
                                          "IND",
                                          "ISL",
                                          "ITA",
                                          "ITA_OLD",
                                          "JAV",
                                          "JPN",
                                          "JPN_VERT",
                                          "KAN",
                                          "KAT",
                                          "KAT_OLD",
                                          "KAZ",
                                          "KHM",
                                          "KIR",
                                          "KMR",
                                          "KOR",
                                          "KOR_VERT",
                                          "LAO",
                                          "LAT",
                                          "LAV",
                                          "LIT",
                                          "LTZ",
                                          "MAL",
                                          "MAR",
                                          "MKD",
                                          "MLT",
                                          "MON",
                                          "MRI",
                                          "MSA",
                                          "MYA",
                                          "NEP",
                                          "NLD",
                                          "NOR",
                                          "OCI",
                                          "ORI",
                                          "OSD",
                                          "PAN",
                                          "POL",
                                          "POR",
                                          "PUS",
                                          "QUE",
                                          "RON",
                                          "RUS",
                                          "SAN",
                                          "SIN",
                                          "SLK",
                                          "SLV",
                                          "SND",
                                          "SPA",
                                          "SPA_OLD",
                                          "SQI",
                                          "SRP",
                                          "SRP_LATN",
                                          "SUN",
                                          "SWA",
                                          "SWE",
                                          "SYR",
                                          "TAM",
                                          "TAT",
                                          "TEL",
                                          "TGK",
                                          "THA",
                                          "TIR",
                                          "TON",
                                          "TUR",
                                          "UIG",
                                          "UKR",
                                          "URD",
                                          "UZB",
                                          "UZB_CYRL",
                                          "VIE",
                                          "YID",
                                          "YOR"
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
                                    "name": "OcrLanguage",
                                    "description": "Language codes for OCR.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "AFR",
                                          "AMH",
                                          "ARA",
                                          "ASM",
                                          "AZE",
                                          "AZE_CYRL",
                                          "BEL",
                                          "BEN",
                                          "BOD",
                                          "BOS",
                                          "BRE",
                                          "BUL",
                                          "CAT",
                                          "CEB",
                                          "CES",
                                          "CHI_SIM",
                                          "CHI_SIM_VERT",
                                          "CHI_TRA",
                                          "CHI_TRA_VERT",
                                          "CHR",
                                          "COS",
                                          "CYM",
                                          "DAN",
                                          "DEU",
                                          "DIV",
                                          "DZO",
                                          "ELL",
                                          "ENG",
                                          "ENM",
                                          "EPO",
                                          "EST",
                                          "EUS",
                                          "FAO",
                                          "FAS",
                                          "FIL",
                                          "FIN",
                                          "FRA",
                                          "FRM",
                                          "FRY",
                                          "GLA",
                                          "GLE",
                                          "GLG",
                                          "GRC",
                                          "GUJ",
                                          "HAT",
                                          "HEB",
                                          "HIN",
                                          "HRV",
                                          "HUN",
                                          "HYE",
                                          "IKU",
                                          "IND",
                                          "ISL",
                                          "ITA",
                                          "ITA_OLD",
                                          "JAV",
                                          "JPN",
                                          "JPN_VERT",
                                          "KAN",
                                          "KAT",
                                          "KAT_OLD",
                                          "KAZ",
                                          "KHM",
                                          "KIR",
                                          "KMR",
                                          "KOR",
                                          "KOR_VERT",
                                          "LAO",
                                          "LAT",
                                          "LAV",
                                          "LIT",
                                          "LTZ",
                                          "MAL",
                                          "MAR",
                                          "MKD",
                                          "MLT",
                                          "MON",
                                          "MRI",
                                          "MSA",
                                          "MYA",
                                          "NEP",
                                          "NLD",
                                          "NOR",
                                          "OCI",
                                          "ORI",
                                          "OSD",
                                          "PAN",
                                          "POL",
                                          "POR",
                                          "PUS",
                                          "QUE",
                                          "RON",
                                          "RUS",
                                          "SAN",
                                          "SIN",
                                          "SLK",
                                          "SLV",
                                          "SND",
                                          "SPA",
                                          "SPA_OLD",
                                          "SQI",
                                          "SRP",
                                          "SRP_LATN",
                                          "SUN",
                                          "SWA",
                                          "SWE",
                                          "SYR",
                                          "TAM",
                                          "TAT",
                                          "TEL",
                                          "TGK",
                                          "THA",
                                          "TIR",
                                          "TON",
                                          "TUR",
                                          "UIG",
                                          "UKR",
                                          "URD",
                                          "UZB",
                                          "UZB_CYRL",
                                          "VIE",
                                          "YID",
                                          "YOR"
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
                          }
                        ]
                      },
                      {
                        "name": "ocr",
                        "description": "Performs OCR (Optical Character Recognition) on an image.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "parameters",
                            "description": "Parameters for OCR (Optical Character Recognition) operations.",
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
                                "name": "outputFormat",
                                "description": "The output format for OCR results.",
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "hocr": {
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
                                    "name": "hocr",
                                    "description": "hOCR (HTML-based OCR) output format.",
                                    "generalDescription": null,
                                    "type": {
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
                                    "description": "Plain text output format for OCR.",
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
                                "name": "languages",
                                "description": "The languages or scripts to use for OCR.",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "OcrLanguageOrScript",
                                    "listItemType": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "language": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "script": {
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
                                    "name": "OcrLanguageOrScript",
                                    "description": "Either a specific language or a script for OCR.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "language": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "script": {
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
                                        "name": "language",
                                        "description": "Wrapper for an OCR language.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "language",
                                            "description": "Language codes for OCR.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "AFR",
                                                  "AMH",
                                                  "ARA",
                                                  "ASM",
                                                  "AZE",
                                                  "AZE_CYRL",
                                                  "BEL",
                                                  "BEN",
                                                  "BOD",
                                                  "BOS",
                                                  "BRE",
                                                  "BUL",
                                                  "CAT",
                                                  "CEB",
                                                  "CES",
                                                  "CHI_SIM",
                                                  "CHI_SIM_VERT",
                                                  "CHI_TRA",
                                                  "CHI_TRA_VERT",
                                                  "CHR",
                                                  "COS",
                                                  "CYM",
                                                  "DAN",
                                                  "DEU",
                                                  "DIV",
                                                  "DZO",
                                                  "ELL",
                                                  "ENG",
                                                  "ENM",
                                                  "EPO",
                                                  "EST",
                                                  "EUS",
                                                  "FAO",
                                                  "FAS",
                                                  "FIL",
                                                  "FIN",
                                                  "FRA",
                                                  "FRM",
                                                  "FRY",
                                                  "GLA",
                                                  "GLE",
                                                  "GLG",
                                                  "GRC",
                                                  "GUJ",
                                                  "HAT",
                                                  "HEB",
                                                  "HIN",
                                                  "HRV",
                                                  "HUN",
                                                  "HYE",
                                                  "IKU",
                                                  "IND",
                                                  "ISL",
                                                  "ITA",
                                                  "ITA_OLD",
                                                  "JAV",
                                                  "JPN",
                                                  "JPN_VERT",
                                                  "KAN",
                                                  "KAT",
                                                  "KAT_OLD",
                                                  "KAZ",
                                                  "KHM",
                                                  "KIR",
                                                  "KMR",
                                                  "KOR",
                                                  "KOR_VERT",
                                                  "LAO",
                                                  "LAT",
                                                  "LAV",
                                                  "LIT",
                                                  "LTZ",
                                                  "MAL",
                                                  "MAR",
                                                  "MKD",
                                                  "MLT",
                                                  "MON",
                                                  "MRI",
                                                  "MSA",
                                                  "MYA",
                                                  "NEP",
                                                  "NLD",
                                                  "NOR",
                                                  "OCI",
                                                  "ORI",
                                                  "OSD",
                                                  "PAN",
                                                  "POL",
                                                  "POR",
                                                  "PUS",
                                                  "QUE",
                                                  "RON",
                                                  "RUS",
                                                  "SAN",
                                                  "SIN",
                                                  "SLK",
                                                  "SLV",
                                                  "SND",
                                                  "SPA",
                                                  "SPA_OLD",
                                                  "SQI",
                                                  "SRP",
                                                  "SRP_LATN",
                                                  "SUN",
                                                  "SWA",
                                                  "SWE",
                                                  "SYR",
                                                  "TAM",
                                                  "TAT",
                                                  "TEL",
                                                  "TGK",
                                                  "THA",
                                                  "TIR",
                                                  "TON",
                                                  "TUR",
                                                  "UIG",
                                                  "UKR",
                                                  "URD",
                                                  "UZB",
                                                  "UZB_CYRL",
                                                  "VIE",
                                                  "YID",
                                                  "YOR"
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
                                        "name": "script",
                                        "description": "Wrapper for an OCR script.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "script",
                                            "description": "Script codes for OCR.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "ARABIC",
                                                  "ARMENIAN",
                                                  "BENGALI",
                                                  "CANADIAN_ABORIGINAL",
                                                  "CHEROKEE",
                                                  "CYRILLIC",
                                                  "DEVANAGARI",
                                                  "ETHIOPIC",
                                                  "FRAKTUR",
                                                  "GEORGIAN",
                                                  "GREEK",
                                                  "GUJARATI",
                                                  "GURMUKHI",
                                                  "HAN_SIMPLIFIED",
                                                  "HAN_SIMPLIFIED_VERT",
                                                  "HAN_TRADITIONAL",
                                                  "HAN_TRADITIONAL_VERT",
                                                  "HANGUL",
                                                  "HANGUL_VERT",
                                                  "HEBREW",
                                                  "JAPANESE",
                                                  "JAPANESE_VERT",
                                                  "KANNADA",
                                                  "KHMER",
                                                  "LAO",
                                                  "LATIN",
                                                  "MALAYALAM",
                                                  "MYANMAR",
                                                  "ORIYA",
                                                  "SINHALA",
                                                  "SYRIAC",
                                                  "TAMIL",
                                                  "TELUGU",
                                                  "THAANA",
                                                  "THAI",
                                                  "TIBETAN",
                                                  "VIETNAMESE"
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
                "name": "videoToImage",
                "description": "Extracts video frames as images.",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "encoding",
                    "description": "The output format for encoding imagery.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "jpg": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "tiff": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "png": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "webp": {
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
                        "name": "jpg",
                        "description": "JPEG image format.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "tiff",
                        "description": "TIFF image format.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "png",
                        "description": "PNG image format.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "webp",
                        "description": "WebP image format.",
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
                    "name": "operation",
                    "description": "The operation to perform for video to image conversion.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "extractFirstFrame": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "extractFramesAtTimestamps": {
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
                        "name": "extractFirstFrame",
                        "description": "Extracts the first full scene frame from the video.\nIf both width and height are not specified, preserves the original size.\nIf only one dimension is specified, the other is calculated to preserve aspect ratio.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "height",
                            "description": "The desired height in pixels.",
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
                            "name": "width",
                            "description": "The desired width in pixels.",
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
                        "name": "extractFramesAtTimestamps",
                        "description": "Extracts frames from the video at specified timestamps.\nIf only one dimension is specified, the other is calculated to preserve aspect ratio.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "height",
                            "description": "The desired height in pixels.",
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
                            "name": "width",
                            "description": "The desired width in pixels.",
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
                            "name": "timestamp",
                            "description": "The timestamp in seconds.",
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
                "name": "video",
                "description": "Transforms video media items.",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "encoding",
                    "description": "The output format for encoding video.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "mp4": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "mov": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "mkv": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "ts": {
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
                        "name": "mp4",
                        "description": "MP4 video container format.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "mov",
                        "description": "MOV (QuickTime) video container format.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "mkv",
                        "description": "MKV (Matroska) video container format.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "ts",
                        "description": "MPEG Transport Stream video container format.",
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
                    "name": "operation",
                    "description": "The operation to perform on the video.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "transcode": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "chunk": {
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
                        "name": "transcode",
                        "description": "Encodes video to the specified format.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "chunk",
                        "description": "Chunks video into smaller segments of the specified duration.\nThe final chunk may be smaller than the specified duration.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "chunkDurationMilliseconds",
                            "description": "Duration of each chunk in milliseconds.",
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
                            "name": "chunkIndex",
                            "description": "The chunk index to retain.",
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
                "name": "imageToDocument",
                "description": "Converts images to documents.",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "operation",
                    "description": "The operation to perform for image to document conversion.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "createPdf": {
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
                        "name": "createPdf",
                        "description": "Converts an image to a PDF document.",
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
                "name": "dicomToImage",
                "description": "Renders DICOM (Digital Imaging and Communications in Medicine) files as images.",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "encoding",
                    "description": "The output format for encoding imagery.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "jpg": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "tiff": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "png": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "webp": {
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
                        "name": "jpg",
                        "description": "JPEG image format.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "tiff",
                        "description": "TIFF image format.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "png",
                        "description": "PNG image format.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "webp",
                        "description": "WebP image format.",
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
                    "name": "operation",
                    "description": "The operation to perform for DICOM to image conversion.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "renderImageLayer": {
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
                        "name": "renderImageLayer",
                        "description": "Renders a frame of a DICOM file as an image.\nIf only one dimension is specified, the other is calculated to preserve aspect ratio.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "layerNumber",
                            "description": "The layer number to render. If not specified, renders the middle layer.\n",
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
                            "name": "height",
                            "description": "The desired height in pixels.",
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
                            "name": "width",
                            "description": "The desired width in pixels.",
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
                "name": "documentToDocument",
                "description": "Transforms documents to documents.",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "encoding",
                    "description": "The output format for encoding documents.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "pdf": {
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
                        "name": "pdf",
                        "description": "PDF document format.",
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
                    "name": "operation",
                    "description": "The operation to perform for document to document conversion.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "slicePdfRange": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "convertDocument": {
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
                        "name": "slicePdfRange",
                        "description": "Slices a PDF to a specified page range.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "startPageInclusive",
                            "description": "The zero-indexed start page (inclusive).",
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
                            "name": "endPageExclusive",
                            "description": "The zero-indexed end page (exclusive).",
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
                            "name": "strictlyEnforceEndPage",
                            "description": "If true (default), the operation fails if endPage exceeds the document's page count.\nIf false, ends at min(endPage, lastPage).\n",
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
                        "name": "convertDocument",
                        "description": "Converts a document to PDF format.",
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
                "name": "documentToImage",
                "description": "Renders document pages as images.",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "encoding",
                    "description": "The output format for encoding imagery.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "jpg": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "tiff": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "png": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "webp": {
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
                        "name": "jpg",
                        "description": "JPEG image format.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "tiff",
                        "description": "TIFF image format.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "png",
                        "description": "PNG image format.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "webp",
                        "description": "WebP image format.",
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
                    "name": "operation",
                    "description": "The operation to perform for document to image conversion.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "renderPageToFitBoundingBox": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "renderPage": {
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
                        "name": "renderPageToFitBoundingBox",
                        "description": "Renders a PDF page to maximally fit within a bounding box while preserving aspect ratio.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "pageNumber",
                            "description": "The zero-indexed page number to render. Defaults to the first page if not specified.",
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
                            "name": "width",
                            "description": "The width of the bounding box in pixels.",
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
                            "description": "The height of the bounding box in pixels.",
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
                        "name": "renderPage",
                        "description": "Renders a PDF page as an image.\nIf only one dimension is specified, the other is calculated to preserve aspect ratio.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "pageNumber",
                            "description": "The zero-indexed page number to render. Defaults to the first page if not specified.",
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
                            "name": "height",
                            "description": "The desired height in pixels.",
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
                            "name": "width",
                            "description": "The desired width in pixels.",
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
                "name": "imageToEmbedding",
                "description": "Generates embeddings from images.",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "operation",
                    "description": "The operation to perform for image to embedding conversion.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "generateEmbedding": {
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
                        "name": "generateEmbedding",
                        "description": "Generates a vector embedding for an image using the specified model.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "modelId",
                            "description": "Available embedding models that can be used with the service.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "GOOGLE_SIGLIP_2"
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
                "name": "audio",
                "description": "Transforms audio media items.",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "operation",
                    "description": "The operation to perform on audio.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "channel": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "chunk": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "convert": {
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
                        "name": "channel",
                        "description": "Selects a specific channel from multi-channel audio.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "encodeFormat",
                            "description": "The output format for encoding audio.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "mp3": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "wav": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "ts": {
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
                                "name": "mp3",
                                "description": "MP3 audio format.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "wav",
                                "description": "WAV audio format with optional sample rate and channel layout.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "sampleRate",
                                    "description": "The sample rate in Hz. Defaults to 44100 Hz if not specified.",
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
                                    "name": "audioChannelLayout",
                                    "description": "The audio channel layout configuration.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "numberOfChannels": {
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
                                        "name": "numberOfChannels",
                                        "description": "Specifies the number of audio channels. Defaults to 2 (stereo).",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "numberOfChannels",
                                            "description": "The number of audio channels.",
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
                                "name": "ts",
                                "description": "MPEG Transport Stream audio container format.",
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
                            "name": "channel",
                            "description": "The channel number to select.",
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
                        "name": "chunk",
                        "description": "Chunks audio into smaller segments of the specified duration.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "chunkDurationMilliseconds",
                            "description": "Duration of each chunk in milliseconds.",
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
                            "name": "encodeFormat",
                            "description": "The output format for encoding audio.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "mp3": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "wav": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "ts": {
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
                                "name": "mp3",
                                "description": "MP3 audio format.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "wav",
                                "description": "WAV audio format with optional sample rate and channel layout.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "sampleRate",
                                    "description": "The sample rate in Hz. Defaults to 44100 Hz if not specified.",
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
                                    "name": "audioChannelLayout",
                                    "description": "The audio channel layout configuration.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "numberOfChannels": {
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
                                        "name": "numberOfChannels",
                                        "description": "Specifies the number of audio channels. Defaults to 2 (stereo).",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "numberOfChannels",
                                            "description": "The number of audio channels.",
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
                                "name": "ts",
                                "description": "MPEG Transport Stream audio container format.",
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
                            "name": "chunkIndex",
                            "description": "The chunk index to retain.",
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
                        "name": "convert",
                        "description": "Converts audio to the specified format.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "encodeFormat",
                            "description": "The output format for encoding audio.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "mp3": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "wav": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "ts": {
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
                                "name": "mp3",
                                "description": "MP3 audio format.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": []
                              },
                              {
                                "name": "wav",
                                "description": "WAV audio format with optional sample rate and channel layout.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "sampleRate",
                                    "description": "The sample rate in Hz. Defaults to 44100 Hz if not specified.",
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
                                    "name": "audioChannelLayout",
                                    "description": "The audio channel layout configuration.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "numberOfChannels": {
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
                                        "name": "numberOfChannels",
                                        "description": "Specifies the number of audio channels. Defaults to 2 (stereo).",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "numberOfChannels",
                                            "description": "The number of audio channels.",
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
                                "name": "ts",
                                "description": "MPEG Transport Stream audio container format.",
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
                "name": "documentToText",
                "description": "Extracts text from documents.",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "operation",
                    "description": "The operation to perform for document to text conversion.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "extractTableOfContents": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "getPdfPageDimensions": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "extractAllText": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "extractVlmText": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "extractTextFromPagesToArray": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "ocrOnPage": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "extractFormFields": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "extractLayoutAwareTextV2": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "extractTextV2": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "extractUnstructuredTextFromPage": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "extractLayoutAwareContent": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "ocrOnPages": {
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
                        "name": "extractTableOfContents",
                        "description": "Extracts the table of contents from a document.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "getPdfPageDimensions",
                        "description": "Returns the dimensions of each page in a PDF document as JSON (in points).",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "extractAllText",
                        "description": "Extracts text across all pages of the document.\nFor PDF documents, includes all text. For DocX documents, includes only regular paragraphs.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "extractVlmText",
                        "description": "Extract text from a document using vision language models (VLMs).\nVLMs can understand document layout and structure more intelligently than traditional OCR.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "llmSpec",
                            "description": "Specification for language model requests.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "chat": {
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
                                "name": "chat",
                                "description": "Wrapper for chat-based LLM specification.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "chat",
                                    "description": "Standard chat-based LLM specification with system and user prompts.",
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
                                        "name": "modelLocator",
                                        "description": "Locator for identifying a language model.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "apiName": {
                                                "type": "objectType",
                                                "objectType": {}
                                              },
                                              "registeredModelRid": {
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
                                            "name": "apiName",
                                            "description": "Wrapper for API name-based model locator.",
                                            "generalDescription": null,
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
                                                "description": "The API name of the language model.",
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
                                            "name": "registeredModelRid",
                                            "description": "Locator that identifies an LMS registered model by its resource identifier.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "objectType",
                                              "objectType": {}
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": null,
                                            "children": [
                                              {
                                                "name": "registeredModelRid",
                                                "description": "The resource identifier of the registered language model.",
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
                                        "name": "systemPrompt",
                                        "description": "System prompt for the LLM.",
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
                                        "name": "userPrompt",
                                        "description": "User prompt for the LLM.",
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
                                        "name": "maxTokens",
                                        "description": "Maximum number of tokens per request to generate.",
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
                            "name": "preprocessingConfiguration",
                            "description": "Preprocessing configuration for VLM extraction.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "layoutAware": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "extractText": {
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
                                "name": "layoutAware",
                                "description": "Wrapper for layout-aware preprocessing.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "layoutAware",
                                    "description": "Configuration for layout-aware extraction preprocessing.",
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
                                        "name": "transformationConfig",
                                        "description": "Configuration for v2 layout-aware document text extraction.",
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
                                            "name": "format",
                                            "description": "Format in which to return extracted text.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "TEXT",
                                                  "MARKDOWN",
                                                  "HTML"
                                                ]
                                              }
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": "",
                                            "children": []
                                          },
                                          {
                                            "name": "mode",
                                            "description": "OCR mode for document extraction.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "AUTO",
                                                  "ELECTRONIC",
                                                  "SCAN"
                                                ]
                                              }
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": "",
                                            "children": []
                                          },
                                          {
                                            "name": "languages",
                                            "description": "List of OCR languages or scripts to use.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "listType",
                                              "listType": {
                                                "listItemAlias": "OcrLanguageOrScript",
                                                "listItemType": {
                                                  "type": "unionType",
                                                  "unionType": {
                                                    "subTypes": {
                                                      "language": {
                                                        "type": "objectType",
                                                        "objectType": {}
                                                      },
                                                      "script": {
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
                                                "name": "OcrLanguageOrScript",
                                                "description": "Either a specific language or a script for OCR.",
                                                "generalDescription": null,
                                                "type": {
                                                  "type": "unionType",
                                                  "unionType": {
                                                    "subTypes": {
                                                      "language": {
                                                        "type": "objectType",
                                                        "objectType": {}
                                                      },
                                                      "script": {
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
                                                    "name": "language",
                                                    "description": "Wrapper for an OCR language.",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "objectType",
                                                      "objectType": {}
                                                    },
                                                    "required": false,
                                                    "format": null,
                                                    "example": null,
                                                    "children": [
                                                      {
                                                        "name": "language",
                                                        "description": "Language codes for OCR.",
                                                        "generalDescription": null,
                                                        "type": {
                                                          "type": "enumType",
                                                          "enumType": {
                                                            "items": [
                                                              "AFR",
                                                              "AMH",
                                                              "ARA",
                                                              "ASM",
                                                              "AZE",
                                                              "AZE_CYRL",
                                                              "BEL",
                                                              "BEN",
                                                              "BOD",
                                                              "BOS",
                                                              "BRE",
                                                              "BUL",
                                                              "CAT",
                                                              "CEB",
                                                              "CES",
                                                              "CHI_SIM",
                                                              "CHI_SIM_VERT",
                                                              "CHI_TRA",
                                                              "CHI_TRA_VERT",
                                                              "CHR",
                                                              "COS",
                                                              "CYM",
                                                              "DAN",
                                                              "DEU",
                                                              "DIV",
                                                              "DZO",
                                                              "ELL",
                                                              "ENG",
                                                              "ENM",
                                                              "EPO",
                                                              "EST",
                                                              "EUS",
                                                              "FAO",
                                                              "FAS",
                                                              "FIL",
                                                              "FIN",
                                                              "FRA",
                                                              "FRM",
                                                              "FRY",
                                                              "GLA",
                                                              "GLE",
                                                              "GLG",
                                                              "GRC",
                                                              "GUJ",
                                                              "HAT",
                                                              "HEB",
                                                              "HIN",
                                                              "HRV",
                                                              "HUN",
                                                              "HYE",
                                                              "IKU",
                                                              "IND",
                                                              "ISL",
                                                              "ITA",
                                                              "ITA_OLD",
                                                              "JAV",
                                                              "JPN",
                                                              "JPN_VERT",
                                                              "KAN",
                                                              "KAT",
                                                              "KAT_OLD",
                                                              "KAZ",
                                                              "KHM",
                                                              "KIR",
                                                              "KMR",
                                                              "KOR",
                                                              "KOR_VERT",
                                                              "LAO",
                                                              "LAT",
                                                              "LAV",
                                                              "LIT",
                                                              "LTZ",
                                                              "MAL",
                                                              "MAR",
                                                              "MKD",
                                                              "MLT",
                                                              "MON",
                                                              "MRI",
                                                              "MSA",
                                                              "MYA",
                                                              "NEP",
                                                              "NLD",
                                                              "NOR",
                                                              "OCI",
                                                              "ORI",
                                                              "OSD",
                                                              "PAN",
                                                              "POL",
                                                              "POR",
                                                              "PUS",
                                                              "QUE",
                                                              "RON",
                                                              "RUS",
                                                              "SAN",
                                                              "SIN",
                                                              "SLK",
                                                              "SLV",
                                                              "SND",
                                                              "SPA",
                                                              "SPA_OLD",
                                                              "SQI",
                                                              "SRP",
                                                              "SRP_LATN",
                                                              "SUN",
                                                              "SWA",
                                                              "SWE",
                                                              "SYR",
                                                              "TAM",
                                                              "TAT",
                                                              "TEL",
                                                              "TGK",
                                                              "THA",
                                                              "TIR",
                                                              "TON",
                                                              "TUR",
                                                              "UIG",
                                                              "UKR",
                                                              "URD",
                                                              "UZB",
                                                              "UZB_CYRL",
                                                              "VIE",
                                                              "YID",
                                                              "YOR"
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
                                                    "name": "script",
                                                    "description": "Wrapper for an OCR script.",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "objectType",
                                                      "objectType": {}
                                                    },
                                                    "required": false,
                                                    "format": null,
                                                    "example": null,
                                                    "children": [
                                                      {
                                                        "name": "script",
                                                        "description": "Script codes for OCR.",
                                                        "generalDescription": null,
                                                        "type": {
                                                          "type": "enumType",
                                                          "enumType": {
                                                            "items": [
                                                              "ARABIC",
                                                              "ARMENIAN",
                                                              "BENGALI",
                                                              "CANADIAN_ABORIGINAL",
                                                              "CHEROKEE",
                                                              "CYRILLIC",
                                                              "DEVANAGARI",
                                                              "ETHIOPIC",
                                                              "FRAKTUR",
                                                              "GEORGIAN",
                                                              "GREEK",
                                                              "GUJARATI",
                                                              "GURMUKHI",
                                                              "HAN_SIMPLIFIED",
                                                              "HAN_SIMPLIFIED_VERT",
                                                              "HAN_TRADITIONAL",
                                                              "HAN_TRADITIONAL_VERT",
                                                              "HANGUL",
                                                              "HANGUL_VERT",
                                                              "HEBREW",
                                                              "JAPANESE",
                                                              "JAPANESE_VERT",
                                                              "KANNADA",
                                                              "KHMER",
                                                              "LAO",
                                                              "LATIN",
                                                              "MALAYALAM",
                                                              "MYANMAR",
                                                              "ORIYA",
                                                              "SINHALA",
                                                              "SYRIAC",
                                                              "TAMIL",
                                                              "TELUGU",
                                                              "THAANA",
                                                              "THAI",
                                                              "TIBETAN",
                                                              "VIETNAMESE"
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
                                          }
                                        ]
                                      },
                                      {
                                        "name": "cropConfig",
                                        "description": "Configuration for table cropping.",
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
                                            "name": "tablePrompt",
                                            "description": "Prompt for table extraction.",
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
                                "name": "extractText",
                                "description": "Wrapper for text extraction preprocessing.",
                                "generalDescription": null,
                                "type": {
                                  "type": "objectType",
                                  "objectType": {}
                                },
                                "required": false,
                                "format": null,
                                "example": null,
                                "children": [
                                  {
                                    "name": "extractText",
                                    "description": "Configuration for v2 document text extraction.",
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
                                        "name": "format",
                                        "description": "Format in which to return extracted text.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "TEXT",
                                              "MARKDOWN",
                                              "HTML"
                                            ]
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "mode",
                                        "description": "OCR mode for document extraction.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "AUTO",
                                              "ELECTRONIC",
                                              "SCAN"
                                            ]
                                          }
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "",
                                        "children": []
                                      },
                                      {
                                        "name": "languages",
                                        "description": "List of OCR languages or scripts to use.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "listType",
                                          "listType": {
                                            "listItemAlias": "OcrLanguageOrScript",
                                            "listItemType": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "language": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "script": {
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
                                            "name": "OcrLanguageOrScript",
                                            "description": "Either a specific language or a script for OCR.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "language": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "script": {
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
                                                "name": "language",
                                                "description": "Wrapper for an OCR language.",
                                                "generalDescription": null,
                                                "type": {
                                                  "type": "objectType",
                                                  "objectType": {}
                                                },
                                                "required": false,
                                                "format": null,
                                                "example": null,
                                                "children": [
                                                  {
                                                    "name": "language",
                                                    "description": "Language codes for OCR.",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "enumType",
                                                      "enumType": {
                                                        "items": [
                                                          "AFR",
                                                          "AMH",
                                                          "ARA",
                                                          "ASM",
                                                          "AZE",
                                                          "AZE_CYRL",
                                                          "BEL",
                                                          "BEN",
                                                          "BOD",
                                                          "BOS",
                                                          "BRE",
                                                          "BUL",
                                                          "CAT",
                                                          "CEB",
                                                          "CES",
                                                          "CHI_SIM",
                                                          "CHI_SIM_VERT",
                                                          "CHI_TRA",
                                                          "CHI_TRA_VERT",
                                                          "CHR",
                                                          "COS",
                                                          "CYM",
                                                          "DAN",
                                                          "DEU",
                                                          "DIV",
                                                          "DZO",
                                                          "ELL",
                                                          "ENG",
                                                          "ENM",
                                                          "EPO",
                                                          "EST",
                                                          "EUS",
                                                          "FAO",
                                                          "FAS",
                                                          "FIL",
                                                          "FIN",
                                                          "FRA",
                                                          "FRM",
                                                          "FRY",
                                                          "GLA",
                                                          "GLE",
                                                          "GLG",
                                                          "GRC",
                                                          "GUJ",
                                                          "HAT",
                                                          "HEB",
                                                          "HIN",
                                                          "HRV",
                                                          "HUN",
                                                          "HYE",
                                                          "IKU",
                                                          "IND",
                                                          "ISL",
                                                          "ITA",
                                                          "ITA_OLD",
                                                          "JAV",
                                                          "JPN",
                                                          "JPN_VERT",
                                                          "KAN",
                                                          "KAT",
                                                          "KAT_OLD",
                                                          "KAZ",
                                                          "KHM",
                                                          "KIR",
                                                          "KMR",
                                                          "KOR",
                                                          "KOR_VERT",
                                                          "LAO",
                                                          "LAT",
                                                          "LAV",
                                                          "LIT",
                                                          "LTZ",
                                                          "MAL",
                                                          "MAR",
                                                          "MKD",
                                                          "MLT",
                                                          "MON",
                                                          "MRI",
                                                          "MSA",
                                                          "MYA",
                                                          "NEP",
                                                          "NLD",
                                                          "NOR",
                                                          "OCI",
                                                          "ORI",
                                                          "OSD",
                                                          "PAN",
                                                          "POL",
                                                          "POR",
                                                          "PUS",
                                                          "QUE",
                                                          "RON",
                                                          "RUS",
                                                          "SAN",
                                                          "SIN",
                                                          "SLK",
                                                          "SLV",
                                                          "SND",
                                                          "SPA",
                                                          "SPA_OLD",
                                                          "SQI",
                                                          "SRP",
                                                          "SRP_LATN",
                                                          "SUN",
                                                          "SWA",
                                                          "SWE",
                                                          "SYR",
                                                          "TAM",
                                                          "TAT",
                                                          "TEL",
                                                          "TGK",
                                                          "THA",
                                                          "TIR",
                                                          "TON",
                                                          "TUR",
                                                          "UIG",
                                                          "UKR",
                                                          "URD",
                                                          "UZB",
                                                          "UZB_CYRL",
                                                          "VIE",
                                                          "YID",
                                                          "YOR"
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
                                                "name": "script",
                                                "description": "Wrapper for an OCR script.",
                                                "generalDescription": null,
                                                "type": {
                                                  "type": "objectType",
                                                  "objectType": {}
                                                },
                                                "required": false,
                                                "format": null,
                                                "example": null,
                                                "children": [
                                                  {
                                                    "name": "script",
                                                    "description": "Script codes for OCR.",
                                                    "generalDescription": null,
                                                    "type": {
                                                      "type": "enumType",
                                                      "enumType": {
                                                        "items": [
                                                          "ARABIC",
                                                          "ARMENIAN",
                                                          "BENGALI",
                                                          "CANADIAN_ABORIGINAL",
                                                          "CHEROKEE",
                                                          "CYRILLIC",
                                                          "DEVANAGARI",
                                                          "ETHIOPIC",
                                                          "FRAKTUR",
                                                          "GEORGIAN",
                                                          "GREEK",
                                                          "GUJARATI",
                                                          "GURMUKHI",
                                                          "HAN_SIMPLIFIED",
                                                          "HAN_SIMPLIFIED_VERT",
                                                          "HAN_TRADITIONAL",
                                                          "HAN_TRADITIONAL_VERT",
                                                          "HANGUL",
                                                          "HANGUL_VERT",
                                                          "HEBREW",
                                                          "JAPANESE",
                                                          "JAPANESE_VERT",
                                                          "KANNADA",
                                                          "KHMER",
                                                          "LAO",
                                                          "LATIN",
                                                          "MALAYALAM",
                                                          "MYANMAR",
                                                          "ORIYA",
                                                          "SINHALA",
                                                          "SYRIAC",
                                                          "TAMIL",
                                                          "TELUGU",
                                                          "THAANA",
                                                          "THAI",
                                                          "TIBETAN",
                                                          "VIETNAMESE"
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
                                      }
                                    ]
                                  }
                                ]
                              }
                            ]
                          },
                          {
                            "name": "imageSpec",
                            "description": "Specification for image processing parameters used in vision-based extraction.\nControls how document pages are converted to images before being sent to vision models.\n",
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
                                "name": "resizingMode",
                                "description": "Image resizing strategy.",
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "RESIZING",
                                      "FIT_INTO_BOUNDING_BOX"
                                    ]
                                  }
                                },
                                "required": true,
                                "format": null,
                                "example": "",
                                "children": []
                              },
                              {
                                "name": "height",
                                "description": "Target height in pixels.",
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
                                "name": "width",
                                "description": "Target width in pixels.",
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
                                "name": "mimeType",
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
                              }
                            ]
                          },
                          {
                            "name": "outputFormat",
                            "description": "Format in which to return text extracted by vision language models.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MARKDOWN"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "",
                            "children": []
                          },
                          {
                            "name": "pageRange",
                            "description": "Page range for document extraction.",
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
                                "name": "startPageInclusive",
                                "description": "Start page index (0-based, inclusive). If not provided, defaults to start of document.",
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
                                "name": "endPageExclusive",
                                "description": "End page index (0-based, exclusive). If not provided, defaults to end of document.",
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
                      },
                      {
                        "name": "extractTextFromPagesToArray",
                        "description": "Extracts text from multiple pages into a list of strings.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "startPage",
                            "description": "The zero-indexed start page. Defaults to the first page if not specified.",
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
                            "name": "endPage",
                            "description": "The zero-indexed end page (inclusive). Defaults to the last page if not specified.",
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
                        "name": "ocrOnPage",
                        "description": "Performs OCR (Optical Character Recognition) on a specific page of a document.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "pageNumber",
                            "description": "The page number to perform OCR on.",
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
                            "name": "parameters",
                            "description": "Parameters for OCR (Optical Character Recognition) operations.",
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
                                "name": "outputFormat",
                                "description": "The output format for OCR results.",
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "hocr": {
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
                                    "name": "hocr",
                                    "description": "hOCR (HTML-based OCR) output format.",
                                    "generalDescription": null,
                                    "type": {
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
                                    "description": "Plain text output format for OCR.",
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
                                "name": "languages",
                                "description": "The languages or scripts to use for OCR.",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "OcrLanguageOrScript",
                                    "listItemType": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "language": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "script": {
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
                                    "name": "OcrLanguageOrScript",
                                    "description": "Either a specific language or a script for OCR.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "language": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "script": {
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
                                        "name": "language",
                                        "description": "Wrapper for an OCR language.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "language",
                                            "description": "Language codes for OCR.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "AFR",
                                                  "AMH",
                                                  "ARA",
                                                  "ASM",
                                                  "AZE",
                                                  "AZE_CYRL",
                                                  "BEL",
                                                  "BEN",
                                                  "BOD",
                                                  "BOS",
                                                  "BRE",
                                                  "BUL",
                                                  "CAT",
                                                  "CEB",
                                                  "CES",
                                                  "CHI_SIM",
                                                  "CHI_SIM_VERT",
                                                  "CHI_TRA",
                                                  "CHI_TRA_VERT",
                                                  "CHR",
                                                  "COS",
                                                  "CYM",
                                                  "DAN",
                                                  "DEU",
                                                  "DIV",
                                                  "DZO",
                                                  "ELL",
                                                  "ENG",
                                                  "ENM",
                                                  "EPO",
                                                  "EST",
                                                  "EUS",
                                                  "FAO",
                                                  "FAS",
                                                  "FIL",
                                                  "FIN",
                                                  "FRA",
                                                  "FRM",
                                                  "FRY",
                                                  "GLA",
                                                  "GLE",
                                                  "GLG",
                                                  "GRC",
                                                  "GUJ",
                                                  "HAT",
                                                  "HEB",
                                                  "HIN",
                                                  "HRV",
                                                  "HUN",
                                                  "HYE",
                                                  "IKU",
                                                  "IND",
                                                  "ISL",
                                                  "ITA",
                                                  "ITA_OLD",
                                                  "JAV",
                                                  "JPN",
                                                  "JPN_VERT",
                                                  "KAN",
                                                  "KAT",
                                                  "KAT_OLD",
                                                  "KAZ",
                                                  "KHM",
                                                  "KIR",
                                                  "KMR",
                                                  "KOR",
                                                  "KOR_VERT",
                                                  "LAO",
                                                  "LAT",
                                                  "LAV",
                                                  "LIT",
                                                  "LTZ",
                                                  "MAL",
                                                  "MAR",
                                                  "MKD",
                                                  "MLT",
                                                  "MON",
                                                  "MRI",
                                                  "MSA",
                                                  "MYA",
                                                  "NEP",
                                                  "NLD",
                                                  "NOR",
                                                  "OCI",
                                                  "ORI",
                                                  "OSD",
                                                  "PAN",
                                                  "POL",
                                                  "POR",
                                                  "PUS",
                                                  "QUE",
                                                  "RON",
                                                  "RUS",
                                                  "SAN",
                                                  "SIN",
                                                  "SLK",
                                                  "SLV",
                                                  "SND",
                                                  "SPA",
                                                  "SPA_OLD",
                                                  "SQI",
                                                  "SRP",
                                                  "SRP_LATN",
                                                  "SUN",
                                                  "SWA",
                                                  "SWE",
                                                  "SYR",
                                                  "TAM",
                                                  "TAT",
                                                  "TEL",
                                                  "TGK",
                                                  "THA",
                                                  "TIR",
                                                  "TON",
                                                  "TUR",
                                                  "UIG",
                                                  "UKR",
                                                  "URD",
                                                  "UZB",
                                                  "UZB_CYRL",
                                                  "VIE",
                                                  "YID",
                                                  "YOR"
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
                                        "name": "script",
                                        "description": "Wrapper for an OCR script.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "script",
                                            "description": "Script codes for OCR.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "ARABIC",
                                                  "ARMENIAN",
                                                  "BENGALI",
                                                  "CANADIAN_ABORIGINAL",
                                                  "CHEROKEE",
                                                  "CYRILLIC",
                                                  "DEVANAGARI",
                                                  "ETHIOPIC",
                                                  "FRAKTUR",
                                                  "GEORGIAN",
                                                  "GREEK",
                                                  "GUJARATI",
                                                  "GURMUKHI",
                                                  "HAN_SIMPLIFIED",
                                                  "HAN_SIMPLIFIED_VERT",
                                                  "HAN_TRADITIONAL",
                                                  "HAN_TRADITIONAL_VERT",
                                                  "HANGUL",
                                                  "HANGUL_VERT",
                                                  "HEBREW",
                                                  "JAPANESE",
                                                  "JAPANESE_VERT",
                                                  "KANNADA",
                                                  "KHMER",
                                                  "LAO",
                                                  "LATIN",
                                                  "MALAYALAM",
                                                  "MYANMAR",
                                                  "ORIYA",
                                                  "SINHALA",
                                                  "SYRIAC",
                                                  "TAMIL",
                                                  "TELUGU",
                                                  "THAANA",
                                                  "THAI",
                                                  "TIBETAN",
                                                  "VIETNAMESE"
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
                              }
                            ]
                          }
                        ]
                      },
                      {
                        "name": "extractFormFields",
                        "description": "Extracts form field data from a PDF document.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "extractLayoutAwareTextV2",
                        "description": "Extracts text blocks and bounding boxes from a PDF as structured JSON grouped by page.\nReplaces the deprecated `documentToText.extractLayoutAwareContent` operation\n(`DocumentExtractLayoutAwareContentOperation`). The response schema differs from the legacy\nresult, so consumers must update their result parsing when migrating.\nThe `config.format` option selects plain text, Markdown, or HTML for each block's content;\nthe result remains structured JSON. This operation only supports PDFs.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "pageRange",
                            "description": "Page range for document extraction.",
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
                                "name": "startPageInclusive",
                                "description": "Start page index (0-based, inclusive). If not provided, defaults to start of document.",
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
                                "name": "endPageExclusive",
                                "description": "End page index (0-based, exclusive). If not provided, defaults to end of document.",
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
                            "name": "config",
                            "description": "Configuration for v2 layout-aware document text extraction.",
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
                                "name": "format",
                                "description": "Format in which to return extracted text.",
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "TEXT",
                                      "MARKDOWN",
                                      "HTML"
                                    ]
                                  }
                                },
                                "required": false,
                                "format": null,
                                "example": "",
                                "children": []
                              },
                              {
                                "name": "mode",
                                "description": "OCR mode for document extraction.",
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "AUTO",
                                      "ELECTRONIC",
                                      "SCAN"
                                    ]
                                  }
                                },
                                "required": false,
                                "format": null,
                                "example": "",
                                "children": []
                              },
                              {
                                "name": "languages",
                                "description": "List of OCR languages or scripts to use.",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "OcrLanguageOrScript",
                                    "listItemType": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "language": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "script": {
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
                                    "name": "OcrLanguageOrScript",
                                    "description": "Either a specific language or a script for OCR.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "language": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "script": {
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
                                        "name": "language",
                                        "description": "Wrapper for an OCR language.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "language",
                                            "description": "Language codes for OCR.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "AFR",
                                                  "AMH",
                                                  "ARA",
                                                  "ASM",
                                                  "AZE",
                                                  "AZE_CYRL",
                                                  "BEL",
                                                  "BEN",
                                                  "BOD",
                                                  "BOS",
                                                  "BRE",
                                                  "BUL",
                                                  "CAT",
                                                  "CEB",
                                                  "CES",
                                                  "CHI_SIM",
                                                  "CHI_SIM_VERT",
                                                  "CHI_TRA",
                                                  "CHI_TRA_VERT",
                                                  "CHR",
                                                  "COS",
                                                  "CYM",
                                                  "DAN",
                                                  "DEU",
                                                  "DIV",
                                                  "DZO",
                                                  "ELL",
                                                  "ENG",
                                                  "ENM",
                                                  "EPO",
                                                  "EST",
                                                  "EUS",
                                                  "FAO",
                                                  "FAS",
                                                  "FIL",
                                                  "FIN",
                                                  "FRA",
                                                  "FRM",
                                                  "FRY",
                                                  "GLA",
                                                  "GLE",
                                                  "GLG",
                                                  "GRC",
                                                  "GUJ",
                                                  "HAT",
                                                  "HEB",
                                                  "HIN",
                                                  "HRV",
                                                  "HUN",
                                                  "HYE",
                                                  "IKU",
                                                  "IND",
                                                  "ISL",
                                                  "ITA",
                                                  "ITA_OLD",
                                                  "JAV",
                                                  "JPN",
                                                  "JPN_VERT",
                                                  "KAN",
                                                  "KAT",
                                                  "KAT_OLD",
                                                  "KAZ",
                                                  "KHM",
                                                  "KIR",
                                                  "KMR",
                                                  "KOR",
                                                  "KOR_VERT",
                                                  "LAO",
                                                  "LAT",
                                                  "LAV",
                                                  "LIT",
                                                  "LTZ",
                                                  "MAL",
                                                  "MAR",
                                                  "MKD",
                                                  "MLT",
                                                  "MON",
                                                  "MRI",
                                                  "MSA",
                                                  "MYA",
                                                  "NEP",
                                                  "NLD",
                                                  "NOR",
                                                  "OCI",
                                                  "ORI",
                                                  "OSD",
                                                  "PAN",
                                                  "POL",
                                                  "POR",
                                                  "PUS",
                                                  "QUE",
                                                  "RON",
                                                  "RUS",
                                                  "SAN",
                                                  "SIN",
                                                  "SLK",
                                                  "SLV",
                                                  "SND",
                                                  "SPA",
                                                  "SPA_OLD",
                                                  "SQI",
                                                  "SRP",
                                                  "SRP_LATN",
                                                  "SUN",
                                                  "SWA",
                                                  "SWE",
                                                  "SYR",
                                                  "TAM",
                                                  "TAT",
                                                  "TEL",
                                                  "TGK",
                                                  "THA",
                                                  "TIR",
                                                  "TON",
                                                  "TUR",
                                                  "UIG",
                                                  "UKR",
                                                  "URD",
                                                  "UZB",
                                                  "UZB_CYRL",
                                                  "VIE",
                                                  "YID",
                                                  "YOR"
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
                                        "name": "script",
                                        "description": "Wrapper for an OCR script.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "script",
                                            "description": "Script codes for OCR.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "ARABIC",
                                                  "ARMENIAN",
                                                  "BENGALI",
                                                  "CANADIAN_ABORIGINAL",
                                                  "CHEROKEE",
                                                  "CYRILLIC",
                                                  "DEVANAGARI",
                                                  "ETHIOPIC",
                                                  "FRAKTUR",
                                                  "GEORGIAN",
                                                  "GREEK",
                                                  "GUJARATI",
                                                  "GURMUKHI",
                                                  "HAN_SIMPLIFIED",
                                                  "HAN_SIMPLIFIED_VERT",
                                                  "HAN_TRADITIONAL",
                                                  "HAN_TRADITIONAL_VERT",
                                                  "HANGUL",
                                                  "HANGUL_VERT",
                                                  "HEBREW",
                                                  "JAPANESE",
                                                  "JAPANESE_VERT",
                                                  "KANNADA",
                                                  "KHMER",
                                                  "LAO",
                                                  "LATIN",
                                                  "MALAYALAM",
                                                  "MYANMAR",
                                                  "ORIYA",
                                                  "SINHALA",
                                                  "SYRIAC",
                                                  "TAMIL",
                                                  "TELUGU",
                                                  "THAANA",
                                                  "THAI",
                                                  "TIBETAN",
                                                  "VIETNAMESE"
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
                              }
                            ]
                          }
                        ]
                      },
                      {
                        "name": "extractTextV2",
                        "description": "Extract text across all pages using the v2 text extraction endpoint with per page text.\nThis only supports PDFs.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "pageRange",
                            "description": "Page range for document extraction.",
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
                                "name": "startPageInclusive",
                                "description": "Start page index (0-based, inclusive). If not provided, defaults to start of document.",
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
                                "name": "endPageExclusive",
                                "description": "End page index (0-based, exclusive). If not provided, defaults to end of document.",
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
                            "name": "config",
                            "description": "Configuration for v2 document text extraction.",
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
                                "name": "format",
                                "description": "Format in which to return extracted text.",
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "TEXT",
                                      "MARKDOWN",
                                      "HTML"
                                    ]
                                  }
                                },
                                "required": false,
                                "format": null,
                                "example": "",
                                "children": []
                              },
                              {
                                "name": "mode",
                                "description": "OCR mode for document extraction.",
                                "generalDescription": null,
                                "type": {
                                  "type": "enumType",
                                  "enumType": {
                                    "items": [
                                      "AUTO",
                                      "ELECTRONIC",
                                      "SCAN"
                                    ]
                                  }
                                },
                                "required": false,
                                "format": null,
                                "example": "",
                                "children": []
                              },
                              {
                                "name": "languages",
                                "description": "List of OCR languages or scripts to use.",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "OcrLanguageOrScript",
                                    "listItemType": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "language": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "script": {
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
                                    "name": "OcrLanguageOrScript",
                                    "description": "Either a specific language or a script for OCR.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "language": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "script": {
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
                                        "name": "language",
                                        "description": "Wrapper for an OCR language.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "language",
                                            "description": "Language codes for OCR.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "AFR",
                                                  "AMH",
                                                  "ARA",
                                                  "ASM",
                                                  "AZE",
                                                  "AZE_CYRL",
                                                  "BEL",
                                                  "BEN",
                                                  "BOD",
                                                  "BOS",
                                                  "BRE",
                                                  "BUL",
                                                  "CAT",
                                                  "CEB",
                                                  "CES",
                                                  "CHI_SIM",
                                                  "CHI_SIM_VERT",
                                                  "CHI_TRA",
                                                  "CHI_TRA_VERT",
                                                  "CHR",
                                                  "COS",
                                                  "CYM",
                                                  "DAN",
                                                  "DEU",
                                                  "DIV",
                                                  "DZO",
                                                  "ELL",
                                                  "ENG",
                                                  "ENM",
                                                  "EPO",
                                                  "EST",
                                                  "EUS",
                                                  "FAO",
                                                  "FAS",
                                                  "FIL",
                                                  "FIN",
                                                  "FRA",
                                                  "FRM",
                                                  "FRY",
                                                  "GLA",
                                                  "GLE",
                                                  "GLG",
                                                  "GRC",
                                                  "GUJ",
                                                  "HAT",
                                                  "HEB",
                                                  "HIN",
                                                  "HRV",
                                                  "HUN",
                                                  "HYE",
                                                  "IKU",
                                                  "IND",
                                                  "ISL",
                                                  "ITA",
                                                  "ITA_OLD",
                                                  "JAV",
                                                  "JPN",
                                                  "JPN_VERT",
                                                  "KAN",
                                                  "KAT",
                                                  "KAT_OLD",
                                                  "KAZ",
                                                  "KHM",
                                                  "KIR",
                                                  "KMR",
                                                  "KOR",
                                                  "KOR_VERT",
                                                  "LAO",
                                                  "LAT",
                                                  "LAV",
                                                  "LIT",
                                                  "LTZ",
                                                  "MAL",
                                                  "MAR",
                                                  "MKD",
                                                  "MLT",
                                                  "MON",
                                                  "MRI",
                                                  "MSA",
                                                  "MYA",
                                                  "NEP",
                                                  "NLD",
                                                  "NOR",
                                                  "OCI",
                                                  "ORI",
                                                  "OSD",
                                                  "PAN",
                                                  "POL",
                                                  "POR",
                                                  "PUS",
                                                  "QUE",
                                                  "RON",
                                                  "RUS",
                                                  "SAN",
                                                  "SIN",
                                                  "SLK",
                                                  "SLV",
                                                  "SND",
                                                  "SPA",
                                                  "SPA_OLD",
                                                  "SQI",
                                                  "SRP",
                                                  "SRP_LATN",
                                                  "SUN",
                                                  "SWA",
                                                  "SWE",
                                                  "SYR",
                                                  "TAM",
                                                  "TAT",
                                                  "TEL",
                                                  "TGK",
                                                  "THA",
                                                  "TIR",
                                                  "TON",
                                                  "TUR",
                                                  "UIG",
                                                  "UKR",
                                                  "URD",
                                                  "UZB",
                                                  "UZB_CYRL",
                                                  "VIE",
                                                  "YID",
                                                  "YOR"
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
                                        "name": "script",
                                        "description": "Wrapper for an OCR script.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "script",
                                            "description": "Script codes for OCR.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "ARABIC",
                                                  "ARMENIAN",
                                                  "BENGALI",
                                                  "CANADIAN_ABORIGINAL",
                                                  "CHEROKEE",
                                                  "CYRILLIC",
                                                  "DEVANAGARI",
                                                  "ETHIOPIC",
                                                  "FRAKTUR",
                                                  "GEORGIAN",
                                                  "GREEK",
                                                  "GUJARATI",
                                                  "GURMUKHI",
                                                  "HAN_SIMPLIFIED",
                                                  "HAN_SIMPLIFIED_VERT",
                                                  "HAN_TRADITIONAL",
                                                  "HAN_TRADITIONAL_VERT",
                                                  "HANGUL",
                                                  "HANGUL_VERT",
                                                  "HEBREW",
                                                  "JAPANESE",
                                                  "JAPANESE_VERT",
                                                  "KANNADA",
                                                  "KHMER",
                                                  "LAO",
                                                  "LATIN",
                                                  "MALAYALAM",
                                                  "MYANMAR",
                                                  "ORIYA",
                                                  "SINHALA",
                                                  "SYRIAC",
                                                  "TAMIL",
                                                  "TELUGU",
                                                  "THAANA",
                                                  "THAI",
                                                  "TIBETAN",
                                                  "VIETNAMESE"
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
                              }
                            ]
                          }
                        ]
                      },
                      {
                        "name": "extractUnstructuredTextFromPage",
                        "description": "Extracts unstructured text from a specified page.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "pageNumber",
                            "description": "The page number.",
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
                        "name": "extractLayoutAwareContent",
                        "description": "Deprecated. Use `documentToText.extractLayoutAwareTextV2`\n(`ExtractDocumentLayoutAwareTextV2Operation`) instead.\nThe replacement uses a different response schema; update result parsing when migrating.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "parameters",
                            "description": "Parameters for layout-aware content extraction.",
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
                                "name": "languages",
                                "description": "The languages to use for extraction.",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "OcrLanguage",
                                    "listItemType": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "AFR",
                                          "AMH",
                                          "ARA",
                                          "ASM",
                                          "AZE",
                                          "AZE_CYRL",
                                          "BEL",
                                          "BEN",
                                          "BOD",
                                          "BOS",
                                          "BRE",
                                          "BUL",
                                          "CAT",
                                          "CEB",
                                          "CES",
                                          "CHI_SIM",
                                          "CHI_SIM_VERT",
                                          "CHI_TRA",
                                          "CHI_TRA_VERT",
                                          "CHR",
                                          "COS",
                                          "CYM",
                                          "DAN",
                                          "DEU",
                                          "DIV",
                                          "DZO",
                                          "ELL",
                                          "ENG",
                                          "ENM",
                                          "EPO",
                                          "EST",
                                          "EUS",
                                          "FAO",
                                          "FAS",
                                          "FIL",
                                          "FIN",
                                          "FRA",
                                          "FRM",
                                          "FRY",
                                          "GLA",
                                          "GLE",
                                          "GLG",
                                          "GRC",
                                          "GUJ",
                                          "HAT",
                                          "HEB",
                                          "HIN",
                                          "HRV",
                                          "HUN",
                                          "HYE",
                                          "IKU",
                                          "IND",
                                          "ISL",
                                          "ITA",
                                          "ITA_OLD",
                                          "JAV",
                                          "JPN",
                                          "JPN_VERT",
                                          "KAN",
                                          "KAT",
                                          "KAT_OLD",
                                          "KAZ",
                                          "KHM",
                                          "KIR",
                                          "KMR",
                                          "KOR",
                                          "KOR_VERT",
                                          "LAO",
                                          "LAT",
                                          "LAV",
                                          "LIT",
                                          "LTZ",
                                          "MAL",
                                          "MAR",
                                          "MKD",
                                          "MLT",
                                          "MON",
                                          "MRI",
                                          "MSA",
                                          "MYA",
                                          "NEP",
                                          "NLD",
                                          "NOR",
                                          "OCI",
                                          "ORI",
                                          "OSD",
                                          "PAN",
                                          "POL",
                                          "POR",
                                          "PUS",
                                          "QUE",
                                          "RON",
                                          "RUS",
                                          "SAN",
                                          "SIN",
                                          "SLK",
                                          "SLV",
                                          "SND",
                                          "SPA",
                                          "SPA_OLD",
                                          "SQI",
                                          "SRP",
                                          "SRP_LATN",
                                          "SUN",
                                          "SWA",
                                          "SWE",
                                          "SYR",
                                          "TAM",
                                          "TAT",
                                          "TEL",
                                          "TGK",
                                          "THA",
                                          "TIR",
                                          "TON",
                                          "TUR",
                                          "UIG",
                                          "UKR",
                                          "URD",
                                          "UZB",
                                          "UZB_CYRL",
                                          "VIE",
                                          "YID",
                                          "YOR"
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
                                    "name": "OcrLanguage",
                                    "description": "Language codes for OCR.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "AFR",
                                          "AMH",
                                          "ARA",
                                          "ASM",
                                          "AZE",
                                          "AZE_CYRL",
                                          "BEL",
                                          "BEN",
                                          "BOD",
                                          "BOS",
                                          "BRE",
                                          "BUL",
                                          "CAT",
                                          "CEB",
                                          "CES",
                                          "CHI_SIM",
                                          "CHI_SIM_VERT",
                                          "CHI_TRA",
                                          "CHI_TRA_VERT",
                                          "CHR",
                                          "COS",
                                          "CYM",
                                          "DAN",
                                          "DEU",
                                          "DIV",
                                          "DZO",
                                          "ELL",
                                          "ENG",
                                          "ENM",
                                          "EPO",
                                          "EST",
                                          "EUS",
                                          "FAO",
                                          "FAS",
                                          "FIL",
                                          "FIN",
                                          "FRA",
                                          "FRM",
                                          "FRY",
                                          "GLA",
                                          "GLE",
                                          "GLG",
                                          "GRC",
                                          "GUJ",
                                          "HAT",
                                          "HEB",
                                          "HIN",
                                          "HRV",
                                          "HUN",
                                          "HYE",
                                          "IKU",
                                          "IND",
                                          "ISL",
                                          "ITA",
                                          "ITA_OLD",
                                          "JAV",
                                          "JPN",
                                          "JPN_VERT",
                                          "KAN",
                                          "KAT",
                                          "KAT_OLD",
                                          "KAZ",
                                          "KHM",
                                          "KIR",
                                          "KMR",
                                          "KOR",
                                          "KOR_VERT",
                                          "LAO",
                                          "LAT",
                                          "LAV",
                                          "LIT",
                                          "LTZ",
                                          "MAL",
                                          "MAR",
                                          "MKD",
                                          "MLT",
                                          "MON",
                                          "MRI",
                                          "MSA",
                                          "MYA",
                                          "NEP",
                                          "NLD",
                                          "NOR",
                                          "OCI",
                                          "ORI",
                                          "OSD",
                                          "PAN",
                                          "POL",
                                          "POR",
                                          "PUS",
                                          "QUE",
                                          "RON",
                                          "RUS",
                                          "SAN",
                                          "SIN",
                                          "SLK",
                                          "SLV",
                                          "SND",
                                          "SPA",
                                          "SPA_OLD",
                                          "SQI",
                                          "SRP",
                                          "SRP_LATN",
                                          "SUN",
                                          "SWA",
                                          "SWE",
                                          "SYR",
                                          "TAM",
                                          "TAT",
                                          "TEL",
                                          "TGK",
                                          "THA",
                                          "TIR",
                                          "TON",
                                          "TUR",
                                          "UIG",
                                          "UKR",
                                          "URD",
                                          "UZB",
                                          "UZB_CYRL",
                                          "VIE",
                                          "YID",
                                          "YOR"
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
                          }
                        ]
                      },
                      {
                        "name": "ocrOnPages",
                        "description": "Creates access patterns for OCR across pages of a document.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "parameters",
                            "description": "Parameters for OCR (Optical Character Recognition) operations.",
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
                                "name": "outputFormat",
                                "description": "The output format for OCR results.",
                                "generalDescription": null,
                                "type": {
                                  "type": "unionType",
                                  "unionType": {
                                    "subTypes": {
                                      "hocr": {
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
                                    "name": "hocr",
                                    "description": "hOCR (HTML-based OCR) output format.",
                                    "generalDescription": null,
                                    "type": {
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
                                    "description": "Plain text output format for OCR.",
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
                                "name": "languages",
                                "description": "The languages or scripts to use for OCR.",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "OcrLanguageOrScript",
                                    "listItemType": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "language": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "script": {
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
                                    "name": "OcrLanguageOrScript",
                                    "description": "Either a specific language or a script for OCR.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "language": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "script": {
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
                                        "name": "language",
                                        "description": "Wrapper for an OCR language.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "language",
                                            "description": "Language codes for OCR.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "AFR",
                                                  "AMH",
                                                  "ARA",
                                                  "ASM",
                                                  "AZE",
                                                  "AZE_CYRL",
                                                  "BEL",
                                                  "BEN",
                                                  "BOD",
                                                  "BOS",
                                                  "BRE",
                                                  "BUL",
                                                  "CAT",
                                                  "CEB",
                                                  "CES",
                                                  "CHI_SIM",
                                                  "CHI_SIM_VERT",
                                                  "CHI_TRA",
                                                  "CHI_TRA_VERT",
                                                  "CHR",
                                                  "COS",
                                                  "CYM",
                                                  "DAN",
                                                  "DEU",
                                                  "DIV",
                                                  "DZO",
                                                  "ELL",
                                                  "ENG",
                                                  "ENM",
                                                  "EPO",
                                                  "EST",
                                                  "EUS",
                                                  "FAO",
                                                  "FAS",
                                                  "FIL",
                                                  "FIN",
                                                  "FRA",
                                                  "FRM",
                                                  "FRY",
                                                  "GLA",
                                                  "GLE",
                                                  "GLG",
                                                  "GRC",
                                                  "GUJ",
                                                  "HAT",
                                                  "HEB",
                                                  "HIN",
                                                  "HRV",
                                                  "HUN",
                                                  "HYE",
                                                  "IKU",
                                                  "IND",
                                                  "ISL",
                                                  "ITA",
                                                  "ITA_OLD",
                                                  "JAV",
                                                  "JPN",
                                                  "JPN_VERT",
                                                  "KAN",
                                                  "KAT",
                                                  "KAT_OLD",
                                                  "KAZ",
                                                  "KHM",
                                                  "KIR",
                                                  "KMR",
                                                  "KOR",
                                                  "KOR_VERT",
                                                  "LAO",
                                                  "LAT",
                                                  "LAV",
                                                  "LIT",
                                                  "LTZ",
                                                  "MAL",
                                                  "MAR",
                                                  "MKD",
                                                  "MLT",
                                                  "MON",
                                                  "MRI",
                                                  "MSA",
                                                  "MYA",
                                                  "NEP",
                                                  "NLD",
                                                  "NOR",
                                                  "OCI",
                                                  "ORI",
                                                  "OSD",
                                                  "PAN",
                                                  "POL",
                                                  "POR",
                                                  "PUS",
                                                  "QUE",
                                                  "RON",
                                                  "RUS",
                                                  "SAN",
                                                  "SIN",
                                                  "SLK",
                                                  "SLV",
                                                  "SND",
                                                  "SPA",
                                                  "SPA_OLD",
                                                  "SQI",
                                                  "SRP",
                                                  "SRP_LATN",
                                                  "SUN",
                                                  "SWA",
                                                  "SWE",
                                                  "SYR",
                                                  "TAM",
                                                  "TAT",
                                                  "TEL",
                                                  "TGK",
                                                  "THA",
                                                  "TIR",
                                                  "TON",
                                                  "TUR",
                                                  "UIG",
                                                  "UKR",
                                                  "URD",
                                                  "UZB",
                                                  "UZB_CYRL",
                                                  "VIE",
                                                  "YID",
                                                  "YOR"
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
                                        "name": "script",
                                        "description": "Wrapper for an OCR script.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "objectType",
                                          "objectType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": null,
                                        "children": [
                                          {
                                            "name": "script",
                                            "description": "Script codes for OCR.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "ARABIC",
                                                  "ARMENIAN",
                                                  "BENGALI",
                                                  "CANADIAN_ABORIGINAL",
                                                  "CHEROKEE",
                                                  "CYRILLIC",
                                                  "DEVANAGARI",
                                                  "ETHIOPIC",
                                                  "FRAKTUR",
                                                  "GEORGIAN",
                                                  "GREEK",
                                                  "GUJARATI",
                                                  "GURMUKHI",
                                                  "HAN_SIMPLIFIED",
                                                  "HAN_SIMPLIFIED_VERT",
                                                  "HAN_TRADITIONAL",
                                                  "HAN_TRADITIONAL_VERT",
                                                  "HANGUL",
                                                  "HANGUL_VERT",
                                                  "HEBREW",
                                                  "JAPANESE",
                                                  "JAPANESE_VERT",
                                                  "KANNADA",
                                                  "KHMER",
                                                  "LAO",
                                                  "LATIN",
                                                  "MALAYALAM",
                                                  "MYANMAR",
                                                  "ORIYA",
                                                  "SINHALA",
                                                  "SYRIAC",
                                                  "TAMIL",
                                                  "TELUGU",
                                                  "THAANA",
                                                  "THAI",
                                                  "TIBETAN",
                                                  "VIETNAMESE"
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
                              }
                            ]
                          },
                          {
                            "name": "pageNumber",
                            "description": "The page number.",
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
      },
      "example": "{\"transformation\":{\"type\":\"image\",\"encoding\":{\"type\":\"webp\"},\"operations\":[{\"type\":\"resize\",\"width\":800,\"height\":600}]}}"
    },
    "response": {
      "body": {
        "name": "TransformMediaItemResponse",
        "description": "The transformation was initiated successfully.",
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
            "name": "status",
            "description": "The status of a transformation job.",
            "generalDescription": null,
            "type": {
              "type": "enumType",
              "enumType": {
                "items": [
                  "PENDING",
                  "FAILED",
                  "SUCCESSFUL"
                ]
              }
            },
            "required": true,
            "format": null,
            "example": "",
            "children": []
          },
          {
            "name": "jobId",
            "description": "An identifier for a media item transformation job.\n",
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
      "example": ""
    },
    "errorResponses": []
  }
}
```
