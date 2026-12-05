---
title: "List Group Memberships"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/group-memberships/list-group-memberships/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Group Memberships

`GET /api/v2/admin/users/{userId}/groupMemberships`

Operation: `v2.listGroupMemberships`

Lists all Groups a given User is a member of.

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
    "operationId": "v2.listGroupMemberships",
    "path": "/api/v2/admin/users/{userId}/groupMemberships",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Lists all Groups a given User is a member of.\n\nThis is a paged endpoint. Each page may be smaller or larger than the requested page size. However, \nit is guaranteed that if there are more results available, the `nextPageToken` field will be populated. \nTo get the next page, make the same request again, but set the value of the `pageToken` query parameter \nto be value of the `nextPageToken` value of the previous response. If there is no `nextPageToken` field \nin the response, you are on the last page.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.\n",
    "scopes": [
      {
        "name": "api:admin-read"
      }
    ],
    "pathParameters": [
      {
        "name": "userId",
        "description": "A Foundry User ID.\n",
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
        "example": "dd05feb8-662a-445d-8f4c-ce92d46bedeb",
        "children": []
      }
    ],
    "queryParameters": [
      {
        "name": "transitive",
        "description": "When true, includes the transitive memberships of the Groups the User is a member of. For example, say the\nUser is a member of Group A, and Group A is a member of Group B. If `transitive=false` only Group A will\nbe returned, but if `transitive=true` then Groups A and B will be returned. This\nwill recursively resolve Groups through all layers of nesting.\n\nDefaults to false.\n",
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
        "name": "ListGroupMembershipsResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"groupId\":\"0d1fe74e-2b70-4a93-9b1a-80070637788b\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "GroupMembership",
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
                "name": "GroupMembership",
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
      "example": "{\"data\":[{\"groupId\":\"0d1fe74e-2b70-4a93-9b1a-80070637788b\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}"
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
        "name": "UserDeleted",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The user is deleted.",
        "parameters": [
          "principalId"
        ]
      },
      {
        "name": "UserNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given User could not be found.",
        "parameters": [
          "userId"
        ]
      }
    ]
  }
}
```
