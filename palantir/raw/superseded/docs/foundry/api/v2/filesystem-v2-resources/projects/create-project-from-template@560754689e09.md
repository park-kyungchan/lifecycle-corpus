---
title: "Create Project From Template"
source_url: "https://www.palantir.com/docs/foundry/api/v2/filesystem-v2-resources/projects/create-project-from-template/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Project From Template

`POST /api/v2/filesystem/projects/createFromTemplate`

Operation: `v2.createProjectFromTemplate`

Creates a project from a project template.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.createProjectFromTemplate",
    "path": "/api/v2/filesystem/projects/createFromTemplate",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Creates a project from a project template.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-write`.\n",
    "scopes": [
      {
        "name": "api:filesystem-write"
      }
    ],
    "pathParameters": [],
    "queryParameters": [],
    "request": {
      "body": {
        "name": "CreateProjectFromTemplateRequest",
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
            "name": "templateRid",
            "description": "The unique resource identifier (RID) of a project template.",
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
            "example": "ri.compass.main.template.c410f510-2937-420e-8ea3-8c9bcb3c1791",
            "children": []
          },
          {
            "name": "variableValues",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "ProjectTemplateVariableId",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "ProjectTemplateVariableValue",
                "mapValueType": {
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
                "name": "ProjectTemplateVariableId",
                "description": "An identifier for a variable used in a project template.",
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
                "name": "ProjectTemplateVariableValue",
                "description": "The value assigned to a variable used in a project template.",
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
            "name": "projectDescription",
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
          }
        ]
      },
      "example": "{\"variableValues\":{\"name\":\"my project name\"},\"organizationRids\":[\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\"],\"defaultRoles\":[\"8bf49052-dc37-4528-8bf0-b551cfb71268\"],\"templateRid\":\"ri.compass.main.template.c410f510-2937-420e-8ea3-8c9bcb3c1791\"}"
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
        "name": "ProjectTemplateNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The project template RID referenced cannot be found.",
        "parameters": [
          "projectTemplateRid"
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
        "name": "DefaultRolesNotInSpaceRoleSet",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The requested default roles are not in the role set of the space for the project template.",
        "parameters": []
      },
      {
        "name": "NotAuthorizedToApplyOrganization",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The user is not authorized to apply at least one of the organization markings required to create the project from template.",
        "parameters": [
          "organizationRids"
        ]
      },
      {
        "name": "InvalidOrganizationHierarchy",
        "errorCode": "INVALID_ARGUMENT",
        "description": "Organizations on a project must also exist on the parent space. This error is thrown if the configuration \nof a project's organizations (on creation or subsequently) results in the project being marked with either \nno organizations in a marked space, or with an organization that is not present on the parent space.\n",
        "parameters": [
          "organizationRids"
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
        "name": "CreateGroupPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The user is not authorized to create the group in the organization required to create the project from template.",
        "parameters": [
          "organizationsWithoutPermission"
        ]
      },
      {
        "name": "AddGroupToParentGroupPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The user is not authorized to add a a group to the parent group required to create the project from template.",
        "parameters": [
          "parentGroupsWithoutPermission"
        ]
      },
      {
        "name": "TemplateGroupNameConflict",
        "errorCode": "CONFLICT",
        "description": "Creating the project from template would attempt to create new groups with names conflicting either with other new groups, or existing groups.",
        "parameters": [
          "conflictingGroupNames"
        ]
      },
      {
        "name": "TemplateMarkingNameConflict",
        "errorCode": "CONFLICT",
        "description": "Creating the project from template would attempt to create new markings with names conflicting either with other new markings, or existing markings.",
        "parameters": [
          "conflictingMarkingNames"
        ]
      },
      {
        "name": "InvalidPrincipalIdsForGroupTemplate",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The template requested for project creation contains principal IDs that do not exist.",
        "parameters": [
          "invalidPrincipalIds"
        ]
      },
      {
        "name": "InvalidDescription",
        "errorCode": "INVALID_ARGUMENT",
        "description": "Either the user has not passed a value for a template with unset project description, or has passed a value for a template with fixed project description.",
        "parameters": []
      },
      {
        "name": "InvalidOrganizations",
        "errorCode": "INVALID_ARGUMENT",
        "description": "Either the user has not passed organizations for a template with suggested organizations, or has passed organization for a template with fixed organizations.",
        "parameters": []
      },
      {
        "name": "MissingVariableValue",
        "errorCode": "INVALID_ARGUMENT",
        "description": "A variable defined on the template requested for project creation does not have a value set in the request.",
        "parameters": [
          "templateVariableId"
        ]
      },
      {
        "name": "InvalidVariable",
        "errorCode": "INVALID_ARGUMENT",
        "description": "A variable referenced in the request to create project from template is not defined on the template.",
        "parameters": [
          "templateVariableId"
        ]
      },
      {
        "name": "InvalidVariableEnumOption",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The value passed in the request to create project from template for an enum type variable is not a valid option.",
        "parameters": [
          "variableId",
          "invalidOption",
          "validOptions"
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
        "name": "InvalidDefaultRoles",
        "errorCode": "INVALID_ARGUMENT",
        "description": "Either the user has not passed default roles for a template with suggested default roles, or has passed default roles for a template with fixed default roles.",
        "parameters": []
      },
      {
        "name": "CreateProjectFromTemplatePermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not createFromTemplate the Project.",
        "parameters": []
      },
      {
        "name": "ProjectNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Project could not be found.",
        "parameters": [
          "projectRid"
        ]
      }
    ]
  }
}
```
