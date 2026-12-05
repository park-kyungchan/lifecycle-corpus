---
title: "Delete Resource"
source_url: "https://www.palantir.com/docs/foundry/api/v2/filesystem-v2-resources/resources/delete-resource/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Delete Resource

`DELETE /api/v2/filesystem/resources/{resourceRid}`

Operation: `v2.deleteResource`

Move the given resource to the trash. Following this operation, the resource can be restored, using the
`restore` operation, or permanently deleted using the `permanentlyDelete` operation.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.deleteResource",
    "path": "/api/v2/filesystem/resources/{resourceRid}",
    "operationType": {
      "type": "delete",
      "delete": {}
    },
    "description": "Move the given resource to the trash. Following this operation, the resource can be restored, using the\n`restore` operation, or permanently deleted using the `permanentlyDelete` operation.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-write`.\n",
    "scopes": [
      {
        "name": "api:filesystem-write"
      }
    ],
    "pathParameters": [
      {
        "name": "resourceRid",
        "description": "The unique resource identifier (RID) of a resource.",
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
    "request": null,
    "response": null,
    "errorResponses": [
      {
        "name": "TrashingSpaceNotSupported",
        "errorCode": "INVALID_ARGUMENT",
        "description": "Spaces cannot be trashed.",
        "parameters": [
          "resourceRid"
        ]
      },
      {
        "name": "TrashingAutosavedResourcesNotSupported",
        "errorCode": "INVALID_ARGUMENT",
        "description": "Auto-saved resources cannot be trashed.",
        "parameters": [
          "resourceRid"
        ]
      },
      {
        "name": "TrashingHiddenResourcesNotSupported",
        "errorCode": "INVALID_ARGUMENT",
        "description": "Hidden resources cannot be trashed.",
        "parameters": [
          "resourceRid"
        ]
      },
      {
        "name": "DeleteResourcePermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not delete the Resource.",
        "parameters": [
          "resourceRid"
        ]
      },
      {
        "name": "ResourceNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Resource could not be found.",
        "parameters": [
          "resourceRid"
        ]
      }
    ]
  }
}
```
