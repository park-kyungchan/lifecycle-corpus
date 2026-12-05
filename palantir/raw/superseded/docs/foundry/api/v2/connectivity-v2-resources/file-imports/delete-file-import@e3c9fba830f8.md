---
title: "Delete File Import"
source_url: "https://www.palantir.com/docs/foundry/api/v2/connectivity-v2-resources/file-imports/delete-file-import/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Delete File Import

`DELETE /api/v2/connectivity/connections/{connectionRid}/fileImports/{fileImportRid}`

Operation: `v2.deleteFileImport`

Delete the FileImport with the specified RID.
Deleting the file import does not delete the destination dataset but the dataset will no longer
be updated by this import.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-file-import-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.deleteFileImport",
    "path": "/api/v2/connectivity/connections/{connectionRid}/fileImports/{fileImportRid}",
    "operationType": {
      "type": "delete",
      "delete": {}
    },
    "description": "Delete the FileImport with the specified RID.\nDeleting the file import does not delete the destination dataset but the dataset will no longer\nbe updated by this import.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-file-import-write`.\n",
    "scopes": [
      {
        "name": "api:connectivity-file-import-write"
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
        "name": "fileImportRid",
        "description": "The Resource Identifier (RID) of a FileImport (also known as a batch sync).\n",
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
        "name": "DeleteFileImportPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not delete the FileImport.",
        "parameters": [
          "fileImportRid",
          "connectionRid"
        ]
      },
      {
        "name": "FileImportNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given FileImport could not be found.",
        "parameters": [
          "fileImportRid",
          "connectionRid"
        ]
      }
    ]
  }
}
```
