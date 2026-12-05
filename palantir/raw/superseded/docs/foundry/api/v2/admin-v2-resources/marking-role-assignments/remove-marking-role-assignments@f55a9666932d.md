---
title: "Remove Marking Role Assignments"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/marking-role-assignments/remove-marking-role-assignments/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Remove Marking Role Assignments

`POST /api/v2/admin/markings/{markingId}/roleAssignments/remove`

Operation: `v2.removeMarkingRoleAssignments`

Removes role assignments for the given Marking. For Organization markings, only the USE and DECLASSIFY
roles are supported; the ADMINISTER role must be managed via the Organization Role Assignment endpoints.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.removeMarkingRoleAssignments",
    "path": "/api/v2/admin/markings/{markingId}/roleAssignments/remove",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Removes role assignments for the given Marking. For Organization markings, only the USE and DECLASSIFY\nroles are supported; the ADMINISTER role must be managed via the Organization Role Assignment endpoints.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.\n",
    "scopes": [
      {
        "name": "api:admin-write"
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
    "queryParameters": [],
    "request": {
      "body": {
        "name": "RemoveMarkingRoleAssignmentsRequest",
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
                "listItemAlias": "MarkingRoleUpdate",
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
                "name": "MarkingRoleUpdate",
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
      "example": "{\"roleAssignments\":[{\"role\":\"ADMINISTER\",\"principalId\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\"}]}"
    },
    "response": null,
    "errorResponses": [
      {
        "name": "RemoveMarkingRoleAssignmentsRemoveAllAdministratorsNotAllowed",
        "errorCode": "INVALID_ARGUMENT",
        "description": "You cannot remove all administrators from a marking.",
        "parameters": [
          "markingId",
          "currentAdministrators"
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
        "name": "GetMarkingPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The provided token does not have permission to view the marking.",
        "parameters": [
          "markingId"
        ]
      },
      {
        "name": "ListMarkingRoleAssignmentsPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The provided token does not have permission to list assigned roles for this marking.",
        "parameters": [
          "markingId"
        ]
      },
      {
        "name": "OrganizationMarkingAdministerRoleNotSupported",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The ADMINISTER role on Organization markings cannot be managed through the Marking Role Assignments\nendpoints. To manage administrator roles for an Organization, use the Organization Role Assignment endpoints\ninstead.\n",
        "parameters": [
          "markingId",
          "organizationRid"
        ]
      },
      {
        "name": "RemoveMarkingRoleAssignmentsPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not remove the MarkingRoleAssignment.",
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
      },
      {
        "name": "RemoveMarkingMembersPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not remove the MarkingMember.",
        "parameters": [
          "markingId"
        ]
      }
    ]
  }
}
```
