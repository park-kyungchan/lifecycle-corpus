---
title: "Get Transformation Job Status"
source_url: "https://www.palantir.com/docs/foundry/api/v2/media-sets-v2-resources/media-sets/get-transformation-job-status/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Transformation Job Status

`GET /api/v2/mediasets/{mediaSetRid}/items/{mediaItemRid}/transformationJobs/{transformationJobId}`

Operation: `v2.getTransformationJobStatus`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Gets the status of a transformation job.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-transform`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getTransformationJobStatus",
    "path": "/api/v2/mediasets/{mediaSetRid}/items/{mediaItemRid}/transformationJobs/{transformationJobId}",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nGets the status of a transformation job.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:mediasets-transform`.\n",
    "scopes": [
      {
        "name": "api:mediasets-transform"
      }
    ],
    "pathParameters": [
      {
        "name": "mediaSetRid",
        "description": "The RID of the media set.\n",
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
        "example": "",
        "children": []
      },
      {
        "name": "mediaItemRid",
        "description": "The RID of the media item.\n",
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
        "example": "",
        "children": []
      },
      {
        "name": "transformationJobId",
        "description": "The ID of the transformation job.\n",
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
    "queryParameters": [
      {
        "name": "preview",
        "description": "A boolean flag that, when set to true, enables the use of beta features in preview mode.\n",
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
        "name": "GetTransformationJobStatusResponse",
        "description": "The status of the transformation job.",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "",
        "children": [
          {
            "name": "status",
            "description": "The status of a transformation job.",
            "generalDescription": null,
            "type": {
              "type": "enumType",
              "enumType": {
                "items": [
                  "PENDING",
                  "FAILED",
                  "SUCCESSFUL"
                ]
              }
            },
            "required": true,
            "format": null,
            "example": "",
            "children": []
          },
          {
            "name": "jobId",
            "description": "An identifier for a media item transformation job.\n",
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
      "example": ""
    },
    "errorResponses": []
  }
}
```
