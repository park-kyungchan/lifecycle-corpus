---
title: "Preregister Group"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/authentication-providers/preregister-group/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Preregister Group

`POST /api/v2/admin/enrollments/{enrollmentRid}/authenticationProviders/{authenticationProviderRid}/preregisterGroup`

Operation: `v2.preregisterGroup`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Register a Group with a given name before any users with this group log in through this Authentication Provider.
Preregistered groups can be used anywhere other groups are used in the platform.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.preregisterGroup",
    "path": "/api/v2/admin/enrollments/{enrollmentRid}/authenticationProviders/{authenticationProviderRid}/preregisterGroup",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nRegister a Group with a given name before any users with this group log in through this Authentication Provider.\nPreregistered groups can be used anywhere other groups are used in the platform.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.\n",
    "scopes": [
      {
        "name": "api:admin-write"
      }
    ],
    "pathParameters": [
      {
        "name": "enrollmentRid",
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
        "example": "ri.control-panel.main.customer.466f812b-f974-4478-9d4f-90402cd3def6",
        "children": []
      },
      {
        "name": "authenticationProviderRid",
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
        "example": "ri.control-panel.main.saml.3faf689c-eaa1-4137-851f-81d58afe4c86",
        "children": []
      }
    ],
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
        "name": "PreregisterGroupRequest",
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
            "description": "The name of the Group.",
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
            "name": "organizations",
            "description": "The RIDs of the Organizations that can view this group.\n",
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
      "example": "{\"name\":\"Data Source Admins\",\"organizations\":[\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\"]}"
    },
    "response": {
      "body": {
        "name": "PrincipalId",
        "description": "The ID of a Foundry Group or User.",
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
        "example": "f05f8da4-b84c-4fca-9c77-8af0b13d11de",
        "children": []
      },
      "example": "f05f8da4-b84c-4fca-9c77-8af0b13d11de"
    },
    "errorResponses": [
      {
        "name": "PreregisterGroupPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not preregisterGroup the AuthenticationProvider.",
        "parameters": [
          "enrollmentRid",
          "authenticationProviderRid"
        ]
      },
      {
        "name": "AuthenticationProviderNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given AuthenticationProvider could not be found.",
        "parameters": [
          "enrollmentRid",
          "authenticationProviderRid"
        ]
      }
    ]
  }
}
```
