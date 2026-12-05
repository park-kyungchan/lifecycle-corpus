---
title: "List Users"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/users/list-users/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Users

`GET /api/v2/admin/users`

Operation: `v2.listUsers`

Lists all Users.

This is a paged endpoint. Each page may be smaller or larger than the requested page size. However, it is guaranteed that if there are more results available, the `nextPageToken` field will be populated. To get the next page, make the same request again, but set the value of the `pageToken` query parameter to be value of the `nextPageToken` value of the previous response. If there is no `nextPageToken` field in the response, you are on the last page.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listUsers",
    "path": "/api/v2/admin/users",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Lists all Users.\n\nThis is a paged endpoint. Each page may be smaller or larger than the requested page size. However, it is guaranteed that if there are more results available, the `nextPageToken` field will be populated. To get the next page, make the same request again, but set the value of the `pageToken` query parameter to be value of the `nextPageToken` value of the previous response. If there is no `nextPageToken` field in the response, you are on the last page.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.\n",
    "scopes": [
      {
        "name": "api:admin-read"
      }
    ],
    "pathParameters": [],
    "queryParameters": [
      {
        "name": "include",
        "description": "Present status of user.",
        "generalDescription": null,
        "type": {
          "type": "enumType",
          "enumType": {
            "items": [
              "ACTIVE",
              "DELETED"
            ]
          }
        },
        "required": false,
        "format": null,
        "example": "ACTIVE",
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
        "name": "ListUsersResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"givenName\":\"John\",\"familyName\":\"Smith\",\"organization\":\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\",\"realm\":\"palantir-internal-realm\",\"attributes\":{\"multipass:givenName\":[\"John\"],\"multipass:familyName\":[\"Smith\"],\"multipass:email:primary\":[\"jsmith@example.com\"],\"multipass:realm\":[\"eab0a251-ca1a-4a84-a482-200edfb8026f\"],\"multipass:organization-rid\":[\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\"],\"department\":[\"Finance\"],\"jobTitle\":[\"Accountant\"]},\"id\":\"0d1fe74e-2b70-4a93-9b1a-80070637788b\",\"email\":\"jsmith@example.com\",\"username\":\"jsmith\",\"status\":\"ACTIVE\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "User",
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
                "name": "User",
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
                    "name": "id",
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
                  },
                  {
                    "name": "username",
                    "description": "The Foundry username of the User. This is unique within the realm.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "jsmith",
                    "children": []
                  },
                  {
                    "name": "givenName",
                    "description": "The given name of the User.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "John",
                    "children": []
                  },
                  {
                    "name": "familyName",
                    "description": "The family name (last name) of the User.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "Smith",
                    "children": []
                  },
                  {
                    "name": "email",
                    "description": "The email at which to contact a User. Multiple users may have the same email address.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "jsmith@example.com",
                    "children": []
                  },
                  {
                    "name": "realm",
                    "description": "Identifies which Realm a User or Group is a member of.\nThe `palantir-internal-realm` is used for Users or Groups that are created in Foundry by administrators and not associated with any SSO provider.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "palantir-internal-realm",
                    "children": []
                  },
                  {
                    "name": "organization",
                    "description": "The RID of the user's primary Organization. This will be blank for third-party application service users.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": {
                      "type": "stringFormat",
                      "stringFormat": {}
                    },
                    "example": "ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa",
                    "children": []
                  },
                  {
                    "name": "status",
                    "description": "The current status of the user.",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "ACTIVE",
                          "DELETED"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "ACTIVE",
                    "children": []
                  },
                  {
                    "name": "attributes",
                    "description": "A map of the User's attributes. Attributes prefixed with \"multipass:\" are reserved for internal use by\nFoundry and are subject to change. Additional attributes may be configured by Foundry administrators in \nControl Panel and populated by the User's SSO provider upon login.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "mapType",
                      "mapType": {
                        "mapKeyAlias": "AttributeName",
                        "mapKeyType": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "mapValueAlias": "AttributeValues",
                        "mapValueType": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "AttributeValue",
                            "listItemType": {
                              "type": "stringType",
                              "stringType": {}
                            }
                          }
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "{\"multipass:givenName\":[\"John\"],\"multipass:familyName\":[\"Smith\"],\"multipass:email:primary\":[\"jsmith@example.com\"],\"multipass:realm\":[\"eab0a251-ca1a-4a84-a482-200edfb8026f\"],\"multipass:organization-rid\":[\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\"],\"department\":[\"Finance\"],\"jobTitle\":[\"Accountant\"]}",
                    "children": [
                      {
                        "name": "AttributeName",
                        "description": null,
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
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "AttributeValues",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "AttributeValue",
                            "listItemType": {
                              "type": "stringType",
                              "stringType": {}
                            }
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "AttributeValue",
                            "description": null,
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
      "example": "{\"data\":[{\"givenName\":\"John\",\"familyName\":\"Smith\",\"organization\":\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\",\"realm\":\"palantir-internal-realm\",\"attributes\":{\"multipass:givenName\":[\"John\"],\"multipass:familyName\":[\"Smith\"],\"multipass:email:primary\":[\"jsmith@example.com\"],\"multipass:realm\":[\"eab0a251-ca1a-4a84-a482-200edfb8026f\"],\"multipass:organization-rid\":[\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\"],\"department\":[\"Finance\"],\"jobTitle\":[\"Accountant\"]},\"id\":\"0d1fe74e-2b70-4a93-9b1a-80070637788b\",\"email\":\"jsmith@example.com\",\"username\":\"jsmith\",\"status\":\"ACTIVE\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}"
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
      }
    ]
  }
}
```
