---
title: "Remove Markings"
source_url: "https://www.palantir.com/docs/foundry/api/v2/filesystem-v2-resources/resources/remove-markings/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Remove Markings

`POST /api/v2/filesystem/resources/{resourceRid}/removeMarkings`

Operation: `v2.removeMarkings`

Removes Markings from a resource.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.removeMarkings",
    "path": "/api/v2/filesystem/resources/{resourceRid}/removeMarkings",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Removes Markings from a resource.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-write`.\n",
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
    "request": {
      "body": {
        "name": "RemoveMarkingsRequest",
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
            "name": "markingIds",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "MarkingId",
                "listItemType": {
                  "type": "stringType",
                  "stringType": {}
                }
              }
            },
            "required": false,
            "format": null,
            "example": "",
            "children": [
              {
                "name": "MarkingId",
                "description": "The ID of a security marking.",
                "generalDescription": null,
                "type": {
                  "type": "stringType",
                  "stringType": {}
                },
                "required": true,
                "format": null,
                "example": null,
                "children": []
              }
            ]
          }
        ]
      },
      "example": "{\"markingIds\":[\"18212f9a-0e63-4b79-96a0-aae04df23336\"]}"
    },
    "response": null,
    "errorResponses": [
      {
        "name": "OrganizationMarkingNotSupported",
        "errorCode": "INVALID_ARGUMENT",
        "description": "Adding an organization marking as a regular marking is not supported. Use the organization endpoints on a \nproject resource instead.\n",
        "parameters": [
          "markingIds"
        ]
      },
      {
        "name": "ForbiddenOperationOnHiddenResource",
        "errorCode": "INVALID_ARGUMENT",
        "description": "Performing this operation on a hidden resource is not supported.",
        "parameters": [
          "resourceRid"
        ]
      },
      {
        "name": "ForbiddenOperationOnAutosavedResource",
        "errorCode": "INVALID_ARGUMENT",
        "description": "Performing this operation on an autosaved resource is not supported.",
        "parameters": [
          "resourceRid"
        ]
      },
      {
        "name": "MarkingNotFound",
        "errorCode": "NOT_FOUND",
        "description": "A provided marking ID cannot be found.",
        "parameters": [
          "markingIds"
        ]
      },
      {
        "name": "RemoveMarkingsPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not removeMarkings the Resource.",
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
