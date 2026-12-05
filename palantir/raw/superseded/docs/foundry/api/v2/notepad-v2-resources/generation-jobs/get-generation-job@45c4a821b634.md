---
title: "Get Generation Job"
source_url: "https://www.palantir.com/docs/foundry/api/v2/notepad-v2-resources/generation-jobs/get-generation-job/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Generation Job

`GET /api/v2/notepad/templates/{templateRid}/generationJobs/{generationJobRid}`

Operation: `v2.getGenerationJob`

Load an existing GenerationJob. This is used to monitor job progress.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:notepad-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getGenerationJob",
    "path": "/api/v2/notepad/templates/{templateRid}/generationJobs/{generationJobRid}",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Load an existing GenerationJob. This is used to monitor job progress.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:notepad-write`.\n",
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
    "request": null,
    "response": {
      "body": {
        "name": "GenerationJob",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"rid\":\"ri.notepad.main.generation-job.ab12c039-353c-4555-9704-eacfdfaa2c1c\",\"status\":{\"type\":\"running\"}}",
        "children": [
          {
            "name": "rid",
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
          },
          {
            "name": "status",
            "description": "The status of a GenerationJob",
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
                "description": "The generation job is currently running",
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
                "description": "The generation job failed",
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
                    "description": "The error message explaining why template generation failed",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "",
                    "children": []
                  }
                ]
              },
              {
                "name": "succeeded",
                "description": "The generation job succeeded",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": []
              }
            ]
          }
        ]
      },
      "example": "{\"rid\":\"ri.notepad.main.generation-job.ab12c039-353c-4555-9704-eacfdfaa2c1c\",\"status\":{\"type\":\"running\"}}"
    },
    "errorResponses": [
      {
        "name": "GenerationJobNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given GenerationJob could not be found.",
        "parameters": [
          "generationJobRid",
          "templateRid"
        ]
      }
    ]
  }
}
```
