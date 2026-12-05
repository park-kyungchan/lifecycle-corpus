---
title: "Publish Binary Record To Stream"
source_url: "https://www.palantir.com/docs/foundry/api/v2/streams-v2-resources/streams/publish-binary-record-to-stream/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Publish Binary Record To Stream

`POST /api/v2/highScale/streams/datasets/{datasetRid}/streams/{streamBranchName}/publishBinaryRecord`

Operation: `v2.publishBinaryRecordToStream`

Publish a single binary record to the stream. The stream's schema must be a single binary field.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:streams-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.publishBinaryRecordToStream",
    "path": "/api/v2/highScale/streams/datasets/{datasetRid}/streams/{streamBranchName}/publishBinaryRecord",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Publish a single binary record to the stream. The stream's schema must be a single binary field.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:streams-write`.\n",
    "scopes": [
      {
        "name": "api:streams-write"
      }
    ],
    "pathParameters": [
      {
        "name": "datasetRid",
        "description": "The Resource Identifier (RID) of a Dataset.\n",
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
        "example": "ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da",
        "children": []
      },
      {
        "name": "streamBranchName",
        "description": "The name of a Branch.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "master",
        "children": []
      }
    ],
    "queryParameters": [
      {
        "name": "viewRid",
        "description": "If provided, this endpoint will only write to the stream corresponding to the specified view RID. If\nnot provided, this endpoint will write to the latest stream on the branch.\n\nProviding this value is an advanced configuration, to be used when additional control over the\nunderlying streaming data structures is needed.\n",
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
        "example": "ri.foundry-streaming.main.view.ecd4f0f6-8526-4468-9eda-14939449ad79",
        "children": []
      }
    ],
    "request": {
      "body": {
        "name": "body",
        "description": "The binary record to publish to the stream\n",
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
    "response": null,
    "errorResponses": [
      {
        "name": "PublishBinaryRecordToStreamPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not publishBinaryRecord the Stream.",
        "parameters": [
          "datasetRid",
          "streamBranchName"
        ]
      }
    ]
  }
}
```
