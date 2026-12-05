---
title: "List Project Resource References"
source_url: "https://www.palantir.com/docs/foundry/api/v2/filesystem-v2-resources/project-resource-references/list-project-resource-references/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Project Resource References

`GET /api/v2/filesystem/projects/{projectRid}/references`

Operation: `v2.listProjectResourceReferences`

List all references in the given project


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listProjectResourceReferences",
    "path": "/api/v2/filesystem/projects/{projectRid}/references",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "List all references in the given project\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-read`.\n",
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
    "queryParameters": [
      {
        "name": "referenceType",
        "description": "Filter references by type. If not provided, all references are returned.",
        "generalDescription": null,
        "type": {
          "type": "enumType",
          "enumType": {
            "items": [
              "EXTERNAL",
              "FILESYSTEM"
            ]
          }
        },
        "required": false,
        "format": null,
        "example": "EXTERNAL",
        "children": []
      },
      {
        "name": "pageSize",
        "description": "The page size to use for the endpoint.",
        "generalDescription": null,
        "type": {
          "type": "integerType",
          "integerType": {}
        },
        "required": false,
        "format": null,
        "example": "",
        "children": []
      },
      {
        "name": "pageToken",
        "description": "The page token indicates where to start paging. This should be omitted from the first page's request.\nTo fetch the next page, clients should take the value from the `nextPageToken` field of the previous response\nand use it to populate the `pageToken` field of the next request.",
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
    ],
    "request": null,
    "response": {
      "body": {
        "name": "ListProjectResourceReferencesResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "ProjectResourceReference",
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
                "name": "ProjectResourceReference",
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
                    "name": "reference",
                    "description": "A [reference](/docs/foundry/security/projects-and-roles/#references) represents a resource from outside of \nthe current project that has been imported to the given project.\n",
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
                    "example": "",
                    "children": [
                      {
                        "name": "external",
                        "description": "A reference to a resource that exists outside of the Foundry filesystem such as a spark profile or an LLM model.",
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
                            "description": "The resource identifier of the external resource.",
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
                            "name": "name",
                            "description": "The user-provided label for this reference, used to identify the import within the project.",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "EXECUTOR_MEMORY_LARGE",
                            "children": []
                          },
                          {
                            "name": "importedAt",
                            "description": null,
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
                            "example": "2025-01-01T00:00:00Z",
                            "children": []
                          },
                          {
                            "name": "importedBy",
                            "description": "A Foundry User ID.\n",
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
                            "example": "dd05feb8-662a-445d-8f4c-ce92d46bedeb",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "filesystem",
                        "description": "A reference to a resource that exists within another project",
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
                          },
                          {
                            "name": "name",
                            "description": "The display name of the referenced resource.",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "my_resource",
                            "children": []
                          },
                          {
                            "name": "importedAt",
                            "description": null,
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
                            "example": "2025-01-01T00:00:00Z",
                            "children": []
                          },
                          {
                            "name": "importedBy",
                            "description": "A Foundry User ID.\n",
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
                            "example": "dd05feb8-662a-445d-8f4c-ce92d46bedeb",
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
          {
            "name": "nextPageToken",
            "description": "The page token indicates where to start paging. This should be omitted from the first page's request.\nTo fetch the next page, clients should take the value from the `nextPageToken` field of the previous response\nand use it to populate the `pageToken` field of the next request.\n",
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
      "example": "{\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}"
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
