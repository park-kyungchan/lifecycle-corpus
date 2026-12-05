---
title: "Get Results Sql Query"
source_url: "https://www.palantir.com/docs/foundry/api/v2/sql-queries-v2-resources/sql-queries/get-results-sql-query/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Results Sql Query

`GET /api/v2/sqlQueries/{sqlQueryId}/getResults`

Operation: `v2.getResultsSqlQuery`

Gets the results of a query. Results are returned in the `serializationFormat` specified at execute time
(defaulting to [Apache Arrow](https://arrow.apache.org/) if no format is provided).

This endpoint implements long polling and requests will time out after one minute. They can be safely
retried while the query is still running.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:sql-queries-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getResultsSqlQuery",
    "path": "/api/v2/sqlQueries/{sqlQueryId}/getResults",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Gets the results of a query. Results are returned in the `serializationFormat` specified at execute time\n(defaulting to [Apache Arrow](https://arrow.apache.org/) if no format is provided).\n\nThis endpoint implements long polling and requests will time out after one minute. They can be safely\nretried while the query is still running.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:sql-queries-read`.\n",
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
        "name": "body",
        "description": null,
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
      "example": ""
    },
    "errorResponses": [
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
        "name": "QueryPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The provided token does not have permission to access the given query.\n",
        "parameters": []
      },
      {
        "name": "GetResultsSqlQueryPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not getResults the SqlQuery.",
        "parameters": []
      }
    ]
  }
}
```
