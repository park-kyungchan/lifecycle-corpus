---
title: "Add Organizations"
source_url: "https://www.palantir.com/docs/foundry/api/v2/filesystem-v2-resources/projects/add-organizations/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Add Organizations

`POST /api/v2/filesystem/projects/{projectRid}/addOrganizations`

Operation: `v2.addOrganizations`

Adds a list of Organizations to a Project.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.addOrganizations",
    "path": "/api/v2/filesystem/projects/{projectRid}/addOrganizations",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Adds a list of Organizations to a Project.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-write`.\n",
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
        "name": "AddOrganizationsRequest",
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
            "name": "organizationRids",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "OrganizationRid",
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
                "name": "OrganizationRid",
                "description": null,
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
          }
        ]
      },
      "example": "{\"organizationRids\":[\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\"]}"
    },
    "response": null,
    "errorResponses": [
      {
        "name": "OrganizationsNotFound",
        "errorCode": "NOT_FOUND",
        "description": "At least one organization RID could not be found.",
        "parameters": [
          "organizationRids"
        ]
      },
      {
        "name": "InvalidOrganizationHierarchy",
        "errorCode": "INVALID_ARGUMENT",
        "description": "Organizations on a project must also exist on the parent space. This error is thrown if the configuration \nof a project's organizations (on creation or subsequently) results in the project being marked with either \nno organizations in a marked space, or with an organization that is not present on the parent space.\n",
        "parameters": [
          "organizationRids"
        ]
      },
      {
        "name": "AddOrganizationsPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not addOrganizations the Project.",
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
      }
    ]
  }
}
```
