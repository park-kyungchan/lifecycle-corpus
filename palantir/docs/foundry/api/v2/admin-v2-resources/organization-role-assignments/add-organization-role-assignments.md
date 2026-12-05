---
title: "Add Organization Role Assignments"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/organization-role-assignments/add-organization-role-assignments/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Add Organization Role Assignments

`POST /api/v2/admin/organizations/{organizationRid}/roleAssignments/add`

Operation: `v2.addOrganizationRoleAssignments`

Assign roles to principals for the given Organization. At most 100 role assignments can be added in a single request.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.addOrganizationRoleAssignments",
    "path": "/api/v2/admin/organizations/{organizationRid}/roleAssignments/add",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Assign roles to principals for the given Organization. At most 100 role assignments can be added in a single request.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.\n",
    "scopes": [
      {
        "name": "api:admin-write"
      }
    ],
    "pathParameters": [
      {
        "name": "organizationRid",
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
        "example": "ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa",
        "children": []
      }
    ],
    "queryParameters": [],
    "request": {
      "body": {
        "name": "AddOrganizationRoleAssignmentsRequest",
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
            "name": "roleAssignments",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "RoleAssignmentUpdate",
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
                "name": "RoleAssignmentUpdate",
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
                  }
                ]
              }
            ]
          }
        ]
      },
      "example": "{\"roleAssignments\":[{\"roleId\":\"8bf49052-dc37-4528-8bf0-b551cfb71268\",\"principalId\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\"}]}"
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
        "name": "AddOrganizationRoleAssignmentsPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not add the OrganizationRoleAssignment.",
        "parameters": [
          "organizationRid"
        ]
      },
      {
        "name": "OrganizationNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Organization could not be found.",
        "parameters": [
          "organizationRid"
        ]
      }
    ]
  }
}
```
