---
title: "Get End Offsets For Stream"
source_url: "https://www.palantir.com/docs/foundry/api/v2/streams-v2-resources/streams/get-end-offsets-for-stream/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get End Offsets For Stream

`GET /api/v2/highScale/streams/datasets/{datasetRid}/streams/{streamBranchName}/getEndOffsets`

Operation: `v2.getEndOffsetsForStream`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Get the end offsets for all partitions of a stream. The end offset is the offset of the next record that will be written to the partition.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:streams-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getEndOffsetsForStream",
    "path": "/api/v2/highScale/streams/datasets/{datasetRid}/streams/{streamBranchName}/getEndOffsets",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nGet the end offsets for all partitions of a stream. The end offset is the offset of the next record that will be written to the partition.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:streams-read`.\n",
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
        "name": "GetEndOffsetsResponse",
        "description": "The end offsets for each partition of a stream.\n",
        "generalDescription": null,
        "type": {
          "type": "mapType",
          "mapType": {
            "mapKeyAlias": "PartitionId",
            "mapKeyType": {
              "type": "stringType",
              "stringType": {}
            },
            "mapValueAlias": "long",
            "mapValueType": {
              "type": "stringType",
              "stringType": {}
            }
          }
        },
        "required": true,
        "format": null,
        "example": "{\"0\":100,\"1\":200}",
        "children": [
          {
            "name": "PartitionId",
            "description": "The identifier for a partition of a Foundry stream.\n",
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
            "example": null,
            "children": []
          }
        ]
      },
      "example": "{\"0\":100,\"1\":200}"
    },
    "errorResponses": [
      {
        "name": "GetEndOffsetsForStreamPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not getEndOffsets the Stream.",
        "parameters": [
          "datasetRid",
          "streamBranchName"
        ]
      }
    ]
  }
}
```
