---
title: "Permanently Delete Resource"
source_url: "https://www.palantir.com/docs/foundry/api/v2/filesystem-v2-resources/resources/permanently-delete-resource/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Permanently Delete Resource

`POST /api/v2/filesystem/resources/{resourceRid}/permanentlyDelete`

Operation: `v2.permanentlyDeleteResource`

Permanently delete the given resource from the trash. If the resource is not directly trashed, a
`ResourceNotTrashed` error will be thrown.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.permanentlyDeleteResource",
    "path": "/api/v2/filesystem/resources/{resourceRid}/permanentlyDelete",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Permanently delete the given resource from the trash. If the resource is not directly trashed, a\n`ResourceNotTrashed` error will be thrown.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-write`.\n",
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
        "name": "ResourceNotTrashed",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The resource should be directly trashed before being permanently deleted.\n",
        "parameters": [
          "resourceRid"
        ]
      },
      {
        "name": "PermanentlyDeleteResourcePermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not permanentlyDelete the Resource.",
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
