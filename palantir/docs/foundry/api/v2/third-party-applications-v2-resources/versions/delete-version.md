---
title: "Delete Version"
source_url: "https://www.palantir.com/docs/foundry/api/v2/third-party-applications-v2-resources/versions/delete-version/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Delete Version

`DELETE /api/v2/thirdPartyApplications/{thirdPartyApplicationRid}/website/versions/{versionVersion}`

Operation: `v2.deleteVersion`

Delete the Version with the specified version.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `third-party-application:deploy-application-website`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.deleteVersion",
    "path": "/api/v2/thirdPartyApplications/{thirdPartyApplicationRid}/website/versions/{versionVersion}",
    "operationType": {
      "type": "delete",
      "delete": {}
    },
    "description": "Delete the Version with the specified version.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `third-party-application:deploy-application-website`.\n",
    "scopes": [
      {
        "name": "third-party-application:deploy-application-website"
      }
    ],
    "pathParameters": [
      {
        "name": "thirdPartyApplicationRid",
        "description": "An RID identifying a third-party application created in Developer Console.",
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
        "example": "ri.third-party-applications.main.application.292db3b2-b653-4de6-971c-7e97a7b881d6",
        "children": []
      },
      {
        "name": "versionVersion",
        "description": "The semantic version of the Website.",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "1.2.0",
        "children": []
      }
    ],
    "queryParameters": [],
    "request": null,
    "response": null,
    "errorResponses": [
      {
        "name": "DeleteVersionPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not delete the Version.",
        "parameters": [
          "thirdPartyApplicationRid",
          "versionVersion"
        ]
      }
    ]
  }
}
```
