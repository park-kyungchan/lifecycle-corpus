---
title: "Replace Group Membership Expiration Policy"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/group-membership-expiration-policies/replace-group-membership-expiration-policy/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Replace Group Membership Expiration Policy

`PUT /api/v2/admin/groups/{groupId}/membershipExpirationPolicy`

Operation: `v2.replaceGroupMembershipExpirationPolicy`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Replace the GroupMembershipExpirationPolicy.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.replaceGroupMembershipExpirationPolicy",
    "path": "/api/v2/admin/groups/{groupId}/membershipExpirationPolicy",
    "operationType": {
      "type": "put",
      "put": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nReplace the GroupMembershipExpirationPolicy.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.\n",
    "scopes": [
      {
        "name": "api:admin-write"
      }
    ],
    "pathParameters": [
      {
        "name": "groupId",
        "description": "A Foundry Group ID.",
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
        "example": "0d1fe74e-2b70-4a93-9b1a-80070637788b",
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
        "name": "ReplaceGroupMembershipExpirationPolicyRequest",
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
            "name": "maximumDuration",
            "description": "Members in this group must be added with expirations that are less than this duration in seconds into the future from the time they are added.\n",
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
            "example": "30",
            "children": []
          },
          {
            "name": "maximumValue",
            "description": "Members in this group must be added with expiration times that occur before this value.",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": {
              "type": "dateTimeFormat",
              "dateTimeFormat": {}
            },
            "example": "2026-01-31T00:00:00.000Z",
            "children": []
          }
        ]
      },
      "example": "{\"maximumDuration\":\"30\",\"maximumValue\":\"2026-01-31T00:00:00.000Z\"}"
    },
    "response": {
      "body": {
        "name": "GroupMembershipExpirationPolicy",
        "description": "The replaced GroupMembershipExpirationPolicy",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"maximumDuration\":\"30\",\"maximumValue\":\"2026-01-31T00:00:00.000Z\"}",
        "children": [
          {
            "name": "maximumValue",
            "description": "Members in this group must be added with expiration times that occur before this value.",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": {
              "type": "dateTimeFormat",
              "dateTimeFormat": {}
            },
            "example": "2026-01-31T00:00:00.000Z",
            "children": []
          },
          {
            "name": "maximumDuration",
            "description": "Members in this group must be added with expirations that are less than this duration in seconds into the future from the time they are added.\n",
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
            "example": "30",
            "children": []
          }
        ]
      },
      "example": "{\"maximumDuration\":\"30\",\"maximumValue\":\"2026-01-31T00:00:00.000Z\"}"
    },
    "errorResponses": [
      {
        "name": "ReplaceGroupMembershipExpirationPolicyPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not replace the GroupMembershipExpirationPolicy.",
        "parameters": [
          "groupId"
        ]
      },
      {
        "name": "GroupNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Group could not be found.",
        "parameters": [
          "groupId"
        ]
      }
    ]
  }
}
```
