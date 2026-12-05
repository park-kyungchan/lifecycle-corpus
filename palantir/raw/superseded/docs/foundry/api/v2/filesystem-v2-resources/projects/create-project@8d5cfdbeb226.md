---
title: "Create Project"
source_url: "https://www.palantir.com/docs/foundry/api/v2/filesystem-v2-resources/projects/create-project/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Project

`POST /api/v2/filesystem/projects/create`

Operation: `v2.createProject`

Creates a new Project.

Note that third-party applications using this endpoint via OAuth2 cannot be associated with an
Ontology SDK as this will reduce the scope of operations to only those within specified projects.
When creating the application, select "No, I won't use an Ontology SDK" on the Resources page.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.createProject",
    "path": "/api/v2/filesystem/projects/create",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Creates a new Project.\n\nNote that third-party applications using this endpoint via OAuth2 cannot be associated with an\nOntology SDK as this will reduce the scope of operations to only those within specified projects.\nWhen creating the application, select \"No, I won't use an Ontology SDK\" on the Resources page.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-write`.\n",
    "scopes": [
      {
        "name": "api:filesystem-write"
      }
    ],
    "pathParameters": [],
    "queryParameters": [],
    "request": {
      "body": {
        "name": "CreateProjectRequest",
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
            "name": "displayName",
            "description": "The display name of the resource",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "",
            "children": []
          },
          {
            "name": "description",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": null,
            "example": "",
            "children": []
          },
          {
            "name": "spaceRid",
            "description": "The unique resource identifier (RID) of a Space.",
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
            "example": "ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791",
            "children": []
          },
          {
            "name": "roleGrants",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "RoleId",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "array",
                "mapValueType": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "PrincipalWithId",
                    "listItemType": {
                      "type": "objectType",
                      "objectType": {}
                    }
                  }
                }
              }
            },
            "required": false,
            "format": null,
            "example": "",
            "children": [
              {
                "name": "RoleId",
                "description": "The unique ID for a Role. Roles are sets of permissions that grant different levels of access to resources.\nThe default roles in Foundry are: Owner, Editor, Viewer, and Discoverer. See more about \n[roles](/docs/foundry/security/projects-and-roles#roles) in the user documentation.\n",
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
                "name": "array",
                "description": null,
                "generalDescription": null,
                "type": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "PrincipalWithId",
                    "listItemType": {
                      "type": "objectType",
                      "objectType": {}
                    }
                  }
                },
                "required": true,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "PrincipalWithId",
                    "description": "Represents a user principal or group principal with an ID.",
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
                      }
                    ]
                  }
                ]
              }
            ]
          },
          {
            "name": "defaultRoles",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "RoleId",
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
                "name": "RoleId",
                "description": "The unique ID for a Role. Roles are sets of permissions that grant different levels of access to resources.\nThe default roles in Foundry are: Owner, Editor, Viewer, and Discoverer. See more about \n[roles](/docs/foundry/security/projects-and-roles#roles) in the user documentation.\n",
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
          },
          {
            "name": "organizationRids",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "OrganizationRid",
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
                "name": "OrganizationRid",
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
          },
          {
            "name": "resourceLevelRoleGrantsAllowed",
            "description": "Whether role grants should be allowed on individual resources within the Project.\nWhen not specified, defaults to true.\n",
            "generalDescription": null,
            "type": {
              "type": "booleanType",
              "booleanType": {}
            },
            "required": false,
            "format": null,
            "example": "",
            "children": []
          }
        ]
      },
      "example": "{\"organizationRids\":[\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\"],\"displayName\":\"My Important Project\",\"defaultRoles\":[\"8bf49052-dc37-4528-8bf0-b551cfb71268\"],\"description\":\"project description\",\"roleGrants\":{\"8bf49052-dc37-4528-8bf0-b551cfb71268\":[{\"principalId\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"principalType\":\"GROUP\"}]},\"spaceRid\":\"ri.compass.main.folder.a86ad5f5-3db5-48e4-9fdd-00aa3e5731ca\"}"
    },
    "response": {
      "body": {
        "name": "Project",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"path\":\"/Empyrean Airlines/My Important Project\",\"updatedTime\":\"2024-09-25T17:29:35.974Z\",\"updatedBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"displayName\":\"My Important Project\",\"documentation\":\"project documentation\",\"resourceLevelRoleGrantsAllowed\":true,\"description\":\"project description\",\"createdTime\":\"2024-09-25T17:29:35.974Z\",\"rid\":\"ri.compass.main.folder.01a79a9d-e293-48db-a585-9ffe221536e8\",\"spaceRid\":\"ri.compass.main.folder.a86ad5f5-3db5-48e4-9fdd-00aa3e5731ca\",\"trashStatus\":\"NOT_TRASHED\"}",
        "children": [
          {
            "name": "rid",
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
          },
          {
            "name": "displayName",
            "description": "The display name of the Project. Must be unique and cannot contain a /",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "My Important Project",
            "children": []
          },
          {
            "name": "description",
            "description": "The description associated with the Project.",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": null,
            "example": "project description",
            "children": []
          },
          {
            "name": "documentation",
            "description": "The documentation associated with the Project.",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": null,
            "example": "project documentation",
            "children": []
          },
          {
            "name": "path",
            "description": "The full path to the resource, including the resource name itself",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "/Empyrean Airlines/My Important Project",
            "children": []
          },
          {
            "name": "createdBy",
            "description": "The Foundry user who created this resource",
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
            "name": "updatedBy",
            "description": "The Foundry user who last updated this resource",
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
            "name": "createdTime",
            "description": "The time at which the resource was created.\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": {
              "type": "dateTimeFormat",
              "dateTimeFormat": {}
            },
            "example": "2024-09-25T17:29:35.974Z",
            "children": []
          },
          {
            "name": "updatedTime",
            "description": "The time at which the resource was most recently updated.\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": {
              "type": "dateTimeFormat",
              "dateTimeFormat": {}
            },
            "example": "2024-09-25T17:29:35.974Z",
            "children": []
          },
          {
            "name": "trashStatus",
            "description": "The trash status of the Project.",
            "generalDescription": null,
            "type": {
              "type": "enumType",
              "enumType": {
                "items": [
                  "DIRECTLY_TRASHED",
                  "ANCESTOR_TRASHED",
                  "NOT_TRASHED"
                ]
              }
            },
            "required": true,
            "format": null,
            "example": "NOT_TRASHED",
            "children": []
          },
          {
            "name": "spaceRid",
            "description": "The Space Resource Identifier (RID) that the Project lives in.",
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
            "example": "ri.compass.main.folder.a86ad5f5-3db5-48e4-9fdd-00aa3e5731ca",
            "children": []
          },
          {
            "name": "resourceLevelRoleGrantsAllowed",
            "description": "Whether role grants are allowed on individual resources within the Project.",
            "generalDescription": null,
            "type": {
              "type": "booleanType",
              "booleanType": {}
            },
            "required": true,
            "format": null,
            "example": "true",
            "children": []
          }
        ]
      },
      "example": "{\"path\":\"/Empyrean Airlines/My Important Project\",\"updatedTime\":\"2024-09-25T17:29:35.974Z\",\"updatedBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"displayName\":\"My Important Project\",\"documentation\":\"project documentation\",\"resourceLevelRoleGrantsAllowed\":true,\"description\":\"project description\",\"createdTime\":\"2024-09-25T17:29:35.974Z\",\"rid\":\"ri.compass.main.folder.01a79a9d-e293-48db-a585-9ffe221536e8\",\"spaceRid\":\"ri.compass.main.folder.a86ad5f5-3db5-48e4-9fdd-00aa3e5731ca\",\"trashStatus\":\"NOT_TRASHED\"}"
    },
    "errorResponses": [
      {
        "name": "ProjectCreationNotSupported",
        "errorCode": "INVALID_ARGUMENT",
        "description": "Project creation is not supported in the current user's space.",
        "parameters": [
          "spaceRid"
        ]
      },
      {
        "name": "ProjectNameAlreadyExists",
        "errorCode": "CONFLICT",
        "description": "The requested display name for the created project is already being used in the space.\n",
        "parameters": [
          "displayName",
          "spaceRid"
        ]
      },
      {
        "name": "InvalidDisplayName",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The display name of a resource should not be exactly `.` or `..`, contain a forward slash `/` and must be\nless than or equal to 700 characters.\n",
        "parameters": [
          "displayName"
        ]
      },
      {
        "name": "OrganizationsNotFound",
        "errorCode": "NOT_FOUND",
        "description": "At least one organization RID could not be found.",
        "parameters": [
          "organizationRids"
        ]
      },
      {
        "name": "InvalidRoleIds",
        "errorCode": "INVALID_ARGUMENT",
        "description": "A roleId referenced in either default roles or role grants does not exist in the project role set for the space.",
        "parameters": [
          "requestedRoleIds"
        ]
      },
      {
        "name": "CreateProjectNoOwnerLikeRoleGrant",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The create project request would create a project with no principal being granted an owner-like role. As a result, there would be no user with administrative privileges over the project. A role is defined to be owner-like if it has the `compass:edit-project` operation. In the common case of the default role-set, this is just the `compass:manage` role.",
        "parameters": [
          "grantedRoleIds",
          "roleSetOwnerLikeRoleIds"
        ]
      },
      {
        "name": "OrganizationMarkingNotOnSpace",
        "errorCode": "INVALID_ARGUMENT",
        "description": "At least one of the organization markings associated with a passed organization is not applied on the requested space.",
        "parameters": [
          "spaceRid",
          "organizationRids"
        ]
      },
      {
        "name": "CreateProjectPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not create the Project.",
        "parameters": []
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
        "name": "SpaceNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Space could not be found.",
        "parameters": [
          "spaceRid"
        ]
      }
    ]
  }
}
```
