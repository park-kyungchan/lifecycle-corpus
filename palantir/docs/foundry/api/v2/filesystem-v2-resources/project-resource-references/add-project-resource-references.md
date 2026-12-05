---
title: "Add Project Resource References"
source_url: "https://www.palantir.com/docs/foundry/api/v2/filesystem-v2-resources/project-resource-references/add-project-resource-references/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Add Project Resource References

`POST /api/v2/filesystem/projects/{projectRid}/references/add`

Operation: `v2.addProjectResourceReferences`

Add references to the given project


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.addProjectResourceReferences",
    "path": "/api/v2/filesystem/projects/{projectRid}/references/add",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Add references to the given project\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-write`.\n",
    "scopes": [
      {
        "name": "api:filesystem-write"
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
    "request": {
      "body": {
        "name": "AddProjectResourceReferencesRequest",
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
            "name": "resources",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "AddResourceReferenceRequest",
                "listItemType": {
                  "type": "unionType",
                  "unionType": {
                    "subTypes": {
                      "external": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "filesystem": {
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
                "name": "AddResourceReferenceRequest",
                "description": "A request to add a resource as a reference to a project",
                "generalDescription": null,
                "type": {
                  "type": "unionType",
                  "unionType": {
                    "subTypes": {
                      "external": {
                        "type": "objectType",
                        "objectType": {}
                      },
                      "filesystem": {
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
                    "name": "external",
                    "description": "A request to add an external resource as a reference to a project",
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
                        "name": "resourceRid",
                        "description": "The resource identifier of the external resource to add as a reference. Note that this is not a Foundry filesystem resource.",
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
                        "example": "ri.spark-configuration-service.main.spark-profile.EXECUTOR_MEMORY_LARGE",
                        "children": []
                      },
                      {
                        "name": "importName",
                        "description": "A user-provided label for this reference, used to identify the import within the project.",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "EXECUTOR_MEMORY_LARGE",
                        "children": []
                      }
                    ]
                  },
                  {
                    "name": "filesystem",
                    "description": "A request to add a resource from the filesystem as a reference to a project",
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
                        "name": "resourceRid",
                        "description": "The unique resource identifier (RID) of a resource.",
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
                        "example": "ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da",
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
      "example": ""
    },
    "response": null,
    "errorResponses": [
      {
        "name": "InvalidResourceReference",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The resource reference is invalid. This can occur when the resource identifier is malformed,\nthe resource type does not match the reference type, or the resource cannot be added as a reference.\n",
        "parameters": [
          "resourceRid"
        ]
      },
      {
        "name": "InvalidProject",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The provided resource identifier does not refer to a valid project.",
        "parameters": [
          "projectRid"
        ]
      },
      {
        "name": "AddProjectResourceReferencesPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not add the ProjectResourceReference.",
        "parameters": [
          "projectRid"
        ]
      },
      {
        "name": "ProjectNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Project could not be found.",
        "parameters": [
          "projectRid"
        ]
      },
      {
        "name": "ResourceNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Resource could not be found.",
        "parameters": [
          "resourceRid"
        ]
      }
    ]
  }
}
```
