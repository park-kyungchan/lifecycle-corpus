---
title: "Read Table Dataset"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/datasets/read-table-dataset/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Read Table Dataset

`GET /api/v2/datasets/{datasetRid}/readTable`

Operation: `v2.readTableDataset`

Gets the content of a dataset as a table in the specified format.

This endpoint currently does not support views (virtual datasets composed of other datasets).


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.readTableDataset",
    "path": "/api/v2/datasets/{datasetRid}/readTable",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Gets the content of a dataset as a table in the specified format.\n\nThis endpoint currently does not support views (virtual datasets composed of other datasets).\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-read`.\n",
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
      }
    ],
    "queryParameters": [
      {
        "name": "branchName",
        "description": "The name of the Branch.\n",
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
      },
      {
        "name": "format",
        "description": "The export format. Must be `ARROW` or `CSV`.\n",
        "generalDescription": null,
        "type": {
          "type": "enumType",
          "enumType": {
            "items": [
              "ARROW",
              "CSV"
            ]
          }
        },
        "required": true,
        "format": null,
        "example": "CSV",
        "children": []
      },
      {
        "name": "columns",
        "description": "A subset of the dataset columns to include in the result. Defaults to all columns.\n",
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
        "example": "[\"id\",\"firstName\",\"lastName\"]",
        "children": []
      },
      {
        "name": "rowLimit",
        "description": "A limit on the number of rows to return. Note that row ordering is non-deterministic.\n",
        "generalDescription": null,
        "type": {
          "type": "integerType",
          "integerType": {}
        },
        "required": false,
        "format": null,
        "example": "",
        "children": []
      }
    ],
    "request": null,
    "response": {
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
      "example": ""
    },
    "errorResponses": [
      {
        "name": "ColumnTypesNotSupported",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The dataset contains column types that are not supported.\n",
        "parameters": [
          "datasetRid"
        ]
      },
      {
        "name": "ReadTableDatasetPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The provided token does not have permission to read the given dataset as a table.\n",
        "parameters": [
          "datasetRid"
        ]
      },
      {
        "name": "ReadTableError",
        "errorCode": "INTERNAL",
        "description": "An error occurred while reading the table. Refer to the message for more details.\n",
        "parameters": [
          "datasetRid",
          "message"
        ]
      },
      {
        "name": "ReadTableRowLimitExceeded",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The request to read the table generates a result that exceeds the allowed number of rows. For datasets not\nstored as Parquet there is a limit of 1 million rows. For datasets stored as Parquet there is no limit.\n",
        "parameters": [
          "datasetRid"
        ]
      },
      {
        "name": "ReadTableTimeout",
        "errorCode": "TIMEOUT",
        "description": "The request to read the table timed out.\n",
        "parameters": [
          "datasetRid"
        ]
      },
      {
        "name": "DatasetReadNotSupported",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The dataset does not support being read.\n",
        "parameters": [
          "datasetRid"
        ]
      },
      {
        "name": "SchemaNotFound",
        "errorCode": "NOT_FOUND",
        "description": "A schema could not be found for the given dataset and branch, or the client token does not have access to it.\n",
        "parameters": [
          "datasetRid",
          "branchName",
          "transactionRid"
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
      }
    ]
  }
}
```
