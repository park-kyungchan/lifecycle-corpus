---
title: "Create Transaction"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/transactions/create-transaction/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Transaction

`POST /api/v2/datasets/{datasetRid}/transactions`

Operation: `v2.createTransaction`

Creates a Transaction on a Branch of a Dataset.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.createTransaction",
    "path": "/api/v2/datasets/{datasetRid}/transactions",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Creates a Transaction on a Branch of a Dataset.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-write`.\n",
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
      }
    ],
    "queryParameters": [
      {
        "name": "branchName",
        "description": "The name of the Branch on which to create the Transaction. Defaults to `master` for most enrollments.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": false,
        "format": null,
        "example": "master",
        "children": []
      }
    ],
    "request": {
      "body": {
        "name": "CreateTransactionRequest",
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
          }
        ]
      },
      "example": "{\"transactionType\":\"APPEND\"}"
    },
    "response": {
      "body": {
        "name": "Transaction",
        "description": "The created Transaction",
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
        "name": "OpenTransactionAlreadyExists",
        "errorCode": "CONFLICT",
        "description": "A transaction is already open on this dataset and branch. A branch of a dataset can only have one open transaction at a time.\n",
        "parameters": [
          "datasetRid",
          "branchName"
        ]
      },
      {
        "name": "InvalidBranchName",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The requested branch name cannot be used. Branch names cannot be empty and must not look like RIDs or UUIDs.\n",
        "parameters": [
          "branchName"
        ]
      },
      {
        "name": "CreateTransactionPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not create the Transaction.",
        "parameters": [
          "datasetRid"
        ]
      }
    ]
  }
}
```
