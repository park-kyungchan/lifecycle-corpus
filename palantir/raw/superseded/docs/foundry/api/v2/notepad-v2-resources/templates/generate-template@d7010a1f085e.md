---
title: "Generate Template"
source_url: "https://www.palantir.com/docs/foundry/api/v2/notepad-v2-resources/templates/generate-template/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Generate Template

`POST /api/v2/notepad/templates/{templateRid}/generate`

Operation: `v2.generateTemplate`

Creates a new GenerationJob. The template generation job will produce new document content by applying 
template parameters to an existing template. If the GenerationJob succeeds, the resulting contents can
be saved as a new Document or exported to a File.

The user must have the api:notepad-write scope to create GenerationJobs. Once created a GenerationJob
is only accessible to the user that created it.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:notepad-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.generateTemplate",
    "path": "/api/v2/notepad/templates/{templateRid}/generate",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Creates a new GenerationJob. The template generation job will produce new document content by applying \ntemplate parameters to an existing template. If the GenerationJob succeeds, the resulting contents can\nbe saved as a new Document or exported to a File.\n\nThe user must have the api:notepad-write scope to create GenerationJobs. Once created a GenerationJob\nis only accessible to the user that created it.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:notepad-write`.\n",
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
      }
    ],
    "queryParameters": [],
    "request": {
      "body": {
        "name": "GenerateTemplateRequest",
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
            "name": "templateVersion",
            "description": "The published version of the template to use. If not provided, the latest published version will be used.\n",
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
            "example": "42",
            "children": []
          },
          {
            "name": "templateParameters",
            "description": "The parameters to apply to the template during generation.\n",
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "TemplateParameterName",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "TemplateParameterValue",
                "mapValueType": {
                  "type": "unionType",
                  "unionType": {
                    "subTypes": {
                      "objectSetRid": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "date": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "dateTime": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "string": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "double": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "objectRid": {
                        "type": "objectType",
                        "objectType": {}
                      }
                    }
                  }
                }
              }
            },
            "required": false,
            "format": null,
            "example": "",
            "children": [
              {
                "name": "TemplateParameterName",
                "description": "The name of a Template parameter",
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
                "example": null,
                "children": []
              },
              {
                "name": "TemplateParameterValue",
                "description": "A value for a template parameter",
                "generalDescription": null,
                "type": {
                  "type": "unionType",
                  "unionType": {
                    "subTypes": {
                      "objectSetRid": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "date": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "dateTime": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "string": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "double": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "objectRid": {
                        "type": "objectType",
                        "objectType": {}
                      }
                    }
                  }
                },
                "required": true,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "objectSetRid",
                    "description": "Object set RID parameter value",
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
                        "name": "value",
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
                        "example": "",
                        "children": []
                      }
                    ]
                  },
                  {
                    "name": "date",
                    "description": "Date parameter value",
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
                        "name": "value",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": {
                          "type": "dateFormat",
                          "dateFormat": {}
                        },
                        "example": "",
                        "children": []
                      }
                    ]
                  },
                  {
                    "name": "dateTime",
                    "description": "DateTime parameter value",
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
                        "name": "timestamp",
                        "description": "The number of milliseconds since Unix epoch (January 1, 1970 00:00:00 UTC).",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": {
                          "type": "longFormat",
                          "longFormat": {}
                        },
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "timezone",
                        "description": "The timezone associated with the DateTime value. Only IANA timezones are accepted (a two part timezone ID\nin the form of Area/Location, e.g. 'America/New_York').\n",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "Europe/Paris",
                        "children": []
                      }
                    ]
                  },
                  {
                    "name": "string",
                    "description": "String parameter value",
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
                        "name": "value",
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
                      }
                    ]
                  },
                  {
                    "name": "double",
                    "description": "Double parameter value",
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
                        "name": "value",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "numberType",
                          "numberType": {}
                        },
                        "required": true,
                        "format": {
                          "type": "doubleFormat",
                          "doubleFormat": {}
                        },
                        "example": "",
                        "children": []
                      }
                    ]
                  },
                  {
                    "name": "objectRid",
                    "description": "Object RID parameter value",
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
                        "name": "value",
                        "description": "The unique resource identifier of an object, useful for interacting with other Foundry APIs.\n",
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
                        "example": "",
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
      "example": "{\"templateParameters\":{\"customerName\":{\"type\":\"string\",\"value\":\"John Doe\"}},\"templateVersion\":42}"
    },
    "response": {
      "body": {
        "name": "GenerationJobRid",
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
      "example": "ri.notepad.main.generation-job.ab12c039-353c-4555-9704-eacfdfaa2c1c"
    },
    "errorResponses": [
      {
        "name": "TemplateNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested template was not found.",
        "parameters": [
          "templateRid"
        ]
      },
      {
        "name": "InvalidTimezone",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The provided timezone is not valid.",
        "parameters": [
          "userTimezone"
        ]
      },
      {
        "name": "InvalidGenerationJobTemplateVersion",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The provided template version doesn't exist or the template has no published versions.",
        "parameters": [
          "templateVersion"
        ]
      },
      {
        "name": "MissingGenerationJobTemplateParameters",
        "errorCode": "INVALID_ARGUMENT",
        "description": "One or more template parameters are missing.",
        "parameters": [
          "templateParameterNames"
        ]
      },
      {
        "name": "InvalidGenerationJobTemplateParameter",
        "errorCode": "INVALID_ARGUMENT",
        "description": "A template parameter value is invalid (for example, is of the wrong type).",
        "parameters": [
          "templateParameterName",
          "reason"
        ]
      },
      {
        "name": "GenerateTemplatePermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not generate the Template.",
        "parameters": [
          "templateRid"
        ]
      }
    ]
  }
}
```
