---
title: "Replace Organization"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/organizations/replace-organization/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Replace Organization

`PUT /api/v2/admin/organizations/{organizationRid}`

Operation: `v2.replaceOrganization`

Replace the Organization with the specified rid.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.replaceOrganization",
    "path": "/api/v2/admin/organizations/{organizationRid}",
    "operationType": {
      "type": "put",
      "put": {}
    },
    "description": "Replace the Organization with the specified rid.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.\n",
    "scopes": [
      {
        "name": "api:admin-write"
      }
    ],
    "pathParameters": [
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
      }
    ],
    "queryParameters": [],
    "request": {
      "body": {
        "name": "ReplaceOrganizationRequest",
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
      "example": "{\"name\":\"Example Organization\",\"host\":\"example.palantirfoundry.com\"}"
    },
    "response": {
      "body": {
        "name": "Organization",
        "description": "The replaced Organization",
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
        "name": "InvalidHostName",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The provided hostname must be a valid domain name. The only allowed characters are letters, numbers, periods, and hyphens.",
        "parameters": [
          "invalidHostName"
        ]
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
        "name": "ReplaceOrganizationPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not replace the Organization.",
        "parameters": [
          "organizationRid"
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
