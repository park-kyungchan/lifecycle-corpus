---
title: "Create Marking"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/markings/create-marking/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Marking

`POST /api/v2/admin/markings`

Operation: `v2.createMarking`

Creates a new Marking.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.createMarking",
    "path": "/api/v2/admin/markings",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Creates a new Marking.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.\n",
    "scopes": [
      {
        "name": "api:admin-write"
      }
    ],
    "pathParameters": [],
    "queryParameters": [],
    "request": {
      "body": {
        "name": "CreateMarkingRequest",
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
            "name": "initialRoleAssignments",
            "description": "The initial roles that will be assigned when the Marking is created. At least one ADMINISTER role must be\nprovided. This can be changed later through the MarkingRoleAssignment operations.\n\nWARNING: If you do not include your own principal ID or the ID of a Group that you are a member of,\nyou will create a Marking that you cannot administer.\n",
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
          },
          {
            "name": "initialMembers",
            "description": "Users and Groups that will be able to view resources protected by this Marking. This can be changed later through the MarkingMember operations.\n",
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "PrincipalId",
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
                "name": "PrincipalId",
                "description": "The ID of a Foundry Group or User.",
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
            "name": "name",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "PII",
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
            "example": "Contains personally identifiable information about our customers",
            "children": []
          },
          {
            "name": "categoryId",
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
          }
        ]
      },
      "example": "{\"initialMembers\":[\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\"],\"name\":\"PII\",\"description\":\"Contains personally identifiable information about our customers\",\"categoryId\":\"0950264e-01c8-4e83-81a9-1a6b7f77621a\",\"initialRoleAssignments\":[{\"role\":\"ADMINISTER\",\"principalId\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\"}]}"
    },
    "response": {
      "body": {
        "name": "Marking",
        "description": "The created Marking",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"deleted\":false,\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"organization\":\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\",\"name\":\"PII\",\"description\":\"Contains personally identifiable information about our customers\",\"createdTime\":\"2003-05-06T12:34:56.789Z\",\"id\":\"18212f9a-0e63-4b79-96a0-aae04df23336\",\"priority\":10,\"categoryId\":\"0950264e-01c8-4e83-81a9-1a6b7f77621a\",\"prominence\":\"COMMON\"}",
        "children": [
          {
            "name": "id",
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
          },
          {
            "name": "categoryId",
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
            "example": "PII",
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
            "example": "Contains personally identifiable information about our customers",
            "children": []
          },
          {
            "name": "organization",
            "description": "If this marking is associated with an Organization, its RID will be populated here.\n",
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
            "name": "priority",
            "description": "The priority, only used on CBAC markings. Higher numbers mean higher priority.",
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
            "name": "prominence",
            "description": "A hint on whether to emphasize or deemphasize the marking. Only used on CBAC markings.",
            "generalDescription": null,
            "type": {
              "type": "enumType",
              "enumType": {
                "items": [
                  "COMMON",
                  "UNCOMMON"
                ]
              }
            },
            "required": false,
            "format": null,
            "example": "COMMON",
            "children": []
          },
          {
            "name": "deleted",
            "description": "Whether the Marking has been deleted.",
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
      "example": "{\"deleted\":false,\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"organization\":\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\",\"name\":\"PII\",\"description\":\"Contains personally identifiable information about our customers\",\"createdTime\":\"2003-05-06T12:34:56.789Z\",\"id\":\"18212f9a-0e63-4b79-96a0-aae04df23336\",\"priority\":10,\"categoryId\":\"0950264e-01c8-4e83-81a9-1a6b7f77621a\",\"prominence\":\"COMMON\"}"
    },
    "errorResponses": [
      {
        "name": "GetMarkingCategoryPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The provided token does not have permission to view the marking category.",
        "parameters": [
          "markingCategoryId"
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
        "name": "CreateMarkingMissingInitialAdminRole",
        "errorCode": "INVALID_ARGUMENT",
        "description": "At least one ADMINISTER role assignment must be provided when creating a marking.",
        "parameters": []
      },
      {
        "name": "MarkingNameInCategoryAlreadyExists",
        "errorCode": "INVALID_ARGUMENT",
        "description": "A marking with the same name already exists in the category.",
        "parameters": [
          "displayName",
          "categoryId"
        ]
      },
      {
        "name": "MarkingNameIsEmpty",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The marking name is empty.",
        "parameters": []
      },
      {
        "name": "CreateMarkingPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not create the Marking.",
        "parameters": []
      },
      {
        "name": "MarkingCategoryNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given MarkingCategory could not be found.",
        "parameters": [
          "markingCategoryId"
        ]
      }
    ]
  }
}
```
