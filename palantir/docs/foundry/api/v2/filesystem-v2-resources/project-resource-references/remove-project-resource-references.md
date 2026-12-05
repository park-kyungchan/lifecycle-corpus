---
title: "Remove Project Resource References"
source_url: "https://www.palantir.com/docs/foundry/api/v2/filesystem-v2-resources/project-resource-references/remove-project-resource-references/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Remove Project Resource References

`POST /api/v2/filesystem/projects/{projectRid}/references/remove`

Operation: `v2.removeProjectResourceReferences`

Remove references from the given project


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.removeProjectResourceReferences",
    "path": "/api/v2/filesystem/projects/{projectRid}/references/remove",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Remove references from the given project\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-write`.\n",
    "scopes": [
      {
        "name": "api:filesystem-write"
      }
    ],
    "pathParameters": [
      {
        "name": "projectRid",
        "description": "The unique resource identifier (RID) of a Project.",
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
        "example": "ri.compass.main.folder.01a79a9d-e293-48db-a585-9ffe221536e8",
        "children": []
      }
    ],
    "queryParameters": [],
    "request": {
      "body": {
        "name": "RemoveProjectResourceReferencesRequest",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": null,
        "children": [
          {
            "name": "resources",
            "description": "The resource identifiers to remove as references. These may be either filesystem or external resource identifiers.",
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "rid",
                "listItemType": {
                  "type": "stringType",
                  "stringType": {}
                }
              }
            },
            "required": false,
            "format": null,
            "example": "[\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\"]",
            "children": []
          }
        ]
      },
      "example": "{\"resources\":[\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\"]}"
    },
    "response": null,
    "errorResponses": [
      {
        "name": "InvalidResourceReference",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The resource reference is invalid. This can occur when the resource identifier is malformed,\nthe resource type does not match the reference type, or the resource cannot be added as a reference.\n",
        "parameters": [
          "resourceRid"
        ]
      },
      {
        "name": "InvalidProject",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The provided resource identifier does not refer to a valid project.",
        "parameters": [
          "projectRid"
        ]
      },
      {
        "name": "RemoveProjectResourceReferencesPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not remove the ProjectResourceReference.",
        "parameters": [
          "projectRid"
        ]
      },
      {
        "name": "ProjectNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Project could not be found.",
        "parameters": [
          "projectRid"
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
