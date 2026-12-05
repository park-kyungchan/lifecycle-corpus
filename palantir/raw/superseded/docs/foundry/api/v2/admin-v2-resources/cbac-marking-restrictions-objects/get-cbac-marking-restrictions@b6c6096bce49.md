---
title: "Get Cbac Marking Restrictions"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/cbac-marking-restrictions-objects/get-cbac-marking-restrictions/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Cbac Marking Restrictions

`GET /api/v2/admin/cbacMarkingRestrictions`

Operation: `v2.getCbacMarkingRestrictions`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Returns disallowed, implied, and required markings for the given set of marking IDs.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getCbacMarkingRestrictions",
    "path": "/api/v2/admin/cbacMarkingRestrictions",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nReturns disallowed, implied, and required markings for the given set of marking IDs.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.\n",
    "scopes": [
      {
        "name": "api:admin-read"
      }
    ],
    "pathParameters": [],
    "queryParameters": [
      {
        "name": "markingIds",
        "description": "The marking IDs for which to get restrictions.",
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
    "request": null,
    "response": {
      "body": {
        "name": "CbacMarkingRestrictions",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"disallowedMarkings\":[\"18212f9a-0e63-4b79-96a0-aae04df23336\"],\"requiredMarkings\":[[\"18212f9a-0e63-4b79-96a0-aae04df23336\"]],\"userSatisfiesMarkings\":true,\"isValid\":true,\"impliedMarkings\":[\"18212f9a-0e63-4b79-96a0-aae04df23336\"]}",
        "children": [
          {
            "name": "disallowedMarkings",
            "description": "Markings that cannot appear in conjunction with the provided markings. This includes all such markings, not just those present in the provided set.",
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
            "name": "impliedMarkings",
            "description": "Markings that are automatically granted when a user has membership in any of the provided markings.",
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
            "name": "requiredMarkings",
            "description": "Markings that must appear in conjunction with the provided markings. Each list contains the requirements for one of the provided markings, and at least one marking from each must be included in the provided markingIds to constitute a valid classification.",
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "array",
                "listItemType": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "MarkingId",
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
            "example": "",
            "children": [
              {
                "name": "array",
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
                "required": true,
                "format": null,
                "example": null,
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
              }
            ]
          },
          {
            "name": "userSatisfiesMarkings",
            "description": "True if the current user satisfies the provided markings. The user must be a member of all conjunctive markings. The provided disjunctive markings are grouped by category, and the user must be a member of at least one marking in each group.",
            "generalDescription": null,
            "type": {
              "type": "booleanType",
              "booleanType": {}
            },
            "required": true,
            "format": null,
            "example": "true",
            "children": []
          },
          {
            "name": "isValid",
            "description": "True if the provided markings constitute a valid classification, containing no disallowed markings and satisfying all required marking constraints.",
            "generalDescription": null,
            "type": {
              "type": "booleanType",
              "booleanType": {}
            },
            "required": true,
            "format": null,
            "example": "true",
            "children": []
          }
        ]
      },
      "example": "{\"disallowedMarkings\":[\"18212f9a-0e63-4b79-96a0-aae04df23336\"],\"requiredMarkings\":[[\"18212f9a-0e63-4b79-96a0-aae04df23336\"]],\"userSatisfiesMarkings\":true,\"isValid\":true,\"impliedMarkings\":[\"18212f9a-0e63-4b79-96a0-aae04df23336\"]}"
    },
    "errorResponses": [
      {
        "name": "GetCbacMarkingRestrictionInfoPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The provided token does not have permission to get the CBAC marking restrictions for the markings.",
        "parameters": [
          "markingIds"
        ]
      },
      {
        "name": "CbacUnavailable",
        "errorCode": "INVALID_ARGUMENT",
        "description": "CBAC is not available.",
        "parameters": []
      },
      {
        "name": "CbacMarkingRestrictionsNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given CbacMarkingRestrictions could not be found.",
        "parameters": []
      }
    ]
  }
}
```
