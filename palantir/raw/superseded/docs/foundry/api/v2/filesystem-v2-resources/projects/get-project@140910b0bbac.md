---
title: "Get Project"
source_url: "https://www.palantir.com/docs/foundry/api/v2/filesystem-v2-resources/projects/get-project/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Project

`GET /api/v2/filesystem/projects/{projectRid}`

Operation: `v2.getProject`

Get the Project with the specified rid.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getProject",
    "path": "/api/v2/filesystem/projects/{projectRid}",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Get the Project with the specified rid.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-read`.\n",
    "scopes": [
      {
        "name": "api:filesystem-read"
      }
    ],
    "pathParameters": [
      {
        "name": "projectRid",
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
      }
    ],
    "queryParameters": [],
    "request": null,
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
