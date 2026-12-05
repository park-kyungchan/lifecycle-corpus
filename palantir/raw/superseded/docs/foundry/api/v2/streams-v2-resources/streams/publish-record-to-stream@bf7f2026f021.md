---
title: "Publish Record To Stream"
source_url: "https://www.palantir.com/docs/foundry/api/v2/streams-v2-resources/streams/publish-record-to-stream/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Publish Record To Stream

`POST /api/v2/highScale/streams/datasets/{datasetRid}/streams/{streamBranchName}/publishRecord`

Operation: `v2.publishRecordToStream`

Publish a single record to the stream. The record will be validated against the stream's schema, and
rejected if it is invalid.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:streams-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.publishRecordToStream",
    "path": "/api/v2/highScale/streams/datasets/{datasetRid}/streams/{streamBranchName}/publishRecord",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Publish a single record to the stream. The record will be validated against the stream's schema, and\nrejected if it is invalid.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:streams-write`.\n",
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
    "queryParameters": [],
    "request": {
      "body": {
        "name": "PublishRecordToStreamRequest",
        "description": null,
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
            "name": "record",
            "description": "The record to publish to the stream. Timestamp fields used as stream keys must use Unix epoch\nmilliseconds.\n",
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "string",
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
            "example": "{\"timestamp\":1731426022784,\"value\":\"Hello, World!\"}",
            "children": []
          },
          {
            "name": "viewRid",
            "description": "If provided, this endpoint will only write to the stream corresponding to the specified view RID. If\nnot provided, this endpoint will write the latest stream on the branch.\n\nProviding this value is an advanced configuration, to be used when additional control over the\nunderlying streaming data structures is needed.\n",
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
        ]
      },
      "example": "{\"record\":{\"timestamp\":1731426022784,\"value\":\"Hello, World!\"},\"viewRid\":\"ri.foundry-streaming.main.view.ecd4f0f6-8526-4468-9eda-14939449ad79\"}"
    },
    "response": null,
    "errorResponses": [
      {
        "name": "PublishRecordToStreamPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not publishRecord the Stream.",
        "parameters": [
          "datasetRid",
          "streamBranchName"
        ]
      }
    ]
  }
}
```
