---
title: "Get Access Requirements"
source_url: "https://www.palantir.com/docs/foundry/api/v2/filesystem-v2-resources/resources/get-access-requirements/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Access Requirements

`GET /api/v2/filesystem/resources/{resourceRid}/getAccessRequirements`

Operation: `v2.getAccessRequirements`

Returns a list of access requirements a user needs in order to view a resource. Access requirements are
composed of Organizations and Markings, and can either be applied directly to the resource or inherited.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getAccessRequirements",
    "path": "/api/v2/filesystem/resources/{resourceRid}/getAccessRequirements",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Returns a list of access requirements a user needs in order to view a resource. Access requirements are\ncomposed of Organizations and Markings, and can either be applied directly to the resource or inherited.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-read`.\n",
    "scopes": [
      {
        "name": "api:filesystem-read"
      }
    ],
    "pathParameters": [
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
    ],
    "queryParameters": [],
    "request": null,
    "response": {
      "body": {
        "name": "AccessRequirements",
        "description": "Access requirements for a resource are composed of Markings and Organizations. Organizations are disjunctive, \nwhile Markings are conjunctive.\n",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"markings\":[{\"markingId\":\"18212f9a-0e63-4b79-96a0-aae04df23336\"}],\"organizations\":[{\"organizationRid\":\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\",\"markingId\":\"18212f9a-0e63-4b79-96a0-aae04df23336\"}]}",
        "children": [
          {
            "name": "organizations",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "Organization",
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
                "name": "Organization",
                "description": "[Organizations](/docs/foundry/security/orgs-and-spaces/#organizations) are access requirements applied to \nProjects that enforce strict silos between groups of users and resources. Every user is a member of only \none Organization, but can be a guest member of multiple Organizations. In order to meet access requirements, \nusers must be a member or guest member of at least one Organization applied to a Project.\nOrganizations are inherited via the file hierarchy and direct dependencies.\n",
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
                    "name": "markingId",
                    "description": "The ID of a security marking.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "18212f9a-0e63-4b79-96a0-aae04df23336",
                    "children": []
                  },
                  {
                    "name": "organizationRid",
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
                    "example": "ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa",
                    "children": []
                  },
                  {
                    "name": "isDirectlyApplied",
                    "description": "Boolean flag to indicate if the marking is directly applied to the resource, or if it's applied\nto a parent resource and inherited by the current resource.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "booleanType",
                      "booleanType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "",
                    "children": []
                  }
                ]
              }
            ]
          },
          {
            "name": "markings",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "Marking",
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
                "name": "Marking",
                "description": "[Markings](/docs/foundry/security/markings/) provide an additional level of access control for files, \nfolders, and Projects within Foundry. Markings define eligibility criteria that restrict visibility \nand actions to users who meet those criteria. To access a resource, a user must be a member of all \nMarkings applied to a resource to access it.\n",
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
                    "name": "markingId",
                    "description": "The ID of a security marking.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "18212f9a-0e63-4b79-96a0-aae04df23336",
                    "children": []
                  },
                  {
                    "name": "isDirectlyApplied",
                    "description": "Boolean flag to indicate if the marking is directly applied to the resource, or if it's applied\nto a parent resource and inherited by the current resource.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "booleanType",
                      "booleanType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "",
                    "children": []
                  }
                ]
              }
            ]
          }
        ]
      },
      "example": "{\"markings\":[{\"markingId\":\"18212f9a-0e63-4b79-96a0-aae04df23336\"}],\"organizations\":[{\"organizationRid\":\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\",\"markingId\":\"18212f9a-0e63-4b79-96a0-aae04df23336\"}]}"
    },
    "errorResponses": [
      {
        "name": "GetAccessRequirementsPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not getAccessRequirements the Resource.",
        "parameters": [
          "resourceRid"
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
