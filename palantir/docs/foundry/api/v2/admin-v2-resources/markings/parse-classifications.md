---
title: "Parse Classifications"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/markings/parse-classifications/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Parse Classifications

`POST /api/v2/admin/markings/parseClassifications`

Operation: `v2.parseClassifications`

Parses classification marking strings (e.g. `MTS//MNF`) into their component marking IDs.
Strings that cannot be parsed are returned in `errors` with a human-readable message.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.parseClassifications",
    "path": "/api/v2/admin/markings/parseClassifications",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Parses classification marking strings (e.g. `MTS//MNF`) into their component marking IDs.\nStrings that cannot be parsed are returned in `errors` with a human-readable message.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.\n",
    "scopes": [
      {
        "name": "api:admin-read"
      }
    ],
    "pathParameters": [],
    "queryParameters": [],
    "request": {
      "body": {
        "name": "ParseClassificationsRequest",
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
            "name": "classificationStrings",
            "description": "The classification strings to parse, e.g. `MTS//MNF`. Requests must contain between 1 and 1000 entries.\nDuplicate entries count toward this limit but are parsed only once. An empty list returns a\n`MissingBatchRequest` error, and more than 1000 entries returns a `BatchRequestSizeExceededLimit` error.\n",
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "string",
                "listItemType": {
                  "type": "stringType",
                  "stringType": {}
                }
              }
            },
            "required": false,
            "format": null,
            "example": "[\"MTS//MNF\",\"INVALID_MARKING\"]",
            "children": []
          }
        ]
      },
      "example": "{\"classificationStrings\":[\"MTS//MNF\",\"INVALID_MARKING\"]}"
    },
    "response": {
      "body": {
        "name": "ParseClassificationsResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"parsed\":{\"MTS//MNF\":[\"MNF\",\"MTS\"]},\"errors\":{\"INVALID_MARKING\":\"Unknown marking: INVALID_MARKING\"}}",
        "children": [
          {
            "name": "parsed",
            "description": "Map of valid classification strings to their component marking IDs. Strings that could not be parsed are absent from this map and appear in 'errors' instead.",
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "string",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "array",
                "mapValueType": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "MarkingId",
                    "listItemType": {
                      "type": "stringType",
                      "stringType": {}
                    }
                  }
                }
              }
            },
            "required": false,
            "format": null,
            "example": "{\"MTS//MNF\":[\"MNF\",\"MTS\"]}",
            "children": [
              {
                "name": "array",
                "description": null,
                "generalDescription": null,
                "type": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "MarkingId",
                    "listItemType": {
                      "type": "stringType",
                      "stringType": {}
                    }
                  }
                },
                "required": true,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "MarkingId",
                    "description": "The ID of a security marking.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": null,
                    "children": []
                  }
                ]
              }
            ]
          },
          {
            "name": "errors",
            "description": "Map of classification strings that could not be parsed to a human-readable error message.",
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "string",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "string",
                "mapValueType": {
                  "type": "stringType",
                  "stringType": {}
                }
              }
            },
            "required": false,
            "format": null,
            "example": "{\"INVALID_MARKING\":\"Unknown marking: INVALID_MARKING\"}",
            "children": []
          }
        ]
      },
      "example": "{\"parsed\":{\"MTS//MNF\":[\"MNF\",\"MTS\"]},\"errors\":{\"INVALID_MARKING\":\"Unknown marking: INVALID_MARKING\"}}"
    },
    "errorResponses": [
      {
        "name": "ParseClassificationsPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The provided token does not have permission to parse the given classification strings.",
        "parameters": [
          "classificationStrings"
        ]
      },
      {
        "name": "CbacUnavailable",
        "errorCode": "INVALID_ARGUMENT",
        "description": "CBAC is not available.",
        "parameters": []
      },
      {
        "name": "MissingBatchRequest",
        "errorCode": "INVALID_ARGUMENT",
        "description": "Batch requests must contain at least one element.",
        "parameters": []
      },
      {
        "name": "BatchRequestSizeExceededLimit",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The submitted batch request was too large.",
        "parameters": [
          "maximumBatchSize",
          "providedBatchSize"
        ]
      }
    ]
  }
}
```
