---
title: "List Enrollment Role Assignments"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/enrollment-role-assignments/list-enrollment-role-assignments/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Enrollment Role Assignments

`GET /api/v2/admin/enrollments/{enrollmentRid}/roleAssignments`

Operation: `v2.listEnrollmentRoleAssignments`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

List all principals who are assigned a role for the given Enrollment.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listEnrollmentRoleAssignments",
    "path": "/api/v2/admin/enrollments/{enrollmentRid}/roleAssignments",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nList all principals who are assigned a role for the given Enrollment.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.\n",
    "scopes": [
      {
        "name": "api:admin-read"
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
    "request": null,
    "response": {
      "body": {
        "name": "ListEnrollmentRoleAssignmentsResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"roleId\":\"8bf49052-dc37-4528-8bf0-b551cfb71268\",\"principalId\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"principalType\":\"USER\"}]}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "EnrollmentRoleAssignment",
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
                "name": "EnrollmentRoleAssignment",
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
      "example": "{\"data\":[{\"roleId\":\"8bf49052-dc37-4528-8bf0-b551cfb71268\",\"principalId\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"principalType\":\"USER\"}]}"
    },
    "errorResponses": [
      {
        "name": "ListEnrollmentRoleAssignmentsPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The provided token does not have permission to list assigned roles for this enrollment.",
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
