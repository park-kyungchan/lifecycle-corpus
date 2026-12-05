---
title: "List Marking Role Assignments"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/marking-role-assignments/list-marking-role-assignments/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Marking Role Assignments

`GET /api/v2/admin/markings/{markingId}/roleAssignments`

Operation: `v2.listMarkingRoleAssignments`

List all principals who are assigned a role for the given Marking. Ignores the `pageSize` parameter.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listMarkingRoleAssignments",
    "path": "/api/v2/admin/markings/{markingId}/roleAssignments",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "List all principals who are assigned a role for the given Marking. Ignores the `pageSize` parameter.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.\n",
    "scopes": [
      {
        "name": "api:admin-read"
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
    "queryParameters": [
      {
        "name": "pageSize",
        "description": "The page size to use for the endpoint.",
        "generalDescription": null,
        "type": {
          "type": "integerType",
          "integerType": {}
        },
        "required": false,
        "format": null,
        "example": "",
        "children": []
      },
      {
        "name": "pageToken",
        "description": "The page token indicates where to start paging. This should be omitted from the first page's request.\nTo fetch the next page, clients should take the value from the `nextPageToken` field of the previous response\nand use it to populate the `pageToken` field of the next request.",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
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
        "name": "ListMarkingRoleAssignmentsResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"role\":\"ADMINISTER\",\"principalId\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"principalType\":\"USER\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "MarkingRoleAssignment",
                "listItemType": {
                  "type": "objectType",
                  "objectType": {}
                }
              }
            },
            "required": false,
            "format": null,
            "example": "",
            "children": [
              {
                "name": "MarkingRoleAssignment",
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
                    "name": "principalType",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "USER",
                          "GROUP"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "USER",
                    "children": []
                  },
                  {
                    "name": "principalId",
                    "description": "The ID of a Foundry Group or User.",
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
                    "example": "f05f8da4-b84c-4fca-9c77-8af0b13d11de",
                    "children": []
                  },
                  {
                    "name": "role",
                    "description": "Represents the operations that a user can perform with regards to a Marking.\n  * ADMINISTER: The user can add and remove members from the Marking, update Marking Role Assignments, and change Marking metadata.\n  * DECLASSIFY: The user can remove the Marking from resources in the platform and stop the propagation of the Marking during a transform.\n  * USE: The user can apply the marking to resources in the platform.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "ADMINISTER",
                          "DECLASSIFY",
                          "USE"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "ADMINISTER",
                    "children": []
                  }
                ]
              }
            ]
          },
          {
            "name": "nextPageToken",
            "description": "The page token indicates where to start paging. This should be omitted from the first page's request.\nTo fetch the next page, clients should take the value from the `nextPageToken` field of the previous response\nand use it to populate the `pageToken` field of the next request.\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": null,
            "example": "",
            "children": []
          }
        ]
      },
      "example": "{\"data\":[{\"role\":\"ADMINISTER\",\"principalId\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"principalType\":\"USER\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}"
    },
    "errorResponses": [
      {
        "name": "ListMarkingRoleAssignmentsPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The provided token does not have permission to list assigned roles for this marking.",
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
