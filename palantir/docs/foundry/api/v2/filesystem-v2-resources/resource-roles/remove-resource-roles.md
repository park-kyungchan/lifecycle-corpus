---
title: "Remove Resource Roles"
source_url: "https://www.palantir.com/docs/foundry/api/v2/filesystem-v2-resources/resource-roles/remove-resource-roles/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Remove Resource Roles

`POST /api/v2/filesystem/resources/{resourceRid}/roles/remove`

Operation: `v2.removeResourceRoles`

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.removeResourceRoles",
    "path": "/api/v2/filesystem/resources/{resourceRid}/roles/remove",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-write`.\n",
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
        "name": "RemoveResourceRolesRequest",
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
            "name": "roles",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "ResourceRoleIdentifier",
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
                "name": "ResourceRoleIdentifier",
                "description": "A role grant on a resource for add/remove operations that doesn't require specifying the principal type.",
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
                    "name": "resourceRolePrincipal",
                    "description": "A principal for resource role operations that doesn't require specifying the principal type.",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "principalIdOnly": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "everyone": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"type\":\"principalIdOnly\",\"principalId\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\"}",
                    "children": [
                      {
                        "name": "principalIdOnly",
                        "description": "Represents a principal with just an ID, without the type.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": [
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
                          }
                        ]
                      },
                      {
                        "name": "everyone",
                        "description": "A principal representing all users of the platform.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      }
                    ]
                  },
                  {
                    "name": "roleId",
                    "description": "The unique ID for a Role. Roles are sets of permissions that grant different levels of access to resources.\nThe default roles in Foundry are: Owner, Editor, Viewer, and Discoverer. See more about \n[roles](/docs/foundry/security/projects-and-roles#roles) in the user documentation.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "8bf49052-dc37-4528-8bf0-b551cfb71268",
                    "children": []
                  }
                ]
              }
            ]
          }
        ]
      },
      "example": "{\"roles\":[{\"resourceRolePrincipal\":{\"type\":\"principalIdOnly\",\"principalId\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\"},\"roleId\":\"8bf49052-dc37-4528-8bf0-b551cfb71268\"}]}"
    },
    "response": null,
    "errorResponses": [
      {
        "name": "InvalidRoleIds",
        "errorCode": "INVALID_ARGUMENT",
        "description": "A roleId referenced in either default roles or role grants does not exist in the project role set for the space.",
        "parameters": [
          "requestedRoleIds"
        ]
      },
      {
        "name": "PrincipalNotFound",
        "errorCode": "NOT_FOUND",
        "description": "A principal (User or Group) with the given PrincipalId could not be found",
        "parameters": [
          "principalId"
        ]
      },
      {
        "name": "RemoveResourceRolesPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not remove the ResourceRole.",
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
