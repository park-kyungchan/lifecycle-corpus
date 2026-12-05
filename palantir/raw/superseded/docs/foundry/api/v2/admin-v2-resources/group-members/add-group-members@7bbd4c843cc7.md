---
title: "Add Group Members"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/group-members/add-group-members/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Add Group Members

`POST /api/v2/admin/groups/{groupId}/groupMembers/add`

Operation: `v2.addGroupMembers`

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.addGroupMembers",
    "path": "/api/v2/admin/groups/{groupId}/groupMembers/add",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.\n",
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
    "queryParameters": [],
    "request": {
      "body": {
        "name": "AddGroupMembersRequest",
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
            "name": "principalIds",
            "description": null,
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
            "name": "expiration",
            "description": null,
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
      "example": "{\"expiration\":\"2026-01-31T00:00:00.000Z\",\"principalIds\":[\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\"]}"
    },
    "response": null,
    "errorResponses": [
      {
        "name": "PrincipalNotFound",
        "errorCode": "NOT_FOUND",
        "description": "A principal (User or Group) with the given PrincipalId could not be found",
        "parameters": [
          "principalId"
        ]
      },
      {
        "name": "InvalidGroupMembershipExpiration",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The member expiration you provided does not conform to the Group's requirements for member expirations.",
        "parameters": [
          "groupId",
          "earliestExpiration",
          "maximumDuration",
          "maximumValue"
        ]
      },
      {
        "name": "AddGroupMembersPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not add the GroupMember.",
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
