---
title: "Get Branch"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/branches/get-branch/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Branch

`GET /api/v2/datasets/{datasetRid}/branches/{branchName}`

Operation: `v2.getBranch`

Get a Branch of a Dataset.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getBranch",
    "path": "/api/v2/datasets/{datasetRid}/branches/{branchName}",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Get a Branch of a Dataset.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-read`.\n",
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
    "queryParameters": [],
    "request": null,
    "response": {
      "body": {
        "name": "Branch",
        "description": null,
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
      }
    ]
  }
}
```
