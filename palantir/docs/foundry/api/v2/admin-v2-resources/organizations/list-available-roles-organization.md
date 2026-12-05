---
title: "List Available Roles Organization"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/organizations/list-available-roles-organization/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Available Roles Organization

`GET /api/v2/admin/organizations/{organizationRid}/listAvailableRoles`

Operation: `v2.listAvailableRolesOrganization`

List all roles that can be assigned to a principal for the given Organization.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listAvailableRolesOrganization",
    "path": "/api/v2/admin/organizations/{organizationRid}/listAvailableRoles",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "List all roles that can be assigned to a principal for the given Organization.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.\n",
    "scopes": [
      {
        "name": "api:admin-read"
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
    "request": null,
    "response": {
      "body": {
        "name": "ListAvailableOrganizationRolesResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"roleSetId\":\"3181190f-f6b8-4649-90ec-64fa2d847204\",\"operations\":[\"compass:read-resource\"],\"id\":\"8bf49052-dc37-4528-8bf0-b551cfb71268\",\"type\":\"ORGANIZATION\"}]}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "Role",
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
                "name": "Role",
                "description": "A set of permissions that can be assigned to a principal for a specific resource type.\n",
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
                    "name": "roleSetId",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "3181190f-f6b8-4649-90ec-64fa2d847204",
                    "children": []
                  },
                  {
                    "name": "name",
                    "description": null,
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
                    "required": true,
                    "format": null,
                    "example": "",
                    "children": []
                  },
                  {
                    "name": "isDefault",
                    "description": "Default roles are provided by Palantir and cannot be edited or modified by administrators.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "booleanType",
                      "booleanType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "",
                    "children": []
                  },
                  {
                    "name": "type",
                    "description": "The type of resource that is valid for this role.",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "ORGANIZATION"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "ORGANIZATION",
                    "children": []
                  },
                  {
                    "name": "operations",
                    "description": "The operations that a principal can perform with this role on the assigned resource.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "Operation",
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
                        "name": "Operation",
                        "description": "An operation that can be performed on a resource. Operations are used to define the permissions that a Role has.\nOperations are typically in the format `service:action`, where `service` is related to the type of resource and `action` is the action being performed.\n",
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
      "example": "{\"data\":[{\"roleSetId\":\"3181190f-f6b8-4649-90ec-64fa2d847204\",\"operations\":[\"compass:read-resource\"],\"id\":\"8bf49052-dc37-4528-8bf0-b551cfb71268\",\"type\":\"ORGANIZATION\"}]}"
    },
    "errorResponses": [
      {
        "name": "ListAvailableRolesOrganizationPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not listAvailableRoles the Organization.",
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
