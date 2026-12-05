---
title: "Upload Attachment"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/attachments/upload-attachment/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Upload Attachment

`POST /api/v2/ontologies/attachments/upload`

Operation: `v2.uploadAttachmentV2`

Upload an attachment to use in an action. Any attachment which has not been linked to an object via
an action within one hour after upload will be removed.
Previously mapped attachments which are not connected to any object anymore are also removed on
a biweekly basis.
The body of the request must contain the binary content of the file and the `Content-Type` header must be `application/octet-stream`.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.uploadAttachmentV2",
    "path": "/api/v2/ontologies/attachments/upload",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Upload an attachment to use in an action. Any attachment which has not been linked to an object via\nan action within one hour after upload will be removed.\nPreviously mapped attachments which are not connected to any object anymore are also removed on\na biweekly basis.\nThe body of the request must contain the binary content of the file and the `Content-Type` header must be `application/octet-stream`.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-write`.\n",
    "scopes": [
      {
        "name": "api:ontologies-write"
      }
    ],
    "pathParameters": [],
    "queryParameters": [
      {
        "name": "filename",
        "description": "The name of the file being uploaded.",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "My Image.jpeg",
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
