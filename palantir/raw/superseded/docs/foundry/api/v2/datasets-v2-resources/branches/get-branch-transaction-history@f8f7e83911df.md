---
title: "Get Branch Transaction History"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/branches/get-branch-transaction-history/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Branch Transaction History

`GET /api/v2/datasets/{datasetRid}/branches/{branchName}/transactions`

Operation: `v2.getBranchTransactionHistory`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Get the Transaction history for the given Dataset. When requesting all transactions, the endpoint returns them in reverse chronological order.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getBranchTransactionHistory",
    "path": "/api/v2/datasets/{datasetRid}/branches/{branchName}/transactions",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nGet the Transaction history for the given Dataset. When requesting all transactions, the endpoint returns them in reverse chronological order.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-read`.\n",
    "scopes": [
      {
        "name": "api:datasets-read"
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
        "name": "branchName",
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
        "name": "pageSize",
        "description": "The default pageSize is 20 transactions and the maximum allowed pageSize is 50 transactions\n",
        "generalDescription": null,
        "type": {
          "type": "integerType",
          "integerType": {}
        },
        "required": false,
        "format": null,
        "example": "",
        "children": []
      },
      {
        "name": "pageToken",
        "description": "The page token indicates where to start paging. This should be omitted from the first page's request.\nTo fetch the next page, clients should take the value from the `nextPageToken` field of the previous response\nand use it to populate the `pageToken` field of the next request.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": false,
        "format": null,
        "example": "",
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
        "name": "ListTransactionsResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"transactionType\":\"APPEND\",\"createdTime\":\"2020-09-30T14:30:00Z\",\"rid\":\"ri.foundry.main.transaction.0a0207cb-26b7-415b-bc80-66a3aa3933f4\",\"closedTime\":\"2020-09-30T21:00:00Z\",\"status\":\"COMMITTED\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "Transaction",
                "listItemType": {
                  "type": "objectType",
                  "objectType": {}
                }
              }
            },
            "required": false,
            "format": null,
            "example": "",
            "children": [
              {
                "name": "Transaction",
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
                    "name": "rid",
                    "description": "The Resource Identifier (RID) of a Transaction.\n",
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
                    "example": "ri.foundry.main.transaction.0a0207cb-26b7-415b-bc80-66a3aa3933f4",
                    "children": []
                  },
                  {
                    "name": "transactionType",
                    "description": "The type of a Transaction.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "APPEND",
                          "UPDATE",
                          "SNAPSHOT",
                          "DELETE"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "APPEND",
                    "children": []
                  },
                  {
                    "name": "status",
                    "description": "The status of a Transaction.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "ABORTED",
                          "COMMITTED",
                          "OPEN"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "COMMITTED",
                    "children": []
                  },
                  {
                    "name": "createdTime",
                    "description": "The timestamp when the transaction was created, in ISO 8601 timestamp format.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": {
                      "type": "dateTimeFormat",
                      "dateTimeFormat": {}
                    },
                    "example": "2020-09-30T14:30:00Z",
                    "children": []
                  },
                  {
                    "name": "closedTime",
                    "description": "The timestamp when the transaction was closed, in ISO 8601 timestamp format.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": {
                      "type": "dateTimeFormat",
                      "dateTimeFormat": {}
                    },
                    "example": "2020-09-30T21:00:00Z",
                    "children": []
                  }
                ]
              }
            ]
          },
          {
            "name": "nextPageToken",
            "description": "The page token indicates where to start paging. This should be omitted from the first page's request.\nTo fetch the next page, clients should take the value from the `nextPageToken` field of the previous response\nand use it to populate the `pageToken` field of the next request.\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": null,
            "example": "",
            "children": []
          }
        ]
      },
      "example": "{\"data\":[{\"transactionType\":\"APPEND\",\"createdTime\":\"2020-09-30T14:30:00Z\",\"rid\":\"ri.foundry.main.transaction.0a0207cb-26b7-415b-bc80-66a3aa3933f4\",\"closedTime\":\"2020-09-30T21:00:00Z\",\"status\":\"COMMITTED\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}"
    },
    "errorResponses": [
      {
        "name": "BranchNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested branch could not be found, or the client token does not have access to it.\n",
        "parameters": [
          "datasetRid",
          "branchName"
        ]
      },
      {
        "name": "DatasetNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested dataset could not be found, or the client token does not have access to it.\n",
        "parameters": [
          "datasetRid"
        ]
      },
      {
        "name": "GetBranchTransactionHistoryPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not transactions the Branch.",
        "parameters": [
          "datasetRid",
          "branchName"
        ]
      }
    ]
  }
}
```
