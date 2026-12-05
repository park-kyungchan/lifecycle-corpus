---
title: "Cancel Sql Query"
source_url: "https://www.palantir.com/docs/foundry/api/v2/sql-queries-v2-resources/sql-queries/cancel-sql-query/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Cancel Sql Query

`POST /api/v2/sqlQueries/{sqlQueryId}/cancel`

Operation: `v2.cancelSqlQuery`

Cancels a query. If the query is no longer running this is effectively a no-op.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:sql-queries-execute`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.cancelSqlQuery",
    "path": "/api/v2/sqlQueries/{sqlQueryId}/cancel",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Cancels a query. If the query is no longer running this is effectively a no-op.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:sql-queries-execute`.\n",
    "scopes": [
      {
        "name": "api:sql-queries-execute"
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
    "response": null,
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
        "name": "CancelSqlQueryPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not cancel the SqlQuery.",
        "parameters": []
      }
    ]
  }
}
```
