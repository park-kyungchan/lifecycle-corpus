---
title: "Save Document Generation Job"
source_url: "https://www.palantir.com/docs/foundry/api/v2/notepad-v2-resources/generation-jobs/save-document-generation-job/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Save Document Generation Job

`POST /api/v2/notepad/templates/{templateRid}/generationJobs/{generationJobRid}/saveDocument`

Operation: `v2.saveDocumentGenerationJob`

Save generated content as a new notepad document. This is only possible if the GenerationJob succeeded.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:notepad-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.saveDocumentGenerationJob",
    "path": "/api/v2/notepad/templates/{templateRid}/generationJobs/{generationJobRid}/saveDocument",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Save generated content as a new notepad document. This is only possible if the GenerationJob succeeded.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:notepad-write`.\n",
    "scopes": [
      {
        "name": "api:notepad-write"
      }
    ],
    "pathParameters": [
      {
        "name": "templateRid",
        "description": "The unique identifier for a Template",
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
        "example": "ri.notepad.main.notepad-template.bef90a51-d37d-4983-abde-56e5bd0fcf52",
        "children": []
      },
      {
        "name": "generationJobRid",
        "description": "The unique identifier for a GenerationJob",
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
        "example": "ri.notepad.main.generation-job.ab12c039-353c-4555-9704-eacfdfaa2c1c",
        "children": []
      }
    ],
    "queryParameters": [],
    "request": {
      "body": {
        "name": "SaveDocumentGenerationJobRequest",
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
            "name": "documentName",
            "description": "The name of the document to save. If not provided, a name will be generated.\n",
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
            "name": "parentFolderRid",
            "description": "The parent folder to save the document in.\n",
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
            "example": "ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791",
            "children": []
          }
        ]
      },
      "example": "{\"parentFolderRid\":\"ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791\"}"
    },
    "response": {
      "body": {
        "name": "SaveDocumentResponse",
        "description": "Response for saving a document",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"documentRid\":\"ri.notepad.main.notepad.ef32c039-353c-4555-9704-eacfdfaa2c1c\"}",
        "children": [
          {
            "name": "documentRid",
            "description": "The RID of the newly created document",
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
            "example": "ri.notepad.main.notepad.ef32c039-353c-4555-9704-eacfdfaa2c1c",
            "children": []
          }
        ]
      },
      "example": "{\"documentRid\":\"ri.notepad.main.notepad.ef32c039-353c-4555-9704-eacfdfaa2c1c\"}"
    },
    "errorResponses": [
      {
        "name": "GenerationJobStatusFailed",
        "errorCode": "FAILED_PRECONDITION",
        "description": "The operation cannot be completed because the generation job has failed status.",
        "parameters": [
          "generationJobRid"
        ]
      },
      {
        "name": "GenerationJobStatusRunning",
        "errorCode": "FAILED_PRECONDITION",
        "description": "The operation cannot be completed because the generation job has running status.",
        "parameters": [
          "generationJobRid"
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
        "name": "ResourceNameAlreadyExists",
        "errorCode": "CONFLICT",
        "description": "The provided resource name is already in use by another resource in the same folder.\n",
        "parameters": [
          "parentFolderRid",
          "displayName"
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
        "name": "SaveDocumentGenerationJobPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not saveDocument the GenerationJob.",
        "parameters": [
          "generationJobRid",
          "templateRid"
        ]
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
