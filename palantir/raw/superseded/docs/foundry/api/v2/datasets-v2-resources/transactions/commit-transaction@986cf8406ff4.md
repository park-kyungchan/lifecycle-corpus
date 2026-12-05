---
title: "Commit Transaction"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/transactions/commit-transaction/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Commit Transaction

`POST /api/v2/datasets/{datasetRid}/transactions/{transactionRid}/commit`

Operation: `v2.commitTransaction`

Commits an open Transaction. File modifications made on this Transaction are preserved and the Branch is
updated to point to the Transaction.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.commitTransaction",
    "path": "/api/v2/datasets/{datasetRid}/transactions/{transactionRid}/commit",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Commits an open Transaction. File modifications made on this Transaction are preserved and the Branch is\nupdated to point to the Transaction.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-write`.\n",
    "scopes": [
      {
        "name": "api:datasets-write"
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
        "name": "transactionRid",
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
      }
    ],
    "queryParameters": [],
    "request": null,
    "response": {
      "body": {
        "name": "Transaction",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"transactionType\":\"APPEND\",\"createdTime\":\"2020-09-30T14:30:00Z\",\"rid\":\"ri.foundry.main.transaction.0a0207cb-26b7-415b-bc80-66a3aa3933f4\",\"closedTime\":\"2020-09-30T21:00:00Z\",\"status\":\"COMMITTED\"}",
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
      },
      "example": "{\"transactionType\":\"APPEND\",\"createdTime\":\"2020-09-30T14:30:00Z\",\"rid\":\"ri.foundry.main.transaction.0a0207cb-26b7-415b-bc80-66a3aa3933f4\",\"closedTime\":\"2020-09-30T21:00:00Z\",\"status\":\"COMMITTED\"}"
    },
    "errorResponses": [
      {
        "name": "DatasetNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested dataset could not be found, or the client token does not have access to it.\n",
        "parameters": [
          "datasetRid"
        ]
      },
      {
        "name": "TransactionNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested transaction could not be found on the dataset, or the client token does not have access to it.\n",
        "parameters": [
          "datasetRid",
          "transactionRid"
        ]
      },
      {
        "name": "CommitTransactionPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The provided token does not have permission to commit the given transaction on the given dataset.\n",
        "parameters": [
          "datasetRid",
          "transactionRid"
        ]
      },
      {
        "name": "TransactionNotOpen",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The given transaction is not open.\n",
        "parameters": [
          "datasetRid",
          "transactionRid",
          "transactionStatus"
        ]
      }
    ]
  }
}
```
