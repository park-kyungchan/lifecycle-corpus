---
title: "Create Organization"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/organizations/create-organization/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Organization

`POST /api/v2/admin/organizations`

Operation: `v2.createOrganization`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Creates a new Organization.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.createOrganization",
    "path": "/api/v2/admin/organizations",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nCreates a new Organization.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.\n",
    "scopes": [
      {
        "name": "api:admin-write"
      }
    ],
    "pathParameters": [],
    "queryParameters": [
      {
        "name": "preview",
        "description": "Enables the use of preview functionality.",
        "generalDescription": null,
        "type": {
          "type": "booleanType",
          "booleanType": {}
        },
        "required": false,
        "format": null,
        "example": "true",
        "children": []
      }
    ],
    "request": {
      "body": {
        "name": "CreateOrganizationRequest",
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
            "name": "administrators",
            "description": "The initial administrators of the Organization. At least one principal must be provided.\n",
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "PrincipalId",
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
                "name": "PrincipalId",
                "description": "The ID of a Foundry Group or User.",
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
            "name": "enrollmentRid",
            "description": "The RID of the Enrollment that this Organization belongs to. This must be provided.\n",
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
            "example": "ri.control-panel.main.customer.466f812b-f974-4478-9d4f-90402cd3def6",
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
            "example": "Example Organization",
            "children": []
          },
          {
            "name": "host",
            "description": "The primary host name of the Organization. This should be used when constructing URLs for users of this\nOrganization.\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": null,
            "example": "example.palantirfoundry.com",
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
            "required": false,
            "format": null,
            "example": "",
            "children": []
          }
        ]
      },
      "example": "{\"enrollmentRid\":\"ri.control-panel.main.customer.466f812b-f974-4478-9d4f-90402cd3def6\",\"name\":\"Example Organization\",\"host\":\"example.palantirfoundry.com\",\"administrators\":[\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\"]}"
    },
    "response": {
      "body": {
        "name": "Organization",
        "description": "The created Organization",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"name\":\"Example Organization\",\"host\":\"example.palantirfoundry.com\",\"rid\":\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\",\"markingId\":\"18212f9a-0e63-4b79-96a0-aae04df23336\"}",
        "children": [
          {
            "name": "rid",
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
            "name": "name",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "Example Organization",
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
            "required": false,
            "format": null,
            "example": "",
            "children": []
          },
          {
            "name": "markingId",
            "description": "The ID of this Organization's underlying marking. Organization guest access can be managed\nby updating the membership of this Marking.\n",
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
            "name": "host",
            "description": "The primary host name of the Organization. This should be used when constructing URLs for users of this\nOrganization.\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": null,
            "example": "example.palantirfoundry.com",
            "children": []
          }
        ]
      },
      "example": "{\"name\":\"Example Organization\",\"host\":\"example.palantirfoundry.com\",\"rid\":\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\",\"markingId\":\"18212f9a-0e63-4b79-96a0-aae04df23336\"}"
    },
    "errorResponses": [
      {
        "name": "CreateOrganizationMissingInitialAdminRole",
        "errorCode": "INVALID_ARGUMENT",
        "description": "At least one organization:administrator role grant must be provided when creating a organization.",
        "parameters": []
      },
      {
        "name": "OrganizationNameAlreadyExists",
        "errorCode": "INVALID_ARGUMENT",
        "description": "An organization with the same name already exists.",
        "parameters": [
          "displayName"
        ]
      },
      {
        "name": "PrincipalNotFound",
        "errorCode": "NOT_FOUND",
        "description": "A principal (User or Group) with the given PrincipalId could not be found",
        "parameters": [
          "principalId"
        ]
      },
      {
        "name": "CreateOrganizationPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not create the Organization.",
        "parameters": []
      },
      {
        "name": "EnrollmentNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Enrollment could not be found.",
        "parameters": [
          "enrollmentRid"
        ]
      },
      {
        "name": "OrganizationNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Organization could not be found.",
        "parameters": [
          "organizationRid"
        ]
      }
    ]
  }
}
```
