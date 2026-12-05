---
title: "Cancel Build"
source_url: "https://www.palantir.com/docs/foundry/api/v2/orchestration-v2-resources/builds/cancel-build/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Cancel Build

`POST /api/v2/orchestration/builds/{buildRid}/cancel`

Operation: `v2.cancelBuild`

Request a cancellation for all unfinished jobs in a build. The build's status will not update immediately. This endpoint is asynchronous and a success response indicates that the cancellation request has been acknowledged and the build is expected to be canceled soon. If the build has already finished or finishes shortly after the request and before the cancellation, the build will not change.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:orchestration-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.cancelBuild",
    "path": "/api/v2/orchestration/builds/{buildRid}/cancel",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Request a cancellation for all unfinished jobs in a build. The build's status will not update immediately. This endpoint is asynchronous and a success response indicates that the cancellation request has been acknowledged and the build is expected to be canceled soon. If the build has already finished or finishes shortly after the request and before the cancellation, the build will not change.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:orchestration-write`.\n",
    "scopes": [
      {
        "name": "api:orchestration-write"
      }
    ],
    "pathParameters": [
      {
        "name": "buildRid",
        "description": "The RID of a Build.",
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
        "example": "ri.foundry.main.build.a4386b7e-d546-49be-8a36-eefc355f5c58",
        "children": []
      }
    ],
    "queryParameters": [],
    "request": null,
    "response": null,
    "errorResponses": [
      {
        "name": "InvalidBuildRid",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The given RID is not a valid Build RID.",
        "parameters": [
          "buildRid"
        ]
      },
      {
        "name": "CancelBuildPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not cancel the Build.",
        "parameters": [
          "buildRid"
        ]
      }
    ]
  }
}
```
