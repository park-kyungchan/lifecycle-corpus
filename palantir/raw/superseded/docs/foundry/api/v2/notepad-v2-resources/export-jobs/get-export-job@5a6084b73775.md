---
title: "Get Export Job"
source_url: "https://www.palantir.com/docs/foundry/api/v2/notepad-v2-resources/export-jobs/get-export-job/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Export Job

`GET /api/v2/notepad/exportJobs/{exportJobRid}`

Operation: `v2.getExportJob`

Loads an ExportJob. This endpoint is used to monitor job progress.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:notepad-export`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getExportJob",
    "path": "/api/v2/notepad/exportJobs/{exportJobRid}",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Loads an ExportJob. This endpoint is used to monitor job progress.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:notepad-export`.\n",
    "scopes": [
      {
        "name": "api:notepad-export"
      }
    ],
    "pathParameters": [
      {
        "name": "exportJobRid",
        "description": "The unique identifier for an ExportJob",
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
        "example": "ri.notepad.main.export-job.ef32c039-353c-4555-9704-eacfdfaa2c1c",
        "children": []
      }
    ],
    "queryParameters": [],
    "request": null,
    "response": {
      "body": {
        "name": "ExportJob",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"rid\":\"ri.notepad.main.export-job.ef32c039-353c-4555-9704-eacfdfaa2c1c\",\"status\":{\"type\":\"running\"}}",
        "children": [
          {
            "name": "rid",
            "description": "The unique identifier for an ExportJob",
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
            "example": "ri.notepad.main.export-job.ef32c039-353c-4555-9704-eacfdfaa2c1c",
            "children": []
          },
          {
            "name": "status",
            "description": "The status of an export job",
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "running": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "failed": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "succeeded": {
                    "type": "objectType",
                    "objectType": {}
                  }
                }
              }
            },
            "required": true,
            "format": null,
            "example": "{\"type\":\"running\"}",
            "children": [
              {
                "name": "running",
                "description": "The export job is currently running",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": []
              },
              {
                "name": "failed",
                "description": "The export job failed",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "errorMessage",
                    "description": "The error message explaining why the export failed",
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
                    "name": "errorCode",
                    "description": null,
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
                    "name": "errorInstanceId",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": []
                  }
                ]
              },
              {
                "name": "succeeded",
                "description": "The export job succeeded",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "fileRid",
                    "description": "The File containing the exported content",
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
                    "example": "ri.notepad.main.file.cf32c039-353c-4555-9704-eacfdfaa2c1c",
                    "children": []
                  }
                ]
              }
            ]
          }
        ]
      },
      "example": "{\"rid\":\"ri.notepad.main.export-job.ef32c039-353c-4555-9704-eacfdfaa2c1c\",\"status\":{\"type\":\"running\"}}"
    },
    "errorResponses": [
      {
        "name": "ExportJobNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given ExportJob could not be found.",
        "parameters": [
          "exportJobRid"
        ]
      }
    ]
  }
}
```
