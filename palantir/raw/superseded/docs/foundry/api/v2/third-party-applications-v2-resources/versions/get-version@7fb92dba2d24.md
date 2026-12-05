---
title: "Get Version"
source_url: "https://www.palantir.com/docs/foundry/api/v2/third-party-applications-v2-resources/versions/get-version/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Version

`GET /api/v2/thirdPartyApplications/{thirdPartyApplicationRid}/website/versions/{versionVersion}`

Operation: `v2.getVersion`

Get the Version with the specified version.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `third-party-application:deploy-application-website`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getVersion",
    "path": "/api/v2/thirdPartyApplications/{thirdPartyApplicationRid}/website/versions/{versionVersion}",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Get the Version with the specified version.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `third-party-application:deploy-application-website`.\n",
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
    "response": {
      "body": {
        "name": "Version",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"version\":\"1.2.0\"}",
        "children": [
          {
            "name": "version",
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
        ]
      },
      "example": "{\"version\":\"1.2.0\"}"
    },
    "errorResponses": [
      {
        "name": "VersionNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Version could not be found.",
        "parameters": [
          "thirdPartyApplicationRid",
          "versionVersion"
        ]
      }
    ]
  }
}
```
