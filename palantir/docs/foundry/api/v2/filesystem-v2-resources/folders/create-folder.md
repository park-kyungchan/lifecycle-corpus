---
title: "Create Folder"
source_url: "https://www.palantir.com/docs/foundry/api/v2/filesystem-v2-resources/folders/create-folder/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Folder

`POST /api/v2/filesystem/folders`

Operation: `v2.createFolder`

Creates a new Folder.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.createFolder",
    "path": "/api/v2/filesystem/folders",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Creates a new Folder.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-write`.\n",
    "scopes": [
      {
        "name": "api:filesystem-write"
      }
    ],
    "pathParameters": [],
    "queryParameters": [],
    "request": {
      "body": {
        "name": "CreateFolderRequest",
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
            "name": "parentFolderRid",
            "description": "The parent folder Resource Identifier (RID). For Projects, this will be the Space RID and for Spaces,\nthis value will be the root folder (`ri.compass.main.folder.0`).\n",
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
            "example": "ri.compass.main.folder.4cae7c13-b59f-48f6-9ef2-dbde603e4e33",
            "children": []
          },
          {
            "name": "displayName",
            "description": "The display name of the resource",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "My Folder",
            "children": []
          }
        ]
      },
      "example": "{\"parentFolderRid\":\"ri.compass.main.folder.4cae7c13-b59f-48f6-9ef2-dbde603e4e33\",\"displayName\":\"My Folder\"}"
    },
    "response": {
      "body": {
        "name": "Folder",
        "description": "The created Folder",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"projectRid\":\"ri.compass.main.folder.4cae7c13-b59f-48f6-9ef2-dbde603e4e33\",\"updatedTime\":\"2024-09-25T17:29:35.974Z\",\"updatedBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"displayName\":\"My Folder\",\"description\":\"This dataset contains important data about Empyrean Airlines\",\"rid\":\"ri.compass.main.folder.01a79a9d-e293-48db-a585-9ffe221536e8\",\"type\":\"FOLDER\",\"spaceRid\":\"ri.compass.main.folder.a86ad5f5-3db5-48e4-9fdd-00aa3e5731ca\",\"trashStatus\":\"NOT_TRASHED\",\"parentFolderRid\":\"ri.compass.main.folder.4cae7c13-b59f-48f6-9ef2-dbde603e4e33\",\"path\":\"/Empyrean Airlines/My Important Project/My Folder\",\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"createdTime\":\"2024-09-25T17:29:35.974Z\"}",
        "children": [
          {
            "name": "rid",
            "description": "The unique resource identifier (RID) of a Folder.",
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
            "description": "The display name of the resource",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "My Folder",
            "children": []
          },
          {
            "name": "description",
            "description": "The description associated with the Folder.",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": null,
            "example": "",
            "children": []
          },
          {
            "name": "documentation",
            "description": "The documentation associated with the Folder.",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": null,
            "example": "",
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
            "example": "/Empyrean Airlines/My Important Project/My Folder",
            "children": []
          },
          {
            "name": "type",
            "description": "A folder can be a regular Folder, a\n[Project](/docs/foundry/getting-started/projects-and-resources/#projects) or a\n[Space](/docs/foundry/security/orgs-and-spaces/#spaces).\n",
            "generalDescription": null,
            "type": {
              "type": "enumType",
              "enumType": {
                "items": [
                  "FOLDER",
                  "SPACE",
                  "PROJECT"
                ]
              }
            },
            "required": true,
            "format": null,
            "example": "FOLDER",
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
            "description": "The trash status of the Folder. If trashed, this could either be because the Folder itself has been\ntrashed or because one of its ancestors has been trashed.\n",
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
            "name": "parentFolderRid",
            "description": "The parent folder Resource Identifier (RID). For Projects, this will be the Space RID and for Spaces,\nthis value will be the root folder (`ri.compass.main.folder.0`).\n",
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
            "example": "ri.compass.main.folder.4cae7c13-b59f-48f6-9ef2-dbde603e4e33",
            "children": []
          },
          {
            "name": "projectRid",
            "description": "The Project Resource Identifier (RID) that the Folder lives in. If the Folder is a Space, this value will\nnot be defined.\n",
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
            "example": "ri.compass.main.folder.4cae7c13-b59f-48f6-9ef2-dbde603e4e33",
            "children": []
          },
          {
            "name": "spaceRid",
            "description": "The Space Resource Identifier (RID) that the Folder lives in. If the Folder is a Space, this value will\nbe the same as the Folder RID.\n",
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
          }
        ]
      },
      "example": "{\"projectRid\":\"ri.compass.main.folder.4cae7c13-b59f-48f6-9ef2-dbde603e4e33\",\"updatedTime\":\"2024-09-25T17:29:35.974Z\",\"updatedBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"displayName\":\"My Folder\",\"description\":\"This dataset contains important data about Empyrean Airlines\",\"rid\":\"ri.compass.main.folder.01a79a9d-e293-48db-a585-9ffe221536e8\",\"type\":\"FOLDER\",\"spaceRid\":\"ri.compass.main.folder.a86ad5f5-3db5-48e4-9fdd-00aa3e5731ca\",\"trashStatus\":\"NOT_TRASHED\",\"parentFolderRid\":\"ri.compass.main.folder.4cae7c13-b59f-48f6-9ef2-dbde603e4e33\",\"path\":\"/Empyrean Airlines/My Important Project/My Folder\",\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"createdTime\":\"2024-09-25T17:29:35.974Z\"}"
    },
    "errorResponses": [
      {
        "name": "ResourceNameAlreadyExists",
        "errorCode": "CONFLICT",
        "description": "The provided resource name is already in use by another resource in the same folder.\n",
        "parameters": [
          "parentFolderRid",
          "displayName"
        ]
      },
      {
        "name": "GetRootFolderNotSupported",
        "errorCode": "INVALID_ARGUMENT",
        "description": "Getting the root folder as a resource is not supported.",
        "parameters": []
      },
      {
        "name": "CreateFolderOutsideProjectNotSupported",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The given resource is not a folder.",
        "parameters": [
          "parentFolderRid"
        ]
      },
      {
        "name": "InvalidFolder",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The given resource is not a Folder.",
        "parameters": [
          "resourceRid"
        ]
      },
      {
        "name": "InvalidDisplayName",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The display name of a resource should not be exactly `.` or `..`, contain a forward slash `/` and must be\nless than or equal to 700 characters.\n",
        "parameters": [
          "displayName"
        ]
      },
      {
        "name": "MissingDisplayName",
        "errorCode": "INVALID_ARGUMENT",
        "description": "A Display Name must be provided.",
        "parameters": []
      },
      {
        "name": "CreateFolderPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not create the Folder.",
        "parameters": []
      },
      {
        "name": "FolderNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Folder could not be found.",
        "parameters": [
          "folderRid"
        ]
      }
    ]
  }
}
```
