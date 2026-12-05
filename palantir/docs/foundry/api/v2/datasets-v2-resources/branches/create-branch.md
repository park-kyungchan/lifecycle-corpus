---
title: "Create Branch"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/branches/create-branch/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Branch

`POST /api/v2/datasets/{datasetRid}/branches`

Operation: `v2.createBranch`

Creates a branch on an existing dataset. A branch may optionally point to a (committed) transaction.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.createBranch",
    "path": "/api/v2/datasets/{datasetRid}/branches",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Creates a branch on an existing dataset. A branch may optionally point to a (committed) transaction.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-write`.\n",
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
    "queryParameters": [],
    "request": {
      "body": {
        "name": "CreateBranchRequest",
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
            "name": "transactionRid",
            "description": "The most recent OPEN or COMMITTED transaction on the branch. This will never be an ABORTED transaction.",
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
            "example": "ri.foundry.main.transaction.0a0207cb-26b7-415b-bc80-66a3aa3933f4",
            "children": []
          },
          {
            "name": "name",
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
        ]
      },
      "example": "{\"transactionRid\":\"ri.foundry.main.transaction.0a0207cb-26b7-415b-bc80-66a3aa3933f4\",\"name\":\"master\"}"
    },
    "response": {
      "body": {
        "name": "Branch",
        "description": "The created Branch",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"transactionRid\":\"ri.foundry.main.transaction.0a0207cb-26b7-415b-bc80-66a3aa3933f4\",\"name\":\"master\"}",
        "children": [
          {
            "name": "name",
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
          },
          {
            "name": "transactionRid",
            "description": "The most recent OPEN or COMMITTED transaction on the branch. This will never be an ABORTED transaction.",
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
            "example": "ri.foundry.main.transaction.0a0207cb-26b7-415b-bc80-66a3aa3933f4",
            "children": []
          }
        ]
      },
      "example": "{\"transactionRid\":\"ri.foundry.main.transaction.0a0207cb-26b7-415b-bc80-66a3aa3933f4\",\"name\":\"master\"}"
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
        "name": "TransactionNotCommitted",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The given transaction has not been committed.\n",
        "parameters": [
          "datasetRid",
          "transactionRid",
          "transactionStatus"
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
        "name": "CreateBranchPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The provided token does not have permission to create a branch of this dataset.\n",
        "parameters": [
          "datasetRid",
          "branchName"
        ]
      },
      {
        "name": "BranchAlreadyExists",
        "errorCode": "CONFLICT",
        "description": "The branch cannot be created because a branch with that name already exists.\n",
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
      }
    ]
  }
}
```
