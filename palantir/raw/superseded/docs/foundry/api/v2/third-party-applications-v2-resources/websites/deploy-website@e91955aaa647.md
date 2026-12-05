---
title: "Deploy Website"
source_url: "https://www.palantir.com/docs/foundry/api/v2/third-party-applications-v2-resources/websites/deploy-website/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Deploy Website

`POST /api/v2/thirdPartyApplications/{thirdPartyApplicationRid}/website/deploy`

Operation: `v2.deployWebsite`

Deploy a version of the Website.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `third-party-application:deploy-application-website`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.deployWebsite",
    "path": "/api/v2/thirdPartyApplications/{thirdPartyApplicationRid}/website/deploy",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Deploy a version of the Website.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `third-party-application:deploy-application-website`.\n",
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
    "queryParameters": [],
    "request": {
      "body": {
        "name": "DeployWebsiteRequest",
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
        ]
      },
      "example": "{\"version\":\"1.2.0\"}"
    },
    "response": {
      "body": {
        "name": "Website",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"subdomains\":[\"myapp.example.com\"],\"deployedVersion\":\"1.2.0\"}",
        "children": [
          {
            "name": "deployedVersion",
            "description": "The version of the Website that is currently deployed.",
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
            "name": "subdomains",
            "description": "The subdomains from which the Website is currently served.",
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "Subdomain",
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
                "name": "Subdomain",
                "description": "A subdomain from which a website is served.",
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
      "example": "{\"subdomains\":[\"myapp.example.com\"],\"deployedVersion\":\"1.2.0\"}"
    },
    "errorResponses": [
      {
        "name": "DeployWebsitePermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not deploy the Website.",
        "parameters": [
          "thirdPartyApplicationRid"
        ]
      }
    ]
  }
}
```
