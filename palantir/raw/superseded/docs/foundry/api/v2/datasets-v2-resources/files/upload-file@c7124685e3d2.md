---
title: "Upload File"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/files/upload-file/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Upload File

`POST /api/v2/datasets/{datasetRid}/files/{filePath}/upload`

Operation: `v2.uploadFile`

Uploads a File to an existing Dataset.
The body of the request must contain the binary content of the file and the `Content-Type` header must be `application/octet-stream`.
By default the file is uploaded to a new transaction on the default branch - `master` for most enrollments.
If the file already exists only the most recent version will be visible in the updated view.
#### Advanced Usage
See [Datasets Core Concepts](/docs/foundry/data-integration/datasets/) for details on using branches and transactions. 
To **upload a file to a specific Branch** specify the Branch's name as `branchName`. A new transaction will 
be created and committed on this branch. By default the TransactionType will be `UPDATE`, to override this
default specify `transactionType` in addition to `branchName`. 
See [createBranch](/docs/foundry/api/datasets-resources/branches/create-branch/) to create a custom branch.
To **upload a file on a manually opened transaction** specify the Transaction's resource identifier as
`transactionRid`. This is useful for uploading multiple files in a single transaction. 
See [createTransaction](/docs/foundry/api/datasets-resources/transactions/create-transaction/) to open a transaction.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.uploadFile",
    "path": "/api/v2/datasets/{datasetRid}/files/{filePath}/upload",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Uploads a File to an existing Dataset.\nThe body of the request must contain the binary content of the file and the `Content-Type` header must be `application/octet-stream`.\nBy default the file is uploaded to a new transaction on the default branch - `master` for most enrollments.\nIf the file already exists only the most recent version will be visible in the updated view.\n#### Advanced Usage\nSee [Datasets Core Concepts](/docs/foundry/data-integration/datasets/) for details on using branches and transactions. \nTo **upload a file to a specific Branch** specify the Branch's name as `branchName`. A new transaction will \nbe created and committed on this branch. By default the TransactionType will be `UPDATE`, to override this\ndefault specify `transactionType` in addition to `branchName`. \nSee [createBranch](/docs/foundry/api/datasets-resources/branches/create-branch/) to create a custom branch.\nTo **upload a file on a manually opened transaction** specify the Transaction's resource identifier as\n`transactionRid`. This is useful for uploading multiple files in a single transaction. \nSee [createTransaction](/docs/foundry/api/datasets-resources/transactions/create-transaction/) to open a transaction.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-write`.\n",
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
        "description": "The name of the Branch on which to upload the File. Defaults to `master` for most enrollments.\n",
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
        "name": "transactionType",
        "description": "The type of the Transaction to create when using branchName. Defaults to `UPDATE`.\n",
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
        "required": false,
        "format": null,
        "example": "APPEND",
        "children": []
      },
      {
        "name": "transactionRid",
        "description": "The Resource Identifier (RID) of the open Transaction on which to upload the File.\n",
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
    "request": {
      "body": {
        "name": "body",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": {
          "type": "binaryFormat",
          "binaryFormat": {}
        },
        "example": null,
        "children": []
      },
      "example": null
    },
    "response": {
      "body": {
        "name": "File",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"path\":\"2020/09/30/trades.csv\",\"updatedTime\":\"2020-09-30T12:34:56.789Z\",\"transactionRid\":\"ri.foundry.main.transaction.0a0207cb-26b7-415b-bc80-66a3aa3933f4\"}",
        "children": [
          {
            "name": "path",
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
          },
          {
            "name": "sizeBytes",
            "description": null,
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
            "name": "updatedTime",
            "description": null,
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
            "example": "2020-09-30T12:34:56.789Z",
            "children": []
          }
        ]
      },
      "example": "{\"path\":\"2020/09/30/trades.csv\",\"updatedTime\":\"2020-09-30T12:34:56.789Z\",\"transactionRid\":\"ri.foundry.main.transaction.0a0207cb-26b7-415b-bc80-66a3aa3933f4\"}"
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
        "name": "FileAlreadyExists",
        "errorCode": "NOT_FOUND",
        "description": "The given file path already exists in the dataset and transaction.\n",
        "parameters": [
          "datasetRid",
          "transactionRid",
          "path"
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
        "name": "InvalidFilePath",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The provided file path is invalid. Check that the path does not start with a leading slash.\n",
        "parameters": [
          "filePath"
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
        "name": "UploadFilePermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not upload the File.",
        "parameters": [
          "datasetRid",
          "filePath"
        ]
      }
    ]
  }
}
```
