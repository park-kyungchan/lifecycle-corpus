---
title: "Replace Marking"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/markings/replace-marking/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Replace Marking

`PUT /api/v2/admin/markings/{markingId}`

Operation: `v2.replaceMarking`

Replace the Marking with the specified id.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.replaceMarking",
    "path": "/api/v2/admin/markings/{markingId}",
    "operationType": {
      "type": "put",
      "put": {}
    },
    "description": "Replace the Marking with the specified id.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.\n",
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
        "name": "ReplaceMarkingRequest",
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
          }
        ]
      },
      "example": "{\"name\":\"PII\",\"description\":\"Contains personally identifiable information about our customers\"}"
    },
    "response": {
      "body": {
        "name": "Marking",
        "description": "The replaced Marking",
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
        "name": "MarkingNameInCategoryAlreadyExists",
        "errorCode": "INVALID_ARGUMENT",
        "description": "A marking with the same name already exists in the category.",
        "parameters": [
          "displayName",
          "categoryId"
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
        "name": "MarkingNameIsEmpty",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The marking name is empty.",
        "parameters": []
      },
      {
        "name": "ReplaceMarkingPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not replace the Marking.",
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
      }
    ]
  }
}
```
