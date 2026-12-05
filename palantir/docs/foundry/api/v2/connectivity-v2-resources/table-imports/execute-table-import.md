---
title: "Execute Table Import"
source_url: "https://www.palantir.com/docs/foundry/api/v2/connectivity-v2-resources/table-imports/execute-table-import/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Execute Table Import

`POST /api/v2/connectivity/connections/{connectionRid}/tableImports/{tableImportRid}/execute`

Operation: `v2.executeTableImport`

Executes the TableImport, which runs asynchronously as a [Foundry Build](/docs/foundry/data-integration/builds/).
The returned BuildRid can be used to check the status via the Orchestration API.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-table-import-execute`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.executeTableImport",
    "path": "/api/v2/connectivity/connections/{connectionRid}/tableImports/{tableImportRid}/execute",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Executes the TableImport, which runs asynchronously as a [Foundry Build](/docs/foundry/data-integration/builds/).\nThe returned BuildRid can be used to check the status via the Orchestration API.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-table-import-execute`.\n",
    "scopes": [
      {
        "name": "api:connectivity-table-import-execute"
      }
    ],
    "pathParameters": [
      {
        "name": "connectionRid",
        "description": "The Resource Identifier (RID) of a Connection (also known as a source).\n",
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
        "example": "ri.magritte..source.c078b71b-92f9-41b6-b0df-3760f411120b",
        "children": []
      },
      {
        "name": "tableImportRid",
        "description": "The Resource Identifier (RID) of a TableImport (also known as a batch sync).\n",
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
        "example": "ri.magritte..extract.27bb4f2b-63b8-44b8-a579-4e2bd65ba158",
        "children": []
      }
    ],
    "queryParameters": [],
    "request": null,
    "response": {
      "body": {
        "name": "BuildRid",
        "description": "The RID of a Build.",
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
        "example": "ri.foundry.main.build.a4386b7e-d546-49be-8a36-eefc355f5c58",
        "children": []
      },
      "example": "ri.foundry.main.build.a4386b7e-d546-49be-8a36-eefc355f5c58"
    },
    "errorResponses": [
      {
        "name": "ExecuteTableImportPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not execute the TableImport.",
        "parameters": [
          "tableImportRid",
          "connectionRid"
        ]
      },
      {
        "name": "TableImportNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given TableImport could not be found.",
        "parameters": [
          "tableImportRid",
          "connectionRid"
        ]
      }
    ]
  }
}
```
