---
title: "Upload Version"
source_url: "https://www.palantir.com/docs/foundry/api/v2/third-party-applications-v2-resources/versions/upload-version/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Upload Version

`POST /api/v2/thirdPartyApplications/{thirdPartyApplicationRid}/website/versions/upload`

Operation: `v2.uploadVersion`

Upload a new version of the Website.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `third-party-application:deploy-application-website`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.uploadVersion",
    "path": "/api/v2/thirdPartyApplications/{thirdPartyApplicationRid}/website/versions/upload",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Upload a new version of the Website.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `third-party-application:deploy-application-website`.\n",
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
      }
    ],
    "queryParameters": [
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
        "example": "",
        "children": []
      }
    ],
    "request": {
      "body": {
        "name": "body",
        "description": "The zip file that contains the contents of your application. For more information, \nrefer to the [documentation](/docs/foundry/ontology-sdk/deploy-osdk-application-on-foundry/) user documentation.\n",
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
      "example": null
    },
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
        "name": "UploadVersionPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not upload the Version.",
        "parameters": [
          "thirdPartyApplicationRid"
        ]
      }
    ]
  }
}
```
