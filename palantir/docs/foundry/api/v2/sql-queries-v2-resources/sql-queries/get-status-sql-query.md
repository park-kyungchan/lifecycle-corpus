---
title: "Get Status Sql Query"
source_url: "https://www.palantir.com/docs/foundry/api/v2/sql-queries-v2-resources/sql-queries/get-status-sql-query/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Status Sql Query

`GET /api/v2/sqlQueries/{sqlQueryId}/getStatus`

Operation: `v2.getStatusSqlQuery`

Gets the status of a query.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:sql-queries-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getStatusSqlQuery",
    "path": "/api/v2/sqlQueries/{sqlQueryId}/getStatus",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Gets the status of a query.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:sql-queries-read`.\n",
    "scopes": [
      {
        "name": "api:sql-queries-read"
      }
    ],
    "pathParameters": [
      {
        "name": "sqlQueryId",
        "description": "The unique identifier for a query. Note that query IDs are not URL-safe and must be URL-encoded when used in API endpoints.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "OikKBfqBaWRjOGQ3YTJkNzMtYjhiZi00ZDMzLTlkOWMtOGQzOW",
        "children": []
      }
    ],
    "queryParameters": [],
    "request": null,
    "response": {
      "body": {
        "name": "QueryStatus",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "unionType",
          "unionType": {
            "subTypes": {
              "running": {
                "type": "objectType",
                "objectType": {}
              },
              "canceled": {
                "type": "objectType",
                "objectType": {}
              },
              "failed": {
                "type": "objectType",
                "objectType": {}
              },
              "succeeded": {
                "type": "objectType",
                "objectType": {}
              }
            }
          }
        },
        "required": true,
        "format": null,
        "example": "",
        "children": [
          {
            "name": "running",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": false,
            "format": null,
            "example": null,
            "children": [
              {
                "name": "queryId",
                "description": "The identifier of a SQL Query.",
                "generalDescription": null,
                "type": {
                  "type": "stringType",
                  "stringType": {}
                },
                "required": true,
                "format": null,
                "example": "OikKBfqBaWRjOGQ3YTJkNzMtYjhiZi00ZDMzLTlkOWMtOGQzOW",
                "children": []
              }
            ]
          },
          {
            "name": "canceled",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": false,
            "format": null,
            "example": null,
            "children": []
          },
          {
            "name": "failed",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": false,
            "format": null,
            "example": null,
            "children": [
              {
                "name": "errorMessage",
                "description": "An error message describing why the query failed.\n",
                "generalDescription": null,
                "type": {
                  "type": "stringType",
                  "stringType": {}
                },
                "required": true,
                "format": null,
                "example": "Failed to execute SQL query",
                "children": []
              }
            ]
          },
          {
            "name": "succeeded",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": false,
            "format": null,
            "example": null,
            "children": [
              {
                "name": "queryId",
                "description": "The identifier of a SQL Query.",
                "generalDescription": null,
                "type": {
                  "type": "stringType",
                  "stringType": {}
                },
                "required": true,
                "format": null,
                "example": "OikKBfqBaWRjOGQ3YTJkNzMtYjhiZi00ZDMzLTlkOWMtOGQzOW",
                "children": []
              }
            ]
          }
        ]
      },
      "example": ""
    },
    "errorResponses": [
      {
        "name": "QueryPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The provided token does not have permission to access the given query.\n",
        "parameters": []
      },
      {
        "name": "QueryCanceled",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The query was canceled.\n",
        "parameters": []
      },
      {
        "name": "QueryFailed",
        "errorCode": "INTERNAL",
        "description": "The query failed.\n",
        "parameters": [
          "errorMessage"
        ]
      },
      {
        "name": "QueryParseError",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The query cannot be parsed.\n",
        "parameters": [
          "errorMessage"
        ]
      },
      {
        "name": "QueryRunning",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The query is running.\n",
        "parameters": []
      },
      {
        "name": "ReadQueryInputsPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The provided token does not have permission to access the inputs to the query.\n",
        "parameters": [
          "rids"
        ]
      },
      {
        "name": "GetStatusSqlQueryPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not getStatus the SqlQuery.",
        "parameters": []
      }
    ]
  }
}
```
