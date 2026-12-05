---
title: "Create Marking Category"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/marking-categories/create-marking-category/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Marking Category

`POST /api/v2/admin/markingCategories`

Operation: `v2.createMarkingCategory`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Creates a new MarkingCategory.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.createMarkingCategory",
    "path": "/api/v2/admin/markingCategories",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nCreates a new MarkingCategory.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.\n",
    "scopes": [
      {
        "name": "api:admin-write"
      }
    ],
    "pathParameters": [],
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
        "name": "CreateMarkingCategoryRequest",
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
            "name": "initialPermissions",
            "description": "The initial permissions for the Marking Category. This can be changed later through MarkingCategoryPermission operations.\nThe provided permissions must include at least one ADMINISTER role assignment.\n\nWARNING: If you do not list your own principal ID or the ID of a Group that you are a member of as an\nADMINISTER, you will create a Marking Category that you cannot administer.\n",
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": true,
            "format": null,
            "example": "{\"organizationRids\":[\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\"],\"roles\":[{\"role\":\"ADMINISTER\",\"principalId\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\"}],\"isPublic\":false}",
            "children": [
              {
                "name": "organizationRids",
                "description": "Users must be members of at least one of the Organizations in this list to view Markings in the category, regardless of their assigned roles.",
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
                "name": "roles",
                "description": null,
                "generalDescription": null,
                "type": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "MarkingCategoryRoleAssignment",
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
                    "name": "MarkingCategoryRoleAssignment",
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
                        "description": "Represents the operations that a user can perform with regards to a Marking Category.\n  * ADMINISTER: The user can update a Marking Category's metadata and permissions\n  * VIEW: The user can view the Marking Category and the Markings within it.\n\nNOTE: Permissions to administer or view a Marking Category do not confer any permissions to administer or view data protected by the Markings within that category.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "ADMINISTER",
                              "VIEW"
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
              },
              {
                "name": "isPublic",
                "description": "If true, all users who are members of at least one of the Organizations from organizationRids can view the Markings in the category. If false, only users who are explicitly granted the VIEW role can view the Markings in the category.",
                "generalDescription": null,
                "type": {
                  "type": "booleanType",
                  "booleanType": {}
                },
                "required": true,
                "format": null,
                "example": "false",
                "children": []
              }
            ]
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
            "example": "Customer Data",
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
            "example": "Markings related to data about our customers",
            "children": []
          }
        ]
      },
      "example": "{\"name\":\"Customer Data\",\"description\":\"Markings related to data about our customers\",\"initialPermissions\":{\"organizationRids\":[\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\"],\"roles\":[{\"role\":\"ADMINISTER\",\"principalId\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\"}],\"isPublic\":false}}"
    },
    "response": {
      "body": {
        "name": "MarkingCategory",
        "description": "The created MarkingCategory",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"categoryType\":\"CONJUNCTIVE\",\"deleted\":false,\"markings\":[\"18212f9a-0e63-4b79-96a0-aae04df23336\"],\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"name\":\"Customer Data\",\"description\":\"Markings related to data about our customers\",\"createdTime\":\"2003-05-06T12:34:56.789Z\",\"id\":\"0950264e-01c8-4e83-81a9-1a6b7f77621a\",\"priority\":10,\"markingType\":\"MANDATORY\"}",
        "children": [
          {
            "name": "id",
            "description": "The ID of a marking category. For user-created categories, this will be a UUID. Markings associated with\nOrganizations are placed in a category with ID \"Organization\".\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "0950264e-01c8-4e83-81a9-1a6b7f77621a",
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
            "example": "Customer Data",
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
            "example": "Markings related to data about our customers",
            "children": []
          },
          {
            "name": "categoryType",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "enumType",
              "enumType": {
                "items": [
                  "CONJUNCTIVE",
                  "DISJUNCTIVE"
                ]
              }
            },
            "required": true,
            "format": null,
            "example": "CONJUNCTIVE",
            "children": []
          },
          {
            "name": "markingType",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "enumType",
              "enumType": {
                "items": [
                  "MANDATORY",
                  "CBAC"
                ]
              }
            },
            "required": true,
            "format": null,
            "example": "MANDATORY",
            "children": []
          },
          {
            "name": "priority",
            "description": "The priority, only used on CBAC categories. Higher numbers mean higher priority.",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": {
              "type": "longFormat",
              "longFormat": {}
            },
            "example": "10",
            "children": []
          },
          {
            "name": "markings",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "MarkingId",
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
                "name": "MarkingId",
                "description": "The ID of a security marking.",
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
            "name": "deleted",
            "description": "Whether the Marking Category has been deleted.",
            "generalDescription": null,
            "type": {
              "type": "booleanType",
              "booleanType": {}
            },
            "required": true,
            "format": null,
            "example": "false",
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
            "example": "2003-05-06T12:34:56.789Z",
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
            "required": false,
            "format": {
              "type": "stringFormat",
              "stringFormat": {}
            },
            "example": "f05f8da4-b84c-4fca-9c77-8af0b13d11de",
            "children": []
          }
        ]
      },
      "example": "{\"categoryType\":\"CONJUNCTIVE\",\"deleted\":false,\"markings\":[\"18212f9a-0e63-4b79-96a0-aae04df23336\"],\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"name\":\"Customer Data\",\"description\":\"Markings related to data about our customers\",\"createdTime\":\"2003-05-06T12:34:56.789Z\",\"id\":\"0950264e-01c8-4e83-81a9-1a6b7f77621a\",\"priority\":10,\"markingType\":\"MANDATORY\"}"
    },
    "errorResponses": [
      {
        "name": "CreateMarkingCategoryMissingInitialAdminRole",
        "errorCode": "INVALID_ARGUMENT",
        "description": "At least one ADMINISTER role assignment must be provided when creating a marking category.",
        "parameters": []
      },
      {
        "name": "CreateMarkingCategoryMissingOrganization",
        "errorCode": "INVALID_ARGUMENT",
        "description": "At least one organization must be provided when creating a marking category.",
        "parameters": []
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
        "name": "CreateMarkingCategoryPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not create the MarkingCategory.",
        "parameters": []
      }
    ]
  }
}
```
