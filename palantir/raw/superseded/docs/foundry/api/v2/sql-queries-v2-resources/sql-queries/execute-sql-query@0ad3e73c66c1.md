---
title: "Execute Sql Query"
source_url: "https://www.palantir.com/docs/foundry/api/v2/sql-queries-v2-resources/sql-queries/execute-sql-query/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Execute Sql Query

`POST /api/v2/sqlQueries/execute`

Operation: `v2.executeSqlQuery`

Executes a new query. Only the user that invoked the query can operate on the query. The size of query
results are limited by default to 1 million rows. Contact your Palantir representative to discuss limit
increases.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:sql-queries-execute`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.executeSqlQuery",
    "path": "/api/v2/sqlQueries/execute",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Executes a new query. Only the user that invoked the query can operate on the query. The size of query\nresults are limited by default to 1 million rows. Contact your Palantir representative to discuss limit\nincreases.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:sql-queries-execute`.\n",
    "scopes": [
      {
        "name": "api:sql-queries-execute"
      }
    ],
    "pathParameters": [],
    "queryParameters": [],
    "request": {
      "body": {
        "name": "ExecuteSqlQueryRequest",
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
            "name": "query",
            "description": "The SQL query to execute. Queries should conform to the\n[Spark SQL dialect](https://spark.apache.org/docs/latest/sql-ref.html). This supports SELECT\nqueries only. Datasets can be referenced in SQL queries by path or by RID. See the \n[documentation](https://www.palantir.com/docs/foundry/analytics-connectivity/odbc-jdbc-drivers/#use-sql-to-query-foundry-datasets)\nfor more details.\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "SELECT * FROM `/Path/To/Dataset`",
            "children": []
          },
          {
            "name": "fallbackBranchIds",
            "description": "The list of branch ids to use as fallbacks if the query fails to execute on the primary branch. If a\nis not explicitly provided in the SQL query, the resource will be queried on the first fallback branch\nprovided that exists. If no fallback branches are provided the default branch is used. This is\n`master` for most enrollments.\n",
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "BranchName",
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
                "name": "BranchName",
                "description": "The name of a Branch.\n",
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
            "name": "serializationFormat",
            "description": "The format used to serialize query results. If not specified, defaults to `ARROW`.\n",
            "generalDescription": null,
            "type": {
              "type": "enumType",
              "enumType": {
                "items": [
                  "ARROW",
                  "CSV"
                ]
              }
            },
            "required": false,
            "format": null,
            "example": "CSV",
            "children": []
          }
        ]
      },
      "example": "{\"fallbackBranchIds\":[\"master\"],\"serializationFormat\":\"CSV\",\"query\":\"SELECT * FROM `/Path/To/Dataset`\"}"
    },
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
        "name": "ColumnTypesNotSupported",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The query result contains column types that are not supported by the requested serialization format.\n",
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
        "name": "QueryParseError",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The query cannot be parsed.\n",
        "parameters": [
          "errorMessage"
        ]
      },
      {
        "name": "QueryCanceled",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The query was canceled.\n",
        "parameters": []
      },
      {
        "name": "QueryPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "The provided token does not have permission to access the given query.\n",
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
        "name": "QueryRunning",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The query is running.\n",
        "parameters": []
      },
      {
        "name": "ExecuteSqlQueryPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not execute the SqlQuery.",
        "parameters": []
      }
    ]
  }
}
```
