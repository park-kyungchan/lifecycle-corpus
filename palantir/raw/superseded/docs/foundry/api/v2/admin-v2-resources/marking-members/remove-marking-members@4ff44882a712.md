---
title: "Remove Marking Members"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/marking-members/remove-marking-members/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Remove Marking Members

`POST /api/v2/admin/markings/{markingId}/markingMembers/remove`

Operation: `v2.removeMarkingMembers`

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.removeMarkingMembers",
    "path": "/api/v2/admin/markings/{markingId}/markingMembers/remove",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.\n",
    "scopes": [
      {
        "name": "api:admin-write"
      }
    ],
    "pathParameters": [
      {
        "name": "markingId",
        "description": "The ID of a security marking.",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "18212f9a-0e63-4b79-96a0-aae04df23336",
        "children": []
      }
    ],
    "queryParameters": [],
    "request": {
      "body": {
        "name": "RemoveMarkingMembersRequest",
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
            "name": "principalIds",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "PrincipalId",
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
                "name": "PrincipalId",
                "description": "The ID of a Foundry Group or User.",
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
      "example": "{\"principalIds\":[\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\"]}"
    },
    "response": null,
    "errorResponses": [
      {
        "name": "PrincipalNotFound",
        "errorCode": "NOT_FOUND",
        "description": "A principal (User or Group) with the given PrincipalId could not be found",
        "parameters": [
          "principalId"
        ]
      },
      {
        "name": "GetMarkingPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The provided token does not have permission to view the marking.",
        "parameters": [
          "markingId"
        ]
      },
      {
        "name": "RemoveMarkingMembersPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not remove the MarkingMember.",
        "parameters": [
          "markingId"
        ]
      },
      {
        "name": "MarkingNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Marking could not be found.",
        "parameters": [
          "markingId"
        ]
      }
    ]
  }
}
```
