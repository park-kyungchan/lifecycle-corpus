---
title: "Upload Media"
source_url: "https://www.palantir.com/docs/foundry/api/v2/media-sets-v2-resources/media-sets/upload-media/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Upload Media

`PUT /api/v2/mediasets/media/upload`

Operation: `v2.uploadMedia`

Uploads a temporary media item. If the media item isn't persisted within 1 hour, the item will be deleted. 

If multiple resources are attributed to, usage will be attributed to the first one in the list.

The body of the request must contain the binary content of the file and the `Content-Type` header must be `application/octet-stream`.
Third-party applications using this endpoint via OAuth2 must request the following operation scopes: `api:ontologies-read api:ontologies-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.uploadMedia",
    "path": "/api/v2/mediasets/media/upload",
    "operationType": {
      "type": "put",
      "put": {}
    },
    "description": "Uploads a temporary media item. If the media item isn't persisted within 1 hour, the item will be deleted. \n\nIf multiple resources are attributed to, usage will be attributed to the first one in the list.\n\nThe body of the request must contain the binary content of the file and the `Content-Type` header must be `application/octet-stream`.\nThird-party applications using this endpoint via OAuth2 must request the following operation scopes: `api:ontologies-read api:ontologies-write`.\n",
    "scopes": [
      {
        "name": "api:ontologies-read"
      },
      {
        "name": "api:ontologies-write"
      }
    ],
    "pathParameters": [],
    "queryParameters": [
      {
        "name": "filename",
        "description": "A user-defined label for a media item within a media set. Required if the backing media set requires paths. \nUploading multiple files to the same path will result in only the most recent file being associated with the \npath.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "my-file.png",
        "children": []
      },
      {
        "name": "mediaItemRid",
        "description": "An optional RID to use for the media item to create. If omitted, the server will automatically generate a\nRID. In most cases, the server-generated RID should be preferred; only specify a custom RID if your\nworkflow strictly requires deterministic or client-controlled identifiers.\nThe RID must be in the format of `ri.mio.<instance>.media-item.<UUID>`, where `<instance>` is the same as \nthe instance part of the media set RID, and `<UUID>` is a UUID.\nAn `InvalidMediaItemRid` error will be thrown if the RID is not in the expected format.\nA `MediaItemRidAlreadyExists` error will be thrown if the media set already contains a media item with the same RID.\n",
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
    ],
    "request": {
      "body": {
        "name": "body",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": {
          "type": "binaryFormat",
          "binaryFormat": {}
        },
        "example": null,
        "children": []
      },
      "example": null
    },
    "response": {
      "body": {
        "name": "MediaReference",
        "description": "The media reference for the uploaded media.",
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
            "name": "mimeType",
            "description": "The [media type](https://www.iana.org/assignments/media-types/media-types.xhtml) of the file or attachment.\nExamples: `application/json`, `application/pdf`, `application/octet-stream`, `image/jpeg`\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "application/pdf",
            "children": []
          },
          {
            "name": "reference",
            "description": "A union of the types supported by media reference properties.\n",
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "mediaSetViewItem": {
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
                "name": "mediaSetViewItem",
                "description": null,
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "mediaSetViewItem",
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
                        "name": "mediaItemRid",
                        "description": "The Resource Identifier (RID) of an individual Media Item within a Media Set in Foundry.",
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
                        "name": "token",
                        "description": "A token that grants access to read specific media items.",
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
          }
        ]
      },
      "example": ""
    },
    "errorResponses": []
  }
}
```
