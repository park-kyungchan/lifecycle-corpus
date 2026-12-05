---
title: "Get Cbac Banner"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/cbac-banners/get-cbac-banner/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Cbac Banner

`GET /api/v2/admin/cbacBanner`

Operation: `v2.getCbacBanner`

Returns a classification banner string and colors for the given set of marking IDs.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getCbacBanner",
    "path": "/api/v2/admin/cbacBanner",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Returns a classification banner string and colors for the given set of marking IDs.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.\n",
    "scopes": [
      {
        "name": "api:admin-read"
      }
    ],
    "pathParameters": [],
    "queryParameters": [
      {
        "name": "displayType",
        "description": "The display type of the banner. Defaults to `PORTION_MARKING`. `BANNER_LINE` is a long classification\nstring used in the header of a document; `PORTION_MARKING` is a short classification string used for\nindividual paragraphs.\n",
        "generalDescription": null,
        "type": {
          "type": "enumType",
          "enumType": {
            "items": [
              "BANNER_LINE",
              "PORTION_MARKING"
            ]
          }
        },
        "required": false,
        "format": null,
        "example": "PORTION_MARKING",
        "children": []
      },
      {
        "name": "markingIds",
        "description": "The marking IDs for which to generate a banner. Duplicate marking IDs are ignored. Marking IDs that\nthe current CBAC configuration does not recognize are ignored and omitted from the `markings` response.\n",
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
        "example": "[\"MTS\",\"MNF\"]",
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
    ],
    "request": null,
    "response": {
      "body": {
        "name": "CbacBanner",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"markings\":[\"MTS\",\"MNF\"],\"backgroundColors\":[\"#0F4B8F\"],\"classificationString\":\"MTS//MNF\",\"textColor\":\"#FFFFFF\"}",
        "children": [
          {
            "name": "classificationString",
            "description": "The formatted classification string for the requested markings and display type.",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "MTS//MNF",
            "children": []
          },
          {
            "name": "markings",
            "description": "The marking IDs that the banner represents, with duplicates removed. Marking IDs that the current\nCBAC configuration does not recognize are omitted. The order is unspecified.\n",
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
            "example": "[\"MTS\",\"MNF\"]",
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
            "name": "textColor",
            "description": "The color to use for the banner text.\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "#FFFFFF",
            "children": []
          },
          {
            "name": "backgroundColors",
            "description": "The background colors to use when displaying the banner. The list currently contains a single color,\nwhich should be used as a solid background. If more than one color is returned, use the first.\n",
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "Color",
                "listItemType": {
                  "type": "stringType",
                  "stringType": {}
                }
              }
            },
            "required": false,
            "format": null,
            "example": "[\"#0F4B8F\"]",
            "children": [
              {
                "name": "Color",
                "description": "The hex value of a color.",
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
      "example": "{\"markings\":[\"MTS\",\"MNF\"],\"backgroundColors\":[\"#0F4B8F\"],\"classificationString\":\"MTS//MNF\",\"textColor\":\"#FFFFFF\"}"
    },
    "errorResponses": [
      {
        "name": "GetCbacBannerPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The provided token does not have permission to get the CBAC banner for the markings.",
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
        "name": "UnknownClassificationBannerDisplayType",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The provided classification banner display type is not recognized.",
        "parameters": [
          "displayType"
        ]
      },
      {
        "name": "CbacBannerNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given CbacBanner could not be found.",
        "parameters": []
      }
    ]
  }
}
```
