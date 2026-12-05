---
title: "List Marking Categories"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/marking-categories/list-marking-categories/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Marking Categories

`GET /api/v2/admin/markingCategories`

Operation: `v2.listMarkingCategories`

Maximum page size 100.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listMarkingCategories",
    "path": "/api/v2/admin/markingCategories",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Maximum page size 100.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.\n",
    "scopes": [
      {
        "name": "api:admin-read"
      }
    ],
    "pathParameters": [],
    "queryParameters": [
      {
        "name": "includeDeleted",
        "description": "Whether to include deleted Marking Categories. Defaults to true when omitted.",
        "generalDescription": null,
        "type": {
          "type": "booleanType",
          "booleanType": {}
        },
        "required": false,
        "format": null,
        "example": "",
        "children": []
      },
      {
        "name": "markingType",
        "description": "The marking type of the Marking Categories to return. Defaults to all marking types when omitted.",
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
        "required": false,
        "format": null,
        "example": "MANDATORY",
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
        "name": "ListMarkingCategoriesResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"categoryType\":\"CONJUNCTIVE\",\"deleted\":false,\"markings\":[\"18212f9a-0e63-4b79-96a0-aae04df23336\"],\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"name\":\"Customer Data\",\"description\":\"Markings related to data about our customers\",\"createdTime\":\"2003-05-06T12:34:56.789Z\",\"id\":\"0950264e-01c8-4e83-81a9-1a6b7f77621a\",\"priority\":10,\"markingType\":\"MANDATORY\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "MarkingCategory",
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
                "name": "MarkingCategory",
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
      "example": "{\"data\":[{\"categoryType\":\"CONJUNCTIVE\",\"deleted\":false,\"markings\":[\"18212f9a-0e63-4b79-96a0-aae04df23336\"],\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"name\":\"Customer Data\",\"description\":\"Markings related to data about our customers\",\"createdTime\":\"2003-05-06T12:34:56.789Z\",\"id\":\"0950264e-01c8-4e83-81a9-1a6b7f77621a\",\"priority\":10,\"markingType\":\"MANDATORY\"}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}"
    },
    "errorResponses": [
      {
        "name": "InvalidPageSize",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The provided page size was zero or negative. Page sizes must be greater than zero.",
        "parameters": [
          "pageSize"
        ]
      },
      {
        "name": "UnknownMarkingType",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The provided marking type is not recognized.",
        "parameters": [
          "markingType"
        ]
      }
    ]
  }
}
```
