---
title: "Get Records From Stream"
source_url: "https://www.palantir.com/docs/foundry/api/v2/streams-v2-resources/streams/get-records-from-stream/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Records From Stream

`GET /api/v2/highScale/streams/datasets/{datasetRid}/streams/{streamBranchName}/getRecords`

Operation: `v2.getRecordsFromStream`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Get a batch of records from a stream for a given partition. Offsets are ordered from [0, inf) but may be sparse (e.g.: 0, 2, 3, 5).
Binary field values are returned as base64-encoded strings. Decode them to retrieve the original bytes.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:streams-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getRecordsFromStream",
    "path": "/api/v2/highScale/streams/datasets/{datasetRid}/streams/{streamBranchName}/getRecords",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nGet a batch of records from a stream for a given partition. Offsets are ordered from [0, inf) but may be sparse (e.g.: 0, 2, 3, 5).\nBinary field values are returned as base64-encoded strings. Decode them to retrieve the original bytes.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:streams-read`.\n",
    "scopes": [
      {
        "name": "api:streams-read"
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
        "description": "If provided, this endpoint will only read from the stream corresponding to the specified view RID. If\nnot provided, this endpoint will read from the latest stream on the branch.\n\nProviding this value is an advanced configuration, to be used when additional control over the\nunderlying streaming data structures is needed.\n",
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
      },
      {
        "name": "partitionId",
        "description": "The ID of the partition to retrieve records from.",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "0",
        "children": []
      },
      {
        "name": "startOffset",
        "description": "The inclusive beginning of the range to be retrieved. Leave empty when reading from the beginning of the partition.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": false,
        "format": {
          "type": "longFormat",
          "longFormat": {}
        },
        "example": "",
        "children": []
      },
      {
        "name": "limit",
        "description": "The total number of records to be retrieved. The response may contain fewer records than requested depending on number\nof records in the partition and server-defined limits.\n",
        "generalDescription": null,
        "type": {
          "type": "integerType",
          "integerType": {}
        },
        "required": true,
        "format": null,
        "example": "100",
        "children": []
      },
      {
        "name": "preview",
        "description": "Enables the use of preview functionality.",
        "generalDescription": null,
        "type": {
          "type": "booleanType",
          "booleanType": {}
        },
        "required": false,
        "format": null,
        "example": "true",
        "children": []
      }
    ],
    "request": null,
    "response": {
      "body": {
        "name": "GetRecordsResponse",
        "description": "A list of records from a stream with their offsets.\n",
        "generalDescription": null,
        "type": {
          "type": "listType",
          "listType": {
            "listItemAlias": "RecordWithOffset",
            "listItemType": {
              "type": "objectType",
              "objectType": {}
            }
          }
        },
        "required": true,
        "format": null,
        "example": "[{\"offset\":42,\"value\":{\"timestamp\":1731426022784,\"value\":\"Hello, World!\"}}]",
        "children": [
          {
            "name": "RecordWithOffset",
            "description": "A record retrieved from a stream, including its offset within the partition.\n",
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
                "name": "offset",
                "description": "The offset of the record within the partition.\n",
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
                "example": "",
                "children": []
              },
              {
                "name": "value",
                "description": "The record value as a map of field names to values.\n",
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
              }
            ]
          }
        ]
      },
      "example": "[{\"offset\":42,\"value\":{\"timestamp\":1731426022784,\"value\":\"Hello, World!\"}}]"
    },
    "errorResponses": [
      {
        "name": "GetRecordsFromStreamPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not getRecords the Stream.",
        "parameters": [
          "datasetRid",
          "streamBranchName"
        ]
      }
    ]
  }
}
```
