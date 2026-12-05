---
title: "Remove Enrollment Role Assignments"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/enrollment-role-assignments/remove-enrollment-role-assignments/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Remove Enrollment Role Assignments

`POST /api/v2/admin/enrollments/{enrollmentRid}/roleAssignments/remove`

Operation: `v2.removeEnrollmentRoleAssignments`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Remove roles from principals for the given Enrollment. At most 100 role assignments can be removed in a single request.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.removeEnrollmentRoleAssignments",
    "path": "/api/v2/admin/enrollments/{enrollmentRid}/roleAssignments/remove",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nRemove roles from principals for the given Enrollment. At most 100 role assignments can be removed in a single request.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.\n",
    "scopes": [
      {
        "name": "api:admin-write"
      }
    ],
    "pathParameters": [
      {
        "name": "enrollmentRid",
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
        "example": "ri.control-panel.main.customer.466f812b-f974-4478-9d4f-90402cd3def6",
        "children": []
      }
    ],
    "queryParameters": [
      {
        "name": "preview",
        "description": "Enables the use of preview functionality.",
        "generalDescription": null,
        "type": {
          "type": "booleanType",
          "booleanType": {}
        },
        "required": false,
        "format": null,
        "example": "true",
        "children": []
      }
    ],
    "request": {
      "body": {
        "name": "RemoveEnrollmentRoleAssignmentsRequest",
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
        "name": "EnrollmentRoleNotFound",
        "errorCode": "NOT_FOUND",
        "description": "One of the provided role IDs was not found.",
        "parameters": []
      },
      {
        "name": "RemoveEnrollmentRoleAssignmentsPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not remove the EnrollmentRoleAssignment.",
        "parameters": [
          "enrollmentRid"
        ]
      },
      {
        "name": "EnrollmentNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Enrollment could not be found.",
        "parameters": [
          "enrollmentRid"
        ]
      }
    ]
  }
}
```
