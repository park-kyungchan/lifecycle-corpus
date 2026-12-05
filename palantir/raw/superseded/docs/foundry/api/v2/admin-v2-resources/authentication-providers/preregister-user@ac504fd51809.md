---
title: "Preregister User"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/authentication-providers/preregister-user/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Preregister User

`POST /api/v2/admin/enrollments/{enrollmentRid}/authenticationProviders/{authenticationProviderRid}/preregisterUser`

Operation: `v2.preregisterUser`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Register a User with a given username before they log in to the platform for the first time through this
Authentication Provider. Preregistered users can be assigned to groups and roles prior to first login.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.preregisterUser",
    "path": "/api/v2/admin/enrollments/{enrollmentRid}/authenticationProviders/{authenticationProviderRid}/preregisterUser",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nRegister a User with a given username before they log in to the platform for the first time through this\nAuthentication Provider. Preregistered users can be assigned to groups and roles prior to first login.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.\n",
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
        "name": "PreregisterUserRequest",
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
            "name": "username",
            "description": "The new user's username. This must match one of the provider's supported username patterns.",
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
            "name": "organization",
            "description": "The RID of the user's primary Organization. This may be changed when the user logs in for the first\ntime depending on any configured Organization assignment rules.\n",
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
            "name": "givenName",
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
            "name": "familyName",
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
            "name": "email",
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
            "name": "attributes",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "AttributeName",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "AttributeValues",
                "mapValueType": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "AttributeValue",
                    "listItemType": {
                      "type": "stringType",
                      "stringType": {}
                    }
                  }
                }
              }
            },
            "required": false,
            "format": null,
            "example": "{\"department\":[\"Finance\"],\"jobTitle\":[\"Accountant\"]}",
            "children": [
              {
                "name": "AttributeName",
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
                "example": null,
                "children": []
              },
              {
                "name": "AttributeValues",
                "description": null,
                "generalDescription": null,
                "type": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "AttributeValue",
                    "listItemType": {
                      "type": "stringType",
                      "stringType": {}
                    }
                  }
                },
                "required": true,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "AttributeValue",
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
          }
        ]
      },
      "example": "{\"organization\":\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\",\"givenName\":\"John\",\"familyName\":\"Smith\",\"attributes\":{\"department\":[\"Finance\"],\"jobTitle\":[\"Accountant\"]},\"email\":\"jsmith@example.com\",\"username\":\"jsmith\"}"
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
        "name": "PreregisterUserPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not preregisterUser the AuthenticationProvider.",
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
