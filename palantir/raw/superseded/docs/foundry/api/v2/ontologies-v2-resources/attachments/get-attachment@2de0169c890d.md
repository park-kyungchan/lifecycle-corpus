---
title: "Get Attachment"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/attachments/get-attachment/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Attachment

`GET /api/v2/ontologies/attachments/{attachmentRid}`

Operation: `v2.getAttachmentV2`

Get the metadata of an attachment.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getAttachmentV2",
    "path": "/api/v2/ontologies/attachments/{attachmentRid}",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Get the metadata of an attachment.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.\n",
    "scopes": [
      {
        "name": "api:ontologies-read"
      }
    ],
    "pathParameters": [
      {
        "name": "attachmentRid",
        "description": "The RID of the attachment.",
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
        "example": "ri.attachments.main.attachment.bb32154e-e043-4b00-9461-93136ca96b6f",
        "children": []
      }
    ],
    "queryParameters": [],
    "request": null,
    "response": {
      "body": {
        "name": "AttachmentV2",
        "description": "Success response.",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"rid\":\"ri.attachments.main.attachment.bb32154e-e043-4b00-9461-93136ca96b6f\",\"filename\":\"My Image.jpeg\",\"sizeBytes\":393469,\"mediaType\":\"image/jpeg\"}",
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
      "example": "{\"rid\":\"ri.attachments.main.attachment.bb32154e-e043-4b00-9461-93136ca96b6f\",\"filename\":\"My Image.jpeg\",\"sizeBytes\":393469,\"mediaType\":\"image/jpeg\"}"
    },
    "errorResponses": []
  }
}
```
