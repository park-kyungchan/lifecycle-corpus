---
title: "Get Profile Picture Of User"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/users/get-profile-picture-of-user/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Profile Picture Of User

`GET /api/v2/admin/users/{userId}/profilePicture`

Operation: `v2.getProfilePictureOfUser`

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getProfilePictureOfUser",
    "path": "/api/v2/admin/users/{userId}/profilePicture",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.\n",
    "scopes": [
      {
        "name": "api:admin-read"
      }
    ],
    "pathParameters": [
      {
        "name": "userId",
        "description": "A Foundry User ID.\n",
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
        "example": "dd05feb8-662a-445d-8f4c-ce92d46bedeb",
        "children": []
      }
    ],
    "queryParameters": [],
    "request": null,
    "response": {
      "body": {
        "name": "body",
        "description": "The user's profile picture in binary format. The format is the original format uploaded by the user. \nThe response will contain a `Content-Type` header that can be used to identify the media type.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": {
          "type": "binaryFormat",
          "binaryFormat": {}
        },
        "example": null,
        "children": []
      },
      "example": ""
    },
    "errorResponses": [
      {
        "name": "InvalidProfilePicture",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The user's profile picture is not a valid image",
        "parameters": [
          "userId"
        ]
      },
      {
        "name": "ProfileServiceNotPresent",
        "errorCode": "INTERNAL",
        "description": "The Profile service is unexpectedly not present.",
        "parameters": []
      },
      {
        "name": "UserDeleted",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The user is deleted.",
        "parameters": [
          "principalId"
        ]
      },
      {
        "name": "GetProfilePictureOfUserPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not profilePicture the User.",
        "parameters": [
          "userId"
        ]
      },
      {
        "name": "UserNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given User could not be found.",
        "parameters": [
          "userId"
        ]
      }
    ]
  }
}
```
