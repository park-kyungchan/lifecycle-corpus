---
title: "Get Attachment Content"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/attachments/get-attachment-content/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Attachment Content

`GET /api/v2/ontologies/attachments/{attachmentRid}/content`

Operation: `v2.getAttachmentContentV2`

Get the content of an attachment.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getAttachmentContentV2",
    "path": "/api/v2/ontologies/attachments/{attachmentRid}/content",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Get the content of an attachment.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.\n",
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
        "name": "body",
        "description": "Success response.",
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
      "example": ""
    },
    "errorResponses": []
  }
}
```
