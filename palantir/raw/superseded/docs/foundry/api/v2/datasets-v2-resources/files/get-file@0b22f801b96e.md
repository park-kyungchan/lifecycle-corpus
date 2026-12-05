---
title: "Get File"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/files/get-file/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get File

`GET /api/v2/datasets/{datasetRid}/files/{filePath}`

Operation: `v2.getFile`

Gets metadata about a File contained in a Dataset. By default this retrieves the file's metadata from the latest
view of the default branch - `master` for most enrollments.
#### Advanced Usage
See [Datasets Core Concepts](/docs/foundry/data-integration/datasets/) for details on using branches and transactions. 
To **get a file's metadata from a specific Branch** specify the Branch's name as `branchName`. This will 
retrieve metadata for the most recent version of the file since the latest snapshot transaction, or the earliest
ancestor transaction of the branch if there are no snapshot transactions.
To **get a file's metadata from the resolved view of a transaction** specify the Transaction's resource identifier
as `endTransactionRid`. This will retrieve metadata for the most recent version of the file since the latest snapshot
transaction, or the earliest ancestor transaction if there are no snapshot transactions.
To **get a file's metadata from the resolved view of a range of transactions** specify the the start transaction's
resource identifier as `startTransactionRid` and the end transaction's resource identifier as `endTransactionRid`.
This will retrieve metadata for the most recent version of the file since the `startTransactionRid` up to the 
`endTransactionRid`. Behavior is undefined when the start and end transactions do not belong to the same root-to-leaf path.
To **get a file's metadata from a specific transaction** specify the Transaction's resource identifier as both the 
`startTransactionRid` and `endTransactionRid`.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getFile",
    "path": "/api/v2/datasets/{datasetRid}/files/{filePath}",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Gets metadata about a File contained in a Dataset. By default this retrieves the file's metadata from the latest\nview of the default branch - `master` for most enrollments.\n#### Advanced Usage\nSee [Datasets Core Concepts](/docs/foundry/data-integration/datasets/) for details on using branches and transactions. \nTo **get a file's metadata from a specific Branch** specify the Branch's name as `branchName`. This will \nretrieve metadata for the most recent version of the file since the latest snapshot transaction, or the earliest\nancestor transaction of the branch if there are no snapshot transactions.\nTo **get a file's metadata from the resolved view of a transaction** specify the Transaction's resource identifier\nas `endTransactionRid`. This will retrieve metadata for the most recent version of the file since the latest snapshot\ntransaction, or the earliest ancestor transaction if there are no snapshot transactions.\nTo **get a file's metadata from the resolved view of a range of transactions** specify the the start transaction's\nresource identifier as `startTransactionRid` and the end transaction's resource identifier as `endTransactionRid`.\nThis will retrieve metadata for the most recent version of the file since the `startTransactionRid` up to the \n`endTransactionRid`. Behavior is undefined when the start and end transactions do not belong to the same root-to-leaf path.\nTo **get a file's metadata from a specific transaction** specify the Transaction's resource identifier as both the \n`startTransactionRid` and `endTransactionRid`.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-read`.\n",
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
        "description": "The name of the Branch that contains the File. Defaults to `master` for most enrollments.\n",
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
        "name": "startTransactionRid",
        "description": "The Resource Identifier (RID) of the start Transaction.\n",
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
        "name": "endTransactionRid",
        "description": "The Resource Identifier (RID) of the end Transaction.\n",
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
        "name": "DatasetNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested dataset could not be found, or the client token does not have access to it.\n",
        "parameters": [
          "datasetRid"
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
        "name": "InvalidParameterCombination",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The given parameters are individually valid but cannot be used in the given combination.\n",
        "parameters": [
          "validCombinations",
          "providedParameters"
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
        "name": "TransactionNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested transaction could not be found on the dataset, or the client token does not have access to it.\n",
        "parameters": [
          "datasetRid",
          "transactionRid"
        ]
      },
      {
        "name": "FileNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given File could not be found.",
        "parameters": [
          "datasetRid",
          "filePath"
        ]
      }
    ]
  }
}
```
