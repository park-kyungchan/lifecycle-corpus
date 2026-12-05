---
title: "List Property Attachments"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/attachment-properties/list-property-attachments/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Property Attachments

`GET /api/v2/ontologies/{ontology}/objects/{objectType}/{primaryKey}/attachments/{property}`

Operation: `v2.listPropertyAttachments`

Get the metadata of attachments parented to the given object.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listPropertyAttachments",
    "path": "/api/v2/ontologies/{ontology}/objects/{objectType}/{primaryKey}/attachments/{property}",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Get the metadata of attachments parented to the given object.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.\n",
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
      },
      {
        "name": "primaryKey",
        "description": "The primary key of the object containing the attachment.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "50030",
        "children": []
      },
      {
        "name": "property",
        "description": "The API name of the attachment property. To find the API name for your attachment,\ncheck the **Ontology Manager** or use the **Get object type** endpoint.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "performance",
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
        "description": "The Foundry branch to read from. If not specified, the default branch will be used.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": false,
        "format": null,
        "example": "ri.branch..branch.d827184f-ee0e-4351-8b70-efbe51e07252",
        "children": []
      }
    ],
    "request": null,
    "response": {
      "body": {
        "name": "AttachmentMetadataResponse",
        "description": "Success response.",
        "generalDescription": null,
        "type": {
          "type": "unionType",
          "unionType": {
            "subTypes": {
              "single": {
                "type": "objectType",
                "objectType": {}
              },
              "multiple": {
                "type": "objectType",
                "objectType": {}
              }
            }
          }
        },
        "required": true,
        "format": null,
        "example": "{\"type\":\"single\",\"rid\":\"ri.attachments.main.attachment.bb32154e-e043-4b00-9461-93136ca96b6f\",\"filename\":\"My Image.jpeg\",\"sizeBytes\":393469,\"mediaType\":\"image/jpeg\"}",
        "children": [
          {
            "name": "single",
            "description": "The representation of an attachment.",
            "generalDescription": null,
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
                "description": "The unique resource identifier of an attachment.",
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
                "name": "filename",
                "description": "The name of a File within Foundry. Examples: `my-file.txt`, `my-file.jpg`, `dataframe.snappy.parquet`.\n",
                "generalDescription": null,
                "type": {
                  "type": "stringType",
                  "stringType": {}
                },
                "required": true,
                "format": null,
                "example": "my-file.csv",
                "children": []
              },
              {
                "name": "sizeBytes",
                "description": "The size of the file or attachment in bytes.",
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
                "name": "mediaType",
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
              }
            ]
          },
          {
            "name": "multiple",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": false,
            "format": null,
            "example": null,
            "children": [
              {
                "name": "data",
                "description": null,
                "generalDescription": null,
                "type": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "AttachmentV2",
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
                    "name": "AttachmentV2",
                    "description": "The representation of an attachment.",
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
                        "description": "The unique resource identifier of an attachment.",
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
                        "name": "filename",
                        "description": "The name of a File within Foundry. Examples: `my-file.txt`, `my-file.jpg`, `dataframe.snappy.parquet`.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "my-file.csv",
                        "children": []
                      },
                      {
                        "name": "sizeBytes",
                        "description": "The size of the file or attachment in bytes.",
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
                        "name": "mediaType",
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
              }
            ]
          }
        ]
      },
      "example": "{\"type\":\"single\",\"rid\":\"ri.attachments.main.attachment.bb32154e-e043-4b00-9461-93136ca96b6f\",\"filename\":\"My Image.jpeg\",\"sizeBytes\":393469,\"mediaType\":\"image/jpeg\"}"
    },
    "errorResponses": []
  }
}
```
