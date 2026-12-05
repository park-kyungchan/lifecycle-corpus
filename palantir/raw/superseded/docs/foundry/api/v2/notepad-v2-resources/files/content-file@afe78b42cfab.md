---
title: "Content File"
source_url: "https://www.palantir.com/docs/foundry/api/v2/notepad-v2-resources/files/content-file/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Content File

`GET /api/v2/notepad/files/{fileRid}/content`

Operation: `v2.contentFile`

Download file content.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:notepad-export`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.contentFile",
    "path": "/api/v2/notepad/files/{fileRid}/content",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Download file content.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:notepad-export`.\n",
    "scopes": [
      {
        "name": "api:notepad-export"
      }
    ],
    "pathParameters": [
      {
        "name": "fileRid",
        "description": "The unique identifier for a File",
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
        "example": "ri.notepad.main.file.cf32c039-353c-4555-9704-eacfdfaa2c1c",
        "children": []
      }
    ],
    "queryParameters": [],
    "request": null,
    "response": {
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
      "example": ""
    },
    "errorResponses": [
      {
        "name": "ContentFilePermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not content the File.",
        "parameters": [
          "fileRid"
        ]
      }
    ]
  }
}
```
