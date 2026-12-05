---
title: "List Group Members"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/group-members/list-group-members/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Group Members

`GET /api/v2/admin/groups/{groupId}/groupMembers`

Operation: `v2.listGroupMembers`

Lists all members (which can be a User or a Group) of a given Group.

This is a paged endpoint. Each page may be smaller or larger than the requested page size. However, 
it is guaranteed that if there are more results available, the `nextPageToken` field will be populated. 
To get the next page, make the same request again, but set the value of the `pageToken` query parameter 
to be value of the `nextPageToken` value of the previous response. If there is no `nextPageToken` field 
in the response, you are on the last page.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listGroupMembers",
    "path": "/api/v2/admin/groups/{groupId}/groupMembers",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Lists all members (which can be a User or a Group) of a given Group.\n\nThis is a paged endpoint. Each page may be smaller or larger than the requested page size. However, \nit is guaranteed that if there are more results available, the `nextPageToken` field will be populated. \nTo get the next page, make the same request again, but set the value of the `pageToken` query parameter \nto be value of the `nextPageToken` value of the previous response. If there is no `nextPageToken` field \nin the response, you are on the last page.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.\n",
    "scopes": [
      {
        "name": "api:admin-read"
      }
    ],
    "pathParameters": [
      {
        "name": "groupId",
        "description": "A Foundry Group ID.",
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
        "example": "0d1fe74e-2b70-4a93-9b1a-80070637788b",
        "children": []
      }
    ],
    "queryParameters": [
      {
        "name": "transitive",
        "description": "When true, includes the transitive members of groups contained within this group. For example, say the\nGroup has member Group A, and Group A has member User B. If `transitive=false` only Group A will\nbe returned, but if `transitive=true` then Group A and User B will be returned. This\nwill recursively resolve Groups through all layers of nesting.\n\nIf `transitive` is true, `includeExpirations` cannot also be set to true.\n\nDefaults to false.\n",
        "generalDescription": null,
        "type": {
          "type": "booleanType",
          "booleanType": {}
        },
        "required": false,
        "format": null,
        "example": "",
        "children": []
      },
      {
        "name": "includeExpirations",
        "description": "When true, includes the expiration time of any temporary members of this group. `includeExpirations` \ncannot be set to true if `transitive` is also set to true.\n\nDefaults to false.\n",
        "generalDescription": null,
        "type": {
          "type": "booleanType",
          "booleanType": {}
        },
        "required": false,
        "format": null,
        "example": "",
        "children": []
      },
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
        "name": "ListGroupMembersResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"principalId\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"expiration\":\"2026-01-31T00:00:00.000Z\",\"principalType\":\"USER\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "GroupMember",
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
                "name": "GroupMember",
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
                    "name": "expiration",
                    "description": "The time at which this member's membership in the group will expire. This field will always be\nempty unless the `includeExpirations` query parameter is set to true in the list operation.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": {
                      "type": "dateTimeFormat",
                      "dateTimeFormat": {}
                    },
                    "example": "2026-01-31T00:00:00.000Z",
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
      "example": "{\"data\":[{\"principalId\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"expiration\":\"2026-01-31T00:00:00.000Z\",\"principalType\":\"USER\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}"
    },
    "errorResponses": [
      {
        "name": "InvalidPageSize",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The provided page size was zero or negative. Page sizes must be greater than zero.",
        "parameters": [
          "pageSize"
        ]
      },
      {
        "name": "ExpirationForTransitiveGroupMembersNotSupported",
        "errorCode": "INVALID_ARGUMENT",
        "description": "You cannot pass includeExpirations if transitive is true.",
        "parameters": []
      },
      {
        "name": "ListGroupMembersPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The provided token does not have permission to view the members of the given group.",
        "parameters": [
          "groupId"
        ]
      },
      {
        "name": "GroupNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Group could not be found.",
        "parameters": [
          "groupId"
        ]
      }
    ]
  }
}
```
