---
title: "Replace Marking Category"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/marking-categories/replace-marking-category/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Replace Marking Category

`PUT /api/v2/admin/markingCategories/{markingCategoryId}`

Operation: `v2.replaceMarkingCategory`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Replace the MarkingCategory with the specified id.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.replaceMarkingCategory",
    "path": "/api/v2/admin/markingCategories/{markingCategoryId}",
    "operationType": {
      "type": "put",
      "put": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nReplace the MarkingCategory with the specified id.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.\n",
    "scopes": [
      {
        "name": "api:admin-write"
      }
    ],
    "pathParameters": [
      {
        "name": "markingCategoryId",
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
        "name": "ReplaceMarkingCategoryRequest",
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
      "example": "{\"name\":\"Customer Data\",\"description\":\"Markings related to data about our customers\"}"
    },
    "response": {
      "body": {
        "name": "MarkingCategory",
        "description": "The replaced MarkingCategory",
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
        "name": "GetMarkingCategoryPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The provided token does not have permission to view the marking category.",
        "parameters": [
          "markingCategoryId"
        ]
      },
      {
        "name": "ReplaceMarkingCategoryPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not replace the MarkingCategory.",
        "parameters": [
          "markingCategoryId"
        ]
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
