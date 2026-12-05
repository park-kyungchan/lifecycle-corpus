---
title: "Delete File"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/files/delete-file/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Delete File

`DELETE /api/v2/datasets/{datasetRid}/files/{filePath}`

Operation: `v2.deleteFile`

Deletes a File from a Dataset. By default the file is deleted in a new transaction on the default 
branch - `master` for most enrollments. The file will still be visible on historical views.
#### Advanced Usage
See [Datasets Core Concepts](/docs/foundry/data-integration/datasets/) for details on using branches and transactions.
To **delete a File from a specific Branch** specify the Branch's name as `branchName`. A new delete Transaction 
will be created and committed on this branch.
To **delete a File using a manually opened Transaction**, specify the Transaction's resource identifier 
as `transactionRid`. The transaction must be of type `DELETE`. This is useful for deleting multiple files in a
single transaction. See [createTransaction](/docs/foundry/api/datasets-resources/transactions/create-transaction/) to 
open a transaction.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.deleteFile",
    "path": "/api/v2/datasets/{datasetRid}/files/{filePath}",
    "operationType": {
      "type": "delete",
      "delete": {}
    },
    "description": "Deletes a File from a Dataset. By default the file is deleted in a new transaction on the default \nbranch - `master` for most enrollments. The file will still be visible on historical views.\n#### Advanced Usage\nSee [Datasets Core Concepts](/docs/foundry/data-integration/datasets/) for details on using branches and transactions.\nTo **delete a File from a specific Branch** specify the Branch's name as `branchName`. A new delete Transaction \nwill be created and committed on this branch.\nTo **delete a File using a manually opened Transaction**, specify the Transaction's resource identifier \nas `transactionRid`. The transaction must be of type `DELETE`. This is useful for deleting multiple files in a\nsingle transaction. See [createTransaction](/docs/foundry/api/datasets-resources/transactions/create-transaction/) to \nopen a transaction.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-write`.\n",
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
        "name": "filePath",
        "description": "The path to a File within Foundry. Paths are relative and must not start with a leading slash.\nExamples: `my-file.txt`, `path/to/my-file.jpg`, `dataframe.snappy.parquet`.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "My Folder/my-file.csv",
        "children": []
      }
    ],
    "queryParameters": [
      {
        "name": "branchName",
        "description": "The name of the Branch on which to delete the File. Defaults to `master` for most enrollments.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": false,
        "format": null,
        "example": "master",
        "children": []
      },
      {
        "name": "transactionRid",
        "description": "The Resource Identifier (RID) of the open delete Transaction on which to delete the File.\n",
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
    ],
    "request": null,
    "response": null,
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
        "name": "FileNotFoundOnBranch",
        "errorCode": "NOT_FOUND",
        "description": "The requested file could not be found on the given branch, or the client token does not have access to it.\n",
        "parameters": [
          "datasetRid",
          "branchName",
          "path"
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
        "name": "InvalidParameterCombination",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The given parameters are individually valid but cannot be used in the given combination.\n",
        "parameters": [
          "validCombinations",
          "providedParameters"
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
        "name": "TransactionNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested transaction could not be found on the dataset, or the client token does not have access to it.\n",
        "parameters": [
          "datasetRid",
          "transactionRid"
        ]
      },
      {
        "name": "FileNotFoundOnTransactionRange",
        "errorCode": "NOT_FOUND",
        "description": "The requested file could not be found on the given transaction range, or the client token does not have access to it.\n",
        "parameters": [
          "datasetRid",
          "startTransactionRid",
          "endTransactionRid",
          "path"
        ]
      },
      {
        "name": "InvalidTransactionType",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The given transaction type is not valid. Valid transaction types are `SNAPSHOT`, `UPDATE`, `APPEND`, and `DELETE`.\n",
        "parameters": [
          "datasetRid",
          "transactionRid",
          "transactionType"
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
      },
      {
        "name": "CreateTransactionPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The provided token does not have permission to create a transaction on this dataset.\n",
        "parameters": [
          "datasetRid",
          "branchName"
        ]
      },
      {
        "name": "AbortTransactionPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The provided token does not have permission to abort the given transaction on the given dataset.\n",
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
        "name": "InvalidBranchName",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The requested branch name cannot be used. Branch names cannot be empty and must not look like RIDs or UUIDs.\n",
        "parameters": [
          "branchName"
        ]
      },
      {
        "name": "DeleteFilePermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not delete the File.",
        "parameters": [
          "datasetRid",
          "filePath"
        ]
      }
    ]
  }
}
```
