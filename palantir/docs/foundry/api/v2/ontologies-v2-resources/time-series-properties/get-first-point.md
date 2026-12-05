---
title: "Get First Point"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/time-series-properties/get-first-point/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get First Point

`GET /api/v2/ontologies/{ontology}/objects/{objectType}/{primaryKey}/timeseries/{property}/firstPoint`

Operation: `v2.getFirstPoint`

Get the first point of a time series property.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getFirstPoint",
    "path": "/api/v2/ontologies/{ontology}/objects/{objectType}/{primaryKey}/timeseries/{property}/firstPoint",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Get the first point of a time series property.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.\n",
    "scopes": [
      {
        "name": "api:ontologies-read"
      }
    ],
    "pathParameters": [
      {
        "name": "ontology",
        "description": "The API name or RID of the Ontology. To find the API name or RID, use the **List Ontologies** endpoint or\ncheck the **Ontology Manager**.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "palantir",
        "children": []
      },
      {
        "name": "objectType",
        "description": "The API name of the object type. To find the API name, use the **List object types** endpoint or\ncheck the **Ontology Manager**.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "employee",
        "children": []
      },
      {
        "name": "primaryKey",
        "description": "The primary key of the object with the time series property.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "50030",
        "children": []
      },
      {
        "name": "property",
        "description": "The API name of the time series property. To find the API name for your time series property,\ncheck the **Ontology Manager** or use the **Get object type** endpoint.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "performance",
        "children": []
      }
    ],
    "queryParameters": [
      {
        "name": "sdkPackageRid",
        "description": "The package rid of the generated SDK.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": false,
        "format": {
          "type": "stringFormat",
          "stringFormat": {}
        },
        "example": "",
        "children": []
      },
      {
        "name": "sdkVersion",
        "description": "The version of the generated SDK.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": false,
        "format": null,
        "example": "",
        "children": []
      }
    ],
    "request": null,
    "response": {
      "body": {
        "name": "TimeSeriesPoint",
        "description": "Success response.",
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
            "name": "time",
            "description": "An ISO 8601 timestamp",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": {
              "type": "dateTimeFormat",
              "dateTimeFormat": {}
            },
            "example": "",
            "children": []
          },
          {
            "name": "value",
            "description": "An object which is either an enum String or a double number.",
            "generalDescription": null,
            "type": {
              "type": "anyType",
              "anyType": {}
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
