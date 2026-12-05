---
title: "Delete Table Import"
source_url: "https://www.palantir.com/docs/foundry/api/v2/connectivity-v2-resources/table-imports/delete-table-import/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Delete Table Import

`DELETE /api/v2/connectivity/connections/{connectionRid}/tableImports/{tableImportRid}`

Operation: `v2.deleteTableImport`

Delete the TableImport with the specified RID.
Deleting the table import does not delete the destination dataset but the dataset will no longer
be updated by this import.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-table-import-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.deleteTableImport",
    "path": "/api/v2/connectivity/connections/{connectionRid}/tableImports/{tableImportRid}",
    "operationType": {
      "type": "delete",
      "delete": {}
    },
    "description": "Delete the TableImport with the specified RID.\nDeleting the table import does not delete the destination dataset but the dataset will no longer\nbe updated by this import.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-table-import-write`.\n",
    "scopes": [
      {
        "name": "api:connectivity-table-import-write"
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
    "response": null,
    "errorResponses": [
      {
        "name": "DeleteTableImportPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not delete the TableImport.",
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
