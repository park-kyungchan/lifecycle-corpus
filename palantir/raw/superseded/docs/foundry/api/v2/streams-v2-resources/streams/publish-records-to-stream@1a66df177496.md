---
title: "Publish Records To Stream"
source_url: "https://www.palantir.com/docs/foundry/api/v2/streams-v2-resources/streams/publish-records-to-stream/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Publish Records To Stream

`POST /api/v2/highScale/streams/datasets/{datasetRid}/streams/{streamBranchName}/publishRecords`

Operation: `v2.publishRecordsToStream`

Publish a batch of records to the stream. The records will be validated against the stream's schema, and
the batch will be rejected if one or more of the records are invalid.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:streams-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.publishRecordsToStream",
    "path": "/api/v2/highScale/streams/datasets/{datasetRid}/streams/{streamBranchName}/publishRecords",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Publish a batch of records to the stream. The records will be validated against the stream's schema, and\nthe batch will be rejected if one or more of the records are invalid.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:streams-write`.\n",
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
        "name": "PublishRecordsToStreamRequest",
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
            "name": "records",
            "description": "The records to publish to the stream. Timestamp fields used as stream keys must use Unix epoch\nmilliseconds.\n",
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "Record",
                "listItemType": {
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
                }
              }
            },
            "required": false,
            "format": null,
            "example": "",
            "children": [
              {
                "name": "Record",
                "description": "A record to be published to a stream.\n",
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
                "required": true,
                "format": null,
                "example": null,
                "children": []
              }
            ]
          },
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
        ]
      },
      "example": "{\"records\":[{\"timestamp\":1731426022784,\"value\":\"Hello, World!\"}],\"viewRid\":\"ri.foundry-streaming.main.view.ecd4f0f6-8526-4468-9eda-14939449ad79\"}"
    },
    "response": null,
    "errorResponses": [
      {
        "name": "PublishRecordsToStreamPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not publishRecords the Stream.",
        "parameters": [
          "datasetRid",
          "streamBranchName"
        ]
      }
    ]
  }
}
```
