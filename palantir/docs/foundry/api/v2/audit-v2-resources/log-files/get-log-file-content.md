---
title: "Get Log File Content"
source_url: "https://www.palantir.com/docs/foundry/api/v2/audit-v2-resources/log-files/get-log-file-content/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Log File Content

`GET /api/v2/audit/organizations/{organizationRid}/logFiles/{logFileId}/content`

Operation: `v2.getLogFileContent`

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:audit-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getLogFileContent",
    "path": "/api/v2/audit/organizations/{organizationRid}/logFiles/{logFileId}/content",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:audit-read`.\n",
    "scopes": [
      {
        "name": "api:audit-read"
      }
    ],
    "pathParameters": [
      {
        "name": "organizationRid",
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
        "example": "ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa",
        "children": []
      },
      {
        "name": "logFileId",
        "description": "The ID of an audit log file",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "S2VlcEV4cGxvcmluZw==",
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
        "name": "GetLogFileContentPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not content the LogFile.",
        "parameters": [
          "organizationRid",
          "logFileId"
        ]
      }
    ]
  }
}
```
