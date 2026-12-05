---
title: "Create Table Import"
source_url: "https://www.palantir.com/docs/foundry/api/v2/connectivity-v2-resources/table-imports/create-table-import/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Table Import

`POST /api/v2/connectivity/connections/{connectionRid}/tableImports`

Operation: `v2.createTableImport`

Creates a new TableImport.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-table-import-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.createTableImport",
    "path": "/api/v2/connectivity/connections/{connectionRid}/tableImports",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Creates a new TableImport.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-table-import-write`.\n",
    "scopes": [
      {
        "name": "api:connectivity-table-import-write"
      }
    ],
    "pathParameters": [
      {
        "name": "connectionRid",
        "description": "The Resource Identifier (RID) of a Connection (also known as a source).\n",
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
        "example": "ri.magritte..source.c078b71b-92f9-41b6-b0df-3760f411120b",
        "children": []
      }
    ],
    "queryParameters": [],
    "request": {
      "body": {
        "name": "CreateTableImportRequest",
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
            "name": "datasetRid",
            "description": "The RID of the output dataset. Can not be modified after the table import is created.",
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
            "example": "ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da",
            "children": []
          },
          {
            "name": "importMode",
            "description": "Import mode governs how data is read from an external system, and written into a Foundry dataset. \n\nSNAPSHOT: Defines a new dataset state consisting only of data from a particular import execution.\nAPPEND: Purely additive and yields data from previous import executions in addition to newly added data.\n",
            "generalDescription": null,
            "type": {
              "type": "enumType",
              "enumType": {
                "items": [
                  "SNAPSHOT",
                  "APPEND"
                ]
              }
            },
            "required": true,
            "format": null,
            "example": "SNAPSHOT",
            "children": []
          },
          {
            "name": "displayName",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "My table import",
            "children": []
          },
          {
            "name": "allowSchemaChanges",
            "description": "Allow the TableImport to succeed if the schema of imported rows does not match the existing dataset's schema. Defaults to false for new table imports.",
            "generalDescription": null,
            "type": {
              "type": "booleanType",
              "booleanType": {}
            },
            "required": false,
            "format": null,
            "example": "true",
            "children": []
          },
          {
            "name": "branchName",
            "description": "The branch name in the output dataset that will contain the imported data. Defaults to `master` for most enrollments. Can not be modified after the table import is created.",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": null,
            "example": "master",
            "children": []
          },
          {
            "name": "config",
            "description": "The import configuration for a specific [connector type](/docs/foundry/data-integration/source-type-overview).\n",
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "databricksImportConfig": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "jdbcImportConfig": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "microsoftSqlServerImportConfig": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "postgreSqlImportConfig": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "microsoftAccessImportConfig": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "snowflakeImportConfig": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "oracleImportConfig": {
                    "type": "objectType",
                    "objectType": {}
                  }
                }
              }
            },
            "required": true,
            "format": null,
            "example": "{\"type\":\"jdbcImportConfig\",\"query\":\"SELECT * FROM table\"}",
            "children": [
              {
                "name": "databricksImportConfig",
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
                    "name": "initialIncrementalState",
                    "description": "The incremental configuration for a table import enables append-style transactions from the same table without duplication of data.\nYou must provide a monotonically increasing column such as a timestamp or id and an initial value for this column. \nAn incremental table import will import rows where the value is greater than the largest already imported.\n\nYou can use the '?' character to reference the incremental state value when constructing your query. \nNormally this would be used in a WHERE clause or similar filter applied in order to only sync data with an incremental column value \nlarger than the previously observed maximum value stored in the incremental state.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "stringColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "dateColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "integerColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "timestampColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "longColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "decimalColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "stringColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a string data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myStringColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the string column to reference in the query.\n",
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
                      {
                        "name": "dateColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a date type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myDateColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the date column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "dateFormat",
                              "dateFormat": {}
                            },
                            "example": "2024-12-31",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "integerColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a numeric integer datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the integer column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "integerType",
                              "integerType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "1",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "timestampColumnInitialIncrementalState",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myTimeColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the timestamp column in UTC to reference in the query.\n",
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
                            "example": "2020-09-30T14:30:00Z",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "longColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a numeric long datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the long column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "longFormat",
                              "longFormat": {}
                            },
                            "example": "1000",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "decimalColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a decimal data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myPriceColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the decimal column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "decimalFormat",
                              "decimalFormat": {}
                            },
                            "example": "3.25",
                            "children": []
                          }
                        ]
                      }
                    ]
                  },
                  {
                    "name": "query",
                    "description": "A single SQL query can be executed per sync, which should output a data table \nand avoid operations like invoking stored procedures. \nThe query results are saved to the output dataset in Foundry.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "SELECT * FROM table",
                    "children": []
                  }
                ]
              },
              {
                "name": "jdbcImportConfig",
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
                    "name": "initialIncrementalState",
                    "description": "The incremental configuration for a table import enables append-style transactions from the same table without duplication of data.\nYou must provide a monotonically increasing column such as a timestamp or id and an initial value for this column. \nAn incremental table import will import rows where the value is greater than the largest already imported.\n\nYou can use the '?' character to reference the incremental state value when constructing your query. \nNormally this would be used in a WHERE clause or similar filter applied in order to only sync data with an incremental column value \nlarger than the previously observed maximum value stored in the incremental state.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "stringColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "dateColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "integerColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "timestampColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "longColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "decimalColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "stringColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a string data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myStringColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the string column to reference in the query.\n",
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
                      {
                        "name": "dateColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a date type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myDateColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the date column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "dateFormat",
                              "dateFormat": {}
                            },
                            "example": "2024-12-31",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "integerColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a numeric integer datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the integer column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "integerType",
                              "integerType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "1",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "timestampColumnInitialIncrementalState",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myTimeColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the timestamp column in UTC to reference in the query.\n",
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
                            "example": "2020-09-30T14:30:00Z",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "longColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a numeric long datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the long column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "longFormat",
                              "longFormat": {}
                            },
                            "example": "1000",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "decimalColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a decimal data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myPriceColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the decimal column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "decimalFormat",
                              "decimalFormat": {}
                            },
                            "example": "3.25",
                            "children": []
                          }
                        ]
                      }
                    ]
                  },
                  {
                    "name": "query",
                    "description": "A single SQL query can be executed per sync, which should output a data table \nand avoid operations like invoking stored procedures. \nThe query results are saved to the output dataset in Foundry.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "SELECT * FROM table",
                    "children": []
                  }
                ]
              },
              {
                "name": "microsoftSqlServerImportConfig",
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
                    "name": "initialIncrementalState",
                    "description": "The incremental configuration for a table import enables append-style transactions from the same table without duplication of data.\nYou must provide a monotonically increasing column such as a timestamp or id and an initial value for this column. \nAn incremental table import will import rows where the value is greater than the largest already imported.\n\nYou can use the '?' character to reference the incremental state value when constructing your query. \nNormally this would be used in a WHERE clause or similar filter applied in order to only sync data with an incremental column value \nlarger than the previously observed maximum value stored in the incremental state.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "stringColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "dateColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "integerColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "timestampColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "longColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "decimalColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "stringColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a string data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myStringColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the string column to reference in the query.\n",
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
                      {
                        "name": "dateColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a date type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myDateColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the date column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "dateFormat",
                              "dateFormat": {}
                            },
                            "example": "2024-12-31",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "integerColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a numeric integer datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the integer column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "integerType",
                              "integerType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "1",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "timestampColumnInitialIncrementalState",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myTimeColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the timestamp column in UTC to reference in the query.\n",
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
                            "example": "2020-09-30T14:30:00Z",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "longColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a numeric long datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the long column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "longFormat",
                              "longFormat": {}
                            },
                            "example": "1000",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "decimalColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a decimal data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myPriceColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the decimal column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "decimalFormat",
                              "decimalFormat": {}
                            },
                            "example": "3.25",
                            "children": []
                          }
                        ]
                      }
                    ]
                  },
                  {
                    "name": "query",
                    "description": "A single SQL query can be executed per sync, which should output a data table \nand avoid operations like invoking stored procedures. \nThe query results are saved to the output dataset in Foundry.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "SELECT * FROM table",
                    "children": []
                  }
                ]
              },
              {
                "name": "postgreSqlImportConfig",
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
                    "name": "initialIncrementalState",
                    "description": "The incremental configuration for a table import enables append-style transactions from the same table without duplication of data.\nYou must provide a monotonically increasing column such as a timestamp or id and an initial value for this column. \nAn incremental table import will import rows where the value is greater than the largest already imported.\n\nYou can use the '?' character to reference the incremental state value when constructing your query. \nNormally this would be used in a WHERE clause or similar filter applied in order to only sync data with an incremental column value \nlarger than the previously observed maximum value stored in the incremental state.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "stringColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "dateColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "integerColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "timestampColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "longColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "decimalColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "stringColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a string data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myStringColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the string column to reference in the query.\n",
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
                      {
                        "name": "dateColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a date type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myDateColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the date column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "dateFormat",
                              "dateFormat": {}
                            },
                            "example": "2024-12-31",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "integerColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a numeric integer datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the integer column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "integerType",
                              "integerType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "1",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "timestampColumnInitialIncrementalState",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myTimeColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the timestamp column in UTC to reference in the query.\n",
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
                            "example": "2020-09-30T14:30:00Z",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "longColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a numeric long datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the long column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "longFormat",
                              "longFormat": {}
                            },
                            "example": "1000",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "decimalColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a decimal data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myPriceColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the decimal column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "decimalFormat",
                              "decimalFormat": {}
                            },
                            "example": "3.25",
                            "children": []
                          }
                        ]
                      }
                    ]
                  },
                  {
                    "name": "query",
                    "description": "A single SQL query can be executed per sync, which should output a data table \nand avoid operations like invoking stored procedures. \nThe query results are saved to the output dataset in Foundry.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "SELECT * FROM table",
                    "children": []
                  }
                ]
              },
              {
                "name": "microsoftAccessImportConfig",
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
                    "name": "initialIncrementalState",
                    "description": "The incremental configuration for a table import enables append-style transactions from the same table without duplication of data.\nYou must provide a monotonically increasing column such as a timestamp or id and an initial value for this column. \nAn incremental table import will import rows where the value is greater than the largest already imported.\n\nYou can use the '?' character to reference the incremental state value when constructing your query. \nNormally this would be used in a WHERE clause or similar filter applied in order to only sync data with an incremental column value \nlarger than the previously observed maximum value stored in the incremental state.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "stringColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "dateColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "integerColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "timestampColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "longColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "decimalColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "stringColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a string data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myStringColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the string column to reference in the query.\n",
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
                      {
                        "name": "dateColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a date type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myDateColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the date column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "dateFormat",
                              "dateFormat": {}
                            },
                            "example": "2024-12-31",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "integerColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a numeric integer datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the integer column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "integerType",
                              "integerType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "1",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "timestampColumnInitialIncrementalState",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myTimeColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the timestamp column in UTC to reference in the query.\n",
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
                            "example": "2020-09-30T14:30:00Z",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "longColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a numeric long datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the long column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "longFormat",
                              "longFormat": {}
                            },
                            "example": "1000",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "decimalColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a decimal data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myPriceColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the decimal column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "decimalFormat",
                              "decimalFormat": {}
                            },
                            "example": "3.25",
                            "children": []
                          }
                        ]
                      }
                    ]
                  },
                  {
                    "name": "query",
                    "description": "A single SQL query can be executed per sync, which should output a data table \nand avoid operations like invoking stored procedures. \nThe query results are saved to the output dataset in Foundry.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "SELECT * FROM table",
                    "children": []
                  }
                ]
              },
              {
                "name": "snowflakeImportConfig",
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
                    "name": "initialIncrementalState",
                    "description": "The incremental configuration for a table import enables append-style transactions from the same table without duplication of data.\nYou must provide a monotonically increasing column such as a timestamp or id and an initial value for this column. \nAn incremental table import will import rows where the value is greater than the largest already imported.\n\nYou can use the '?' character to reference the incremental state value when constructing your query. \nNormally this would be used in a WHERE clause or similar filter applied in order to only sync data with an incremental column value \nlarger than the previously observed maximum value stored in the incremental state.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "stringColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "dateColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "integerColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "timestampColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "longColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "decimalColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "stringColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a string data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myStringColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the string column to reference in the query.\n",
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
                      {
                        "name": "dateColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a date type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myDateColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the date column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "dateFormat",
                              "dateFormat": {}
                            },
                            "example": "2024-12-31",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "integerColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a numeric integer datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the integer column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "integerType",
                              "integerType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "1",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "timestampColumnInitialIncrementalState",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myTimeColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the timestamp column in UTC to reference in the query.\n",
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
                            "example": "2020-09-30T14:30:00Z",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "longColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a numeric long datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the long column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "longFormat",
                              "longFormat": {}
                            },
                            "example": "1000",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "decimalColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a decimal data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myPriceColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the decimal column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "decimalFormat",
                              "decimalFormat": {}
                            },
                            "example": "3.25",
                            "children": []
                          }
                        ]
                      }
                    ]
                  },
                  {
                    "name": "query",
                    "description": "A single SQL query can be executed per sync, which should output a data table \nand avoid operations like invoking stored procedures. \nThe query results are saved to the output dataset in Foundry.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "SELECT * FROM table",
                    "children": []
                  }
                ]
              },
              {
                "name": "oracleImportConfig",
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
                    "name": "initialIncrementalState",
                    "description": "The incremental configuration for a table import enables append-style transactions from the same table without duplication of data.\nYou must provide a monotonically increasing column such as a timestamp or id and an initial value for this column. \nAn incremental table import will import rows where the value is greater than the largest already imported.\n\nYou can use the '?' character to reference the incremental state value when constructing your query. \nNormally this would be used in a WHERE clause or similar filter applied in order to only sync data with an incremental column value \nlarger than the previously observed maximum value stored in the incremental state.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "stringColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "dateColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "integerColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "timestampColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "longColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "decimalColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "stringColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a string data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myStringColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the string column to reference in the query.\n",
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
                      {
                        "name": "dateColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a date type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myDateColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the date column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "dateFormat",
                              "dateFormat": {}
                            },
                            "example": "2024-12-31",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "integerColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a numeric integer datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the integer column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "integerType",
                              "integerType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "1",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "timestampColumnInitialIncrementalState",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myTimeColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the timestamp column in UTC to reference in the query.\n",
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
                            "example": "2020-09-30T14:30:00Z",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "longColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a numeric long datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the long column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "longFormat",
                              "longFormat": {}
                            },
                            "example": "1000",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "decimalColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a decimal data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myPriceColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the decimal column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "decimalFormat",
                              "decimalFormat": {}
                            },
                            "example": "3.25",
                            "children": []
                          }
                        ]
                      }
                    ]
                  },
                  {
                    "name": "query",
                    "description": "A single SQL query can be executed per sync, which should output a data table \nand avoid operations like invoking stored procedures. \nThe query results are saved to the output dataset in Foundry.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "SELECT * FROM table",
                    "children": []
                  }
                ]
              }
            ]
          }
        ]
      },
      "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"importMode\":\"SNAPSHOT\",\"displayName\":\"My table import\",\"allowSchemaChanges\":true,\"branchName\":\"master\",\"config\":{\"type\":\"jdbcImportConfig\",\"query\":\"SELECT * FROM table\"}}"
    },
    "response": {
      "body": {
        "name": "TableImport",
        "description": "The created TableImport",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"importMode\":\"SNAPSHOT\",\"displayName\":\"My table import\",\"allowSchemaChanges\":true,\"connectionRid\":\"ri.magritte..source.c078b71b-92f9-41b6-b0df-3760f411120b\",\"branchName\":\"master\",\"rid\":\"ri.magritte..extract.27bb4f2b-63b8-44b8-a579-4e2bd65ba158\",\"config\":{\"type\":\"jdbcImportConfig\",\"query\":\"SELECT * FROM table\"}}",
        "children": [
          {
            "name": "rid",
            "description": "The Resource Identifier (RID) of a TableImport (also known as a batch sync).\n",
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
            "example": "ri.magritte..extract.27bb4f2b-63b8-44b8-a579-4e2bd65ba158",
            "children": []
          },
          {
            "name": "connectionRid",
            "description": "The RID of the Connection (also known as a source) that the Table Import uses to import data.",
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
            "example": "ri.magritte..source.c078b71b-92f9-41b6-b0df-3760f411120b",
            "children": []
          },
          {
            "name": "datasetRid",
            "description": "The RID of the output dataset. Can not be modified after the table import is created.",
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
            "example": "ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da",
            "children": []
          },
          {
            "name": "branchName",
            "description": "The branch name in the output dataset that will contain the imported data. Defaults to `master` for most enrollments. Can not be modified after the table import is created.",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": false,
            "format": null,
            "example": "master",
            "children": []
          },
          {
            "name": "displayName",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "My table import",
            "children": []
          },
          {
            "name": "importMode",
            "description": "Import mode governs how data is read from an external system, and written into a Foundry dataset. \n\nSNAPSHOT: Defines a new dataset state consisting only of data from a particular import execution.\nAPPEND: Purely additive and yields data from previous import executions in addition to newly added data.\n",
            "generalDescription": null,
            "type": {
              "type": "enumType",
              "enumType": {
                "items": [
                  "SNAPSHOT",
                  "APPEND"
                ]
              }
            },
            "required": true,
            "format": null,
            "example": "SNAPSHOT",
            "children": []
          },
          {
            "name": "allowSchemaChanges",
            "description": "Allow the TableImport to succeed if the schema of imported rows does not match the existing dataset's schema. Defaults to false for new table imports.",
            "generalDescription": null,
            "type": {
              "type": "booleanType",
              "booleanType": {}
            },
            "required": true,
            "format": null,
            "example": "true",
            "children": []
          },
          {
            "name": "config",
            "description": "The import configuration for a specific [connector type](/docs/foundry/data-integration/source-type-overview).\n",
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "databricksImportConfig": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "jdbcImportConfig": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "microsoftSqlServerImportConfig": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "postgreSqlImportConfig": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "microsoftAccessImportConfig": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "snowflakeImportConfig": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "oracleImportConfig": {
                    "type": "objectType",
                    "objectType": {}
                  }
                }
              }
            },
            "required": true,
            "format": null,
            "example": "{\"type\":\"jdbcImportConfig\",\"query\":\"SELECT * FROM table\"}",
            "children": [
              {
                "name": "databricksImportConfig",
                "description": "The table import configuration for a [Databricks connection](/docs/foundry/available-connectors/databricks).\n",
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
                    "name": "query",
                    "description": "A single SQL query can be executed per sync, which should output a data table \nand avoid operations like invoking stored procedures. \nThe query results are saved to the output dataset in Foundry.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "SELECT * FROM table",
                    "children": []
                  },
                  {
                    "name": "initialIncrementalState",
                    "description": "The incremental configuration for a table import enables append-style transactions from the same table without duplication of data.\nYou must provide a monotonically increasing column such as a timestamp or id and an initial value for this column. \nAn incremental table import will import rows where the value is greater than the largest already imported.\n\nYou can use the '?' character to reference the incremental state value when constructing your query. \nNormally this would be used in a WHERE clause or similar filter applied in order to only sync data with an incremental column value \nlarger than the previously observed maximum value stored in the incremental state.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "stringColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "dateColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "integerColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "timestampColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "longColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "decimalColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "stringColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a string data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myStringColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the string column to reference in the query.\n",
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
                      {
                        "name": "dateColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a date type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myDateColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the date column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "dateFormat",
                              "dateFormat": {}
                            },
                            "example": "2024-12-31",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "integerColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a numeric integer datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the integer column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "integerType",
                              "integerType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "1",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "timestampColumnInitialIncrementalState",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myTimeColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the timestamp column in UTC to reference in the query.\n",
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
                            "example": "2020-09-30T14:30:00Z",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "longColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a numeric long datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the long column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "longFormat",
                              "longFormat": {}
                            },
                            "example": "1000",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "decimalColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a decimal data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myPriceColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the decimal column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "decimalFormat",
                              "decimalFormat": {}
                            },
                            "example": "3.25",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "jdbcImportConfig",
                "description": "The import configuration for a [custom JDBC connection](/docs/foundry/available-connectors/custom-jdbc-sources).\n",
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
                    "name": "query",
                    "description": "A single SQL query can be executed per sync, which should output a data table \nand avoid operations like invoking stored procedures. \nThe query results are saved to the output dataset in Foundry.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "SELECT * FROM table",
                    "children": []
                  },
                  {
                    "name": "initialIncrementalState",
                    "description": "The incremental configuration for a table import enables append-style transactions from the same table without duplication of data.\nYou must provide a monotonically increasing column such as a timestamp or id and an initial value for this column. \nAn incremental table import will import rows where the value is greater than the largest already imported.\n\nYou can use the '?' character to reference the incremental state value when constructing your query. \nNormally this would be used in a WHERE clause or similar filter applied in order to only sync data with an incremental column value \nlarger than the previously observed maximum value stored in the incremental state.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "stringColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "dateColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "integerColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "timestampColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "longColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "decimalColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "stringColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a string data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myStringColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the string column to reference in the query.\n",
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
                      {
                        "name": "dateColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a date type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myDateColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the date column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "dateFormat",
                              "dateFormat": {}
                            },
                            "example": "2024-12-31",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "integerColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a numeric integer datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the integer column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "integerType",
                              "integerType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "1",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "timestampColumnInitialIncrementalState",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myTimeColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the timestamp column in UTC to reference in the query.\n",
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
                            "example": "2020-09-30T14:30:00Z",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "longColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a numeric long datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the long column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "longFormat",
                              "longFormat": {}
                            },
                            "example": "1000",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "decimalColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a decimal data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myPriceColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the decimal column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "decimalFormat",
                              "decimalFormat": {}
                            },
                            "example": "3.25",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "microsoftSqlServerImportConfig",
                "description": "The import configuration for a [Microsoft SQL Server connection](/docs/foundry/available-connectors/microsoft-sql-server).\n",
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
                    "name": "query",
                    "description": "A single SQL query can be executed per sync, which should output a data table \nand avoid operations like invoking stored procedures. \nThe query results are saved to the output dataset in Foundry.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "SELECT * FROM table",
                    "children": []
                  },
                  {
                    "name": "initialIncrementalState",
                    "description": "The incremental configuration for a table import enables append-style transactions from the same table without duplication of data.\nYou must provide a monotonically increasing column such as a timestamp or id and an initial value for this column. \nAn incremental table import will import rows where the value is greater than the largest already imported.\n\nYou can use the '?' character to reference the incremental state value when constructing your query. \nNormally this would be used in a WHERE clause or similar filter applied in order to only sync data with an incremental column value \nlarger than the previously observed maximum value stored in the incremental state.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "stringColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "dateColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "integerColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "timestampColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "longColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "decimalColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "stringColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a string data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myStringColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the string column to reference in the query.\n",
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
                      {
                        "name": "dateColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a date type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myDateColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the date column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "dateFormat",
                              "dateFormat": {}
                            },
                            "example": "2024-12-31",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "integerColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a numeric integer datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the integer column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "integerType",
                              "integerType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "1",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "timestampColumnInitialIncrementalState",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myTimeColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the timestamp column in UTC to reference in the query.\n",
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
                            "example": "2020-09-30T14:30:00Z",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "longColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a numeric long datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the long column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "longFormat",
                              "longFormat": {}
                            },
                            "example": "1000",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "decimalColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a decimal data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myPriceColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the decimal column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "decimalFormat",
                              "decimalFormat": {}
                            },
                            "example": "3.25",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "postgreSqlImportConfig",
                "description": "The import configuration for a [PostgreSQL connection](/docs/foundry/available-connectors/postgresql).\n",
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
                    "name": "query",
                    "description": "A single SQL query can be executed per sync, which should output a data table \nand avoid operations like invoking stored procedures. \nThe query results are saved to the output dataset in Foundry.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "SELECT * FROM table",
                    "children": []
                  },
                  {
                    "name": "initialIncrementalState",
                    "description": "The incremental configuration for a table import enables append-style transactions from the same table without duplication of data.\nYou must provide a monotonically increasing column such as a timestamp or id and an initial value for this column. \nAn incremental table import will import rows where the value is greater than the largest already imported.\n\nYou can use the '?' character to reference the incremental state value when constructing your query. \nNormally this would be used in a WHERE clause or similar filter applied in order to only sync data with an incremental column value \nlarger than the previously observed maximum value stored in the incremental state.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "stringColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "dateColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "integerColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "timestampColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "longColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "decimalColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "stringColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a string data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myStringColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the string column to reference in the query.\n",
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
                      {
                        "name": "dateColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a date type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myDateColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the date column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "dateFormat",
                              "dateFormat": {}
                            },
                            "example": "2024-12-31",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "integerColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a numeric integer datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the integer column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "integerType",
                              "integerType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "1",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "timestampColumnInitialIncrementalState",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myTimeColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the timestamp column in UTC to reference in the query.\n",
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
                            "example": "2020-09-30T14:30:00Z",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "longColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a numeric long datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the long column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "longFormat",
                              "longFormat": {}
                            },
                            "example": "1000",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "decimalColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a decimal data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myPriceColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the decimal column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "decimalFormat",
                              "decimalFormat": {}
                            },
                            "example": "3.25",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "microsoftAccessImportConfig",
                "description": "The import configuration for a [Microsoft Access connection](/docs/foundry/available-connectors/microsoft-access).\n",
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
                    "name": "query",
                    "description": "A single SQL query can be executed per sync, which should output a data table \nand avoid operations like invoking stored procedures. \nThe query results are saved to the output dataset in Foundry.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "SELECT * FROM table",
                    "children": []
                  },
                  {
                    "name": "initialIncrementalState",
                    "description": "The incremental configuration for a table import enables append-style transactions from the same table without duplication of data.\nYou must provide a monotonically increasing column such as a timestamp or id and an initial value for this column. \nAn incremental table import will import rows where the value is greater than the largest already imported.\n\nYou can use the '?' character to reference the incremental state value when constructing your query. \nNormally this would be used in a WHERE clause or similar filter applied in order to only sync data with an incremental column value \nlarger than the previously observed maximum value stored in the incremental state.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "stringColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "dateColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "integerColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "timestampColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "longColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "decimalColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "stringColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a string data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myStringColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the string column to reference in the query.\n",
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
                      {
                        "name": "dateColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a date type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myDateColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the date column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "dateFormat",
                              "dateFormat": {}
                            },
                            "example": "2024-12-31",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "integerColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a numeric integer datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the integer column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "integerType",
                              "integerType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "1",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "timestampColumnInitialIncrementalState",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myTimeColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the timestamp column in UTC to reference in the query.\n",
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
                            "example": "2020-09-30T14:30:00Z",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "longColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a numeric long datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the long column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "longFormat",
                              "longFormat": {}
                            },
                            "example": "1000",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "decimalColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a decimal data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myPriceColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the decimal column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "decimalFormat",
                              "decimalFormat": {}
                            },
                            "example": "3.25",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "snowflakeImportConfig",
                "description": "The table import configuration for a [Snowflake connection](/docs/foundry/available-connectors/snowflake).\n",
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
                    "name": "query",
                    "description": "A single SQL query can be executed per sync, which should output a data table \nand avoid operations like invoking stored procedures. \nThe query results are saved to the output dataset in Foundry.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "SELECT * FROM table",
                    "children": []
                  },
                  {
                    "name": "initialIncrementalState",
                    "description": "The incremental configuration for a table import enables append-style transactions from the same table without duplication of data.\nYou must provide a monotonically increasing column such as a timestamp or id and an initial value for this column. \nAn incremental table import will import rows where the value is greater than the largest already imported.\n\nYou can use the '?' character to reference the incremental state value when constructing your query. \nNormally this would be used in a WHERE clause or similar filter applied in order to only sync data with an incremental column value \nlarger than the previously observed maximum value stored in the incremental state.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "stringColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "dateColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "integerColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "timestampColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "longColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "decimalColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "stringColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a string data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myStringColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the string column to reference in the query.\n",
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
                      {
                        "name": "dateColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a date type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myDateColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the date column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "dateFormat",
                              "dateFormat": {}
                            },
                            "example": "2024-12-31",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "integerColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a numeric integer datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the integer column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "integerType",
                              "integerType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "1",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "timestampColumnInitialIncrementalState",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myTimeColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the timestamp column in UTC to reference in the query.\n",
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
                            "example": "2020-09-30T14:30:00Z",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "longColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a numeric long datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the long column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "longFormat",
                              "longFormat": {}
                            },
                            "example": "1000",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "decimalColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a decimal data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myPriceColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the decimal column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "decimalFormat",
                              "decimalFormat": {}
                            },
                            "example": "3.25",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "oracleImportConfig",
                "description": "The import configuration for an Oracle Database 21 connection.\n",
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
                    "name": "query",
                    "description": "A single SQL query can be executed per sync, which should output a data table \nand avoid operations like invoking stored procedures. \nThe query results are saved to the output dataset in Foundry.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "SELECT * FROM table",
                    "children": []
                  },
                  {
                    "name": "initialIncrementalState",
                    "description": "The incremental configuration for a table import enables append-style transactions from the same table without duplication of data.\nYou must provide a monotonically increasing column such as a timestamp or id and an initial value for this column. \nAn incremental table import will import rows where the value is greater than the largest already imported.\n\nYou can use the '?' character to reference the incremental state value when constructing your query. \nNormally this would be used in a WHERE clause or similar filter applied in order to only sync data with an incremental column value \nlarger than the previously observed maximum value stored in the incremental state.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "stringColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "dateColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "integerColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "timestampColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "longColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "decimalColumnInitialIncrementalState": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "stringColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a string data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myStringColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the string column to reference in the query.\n",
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
                      {
                        "name": "dateColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a date type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myDateColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the date column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "dateFormat",
                              "dateFormat": {}
                            },
                            "example": "2024-12-31",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "integerColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a numeric integer datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the integer column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "integerType",
                              "integerType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "1",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "timestampColumnInitialIncrementalState",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myTimeColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the timestamp column in UTC to reference in the query.\n",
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
                            "example": "2020-09-30T14:30:00Z",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "longColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a numeric long datatype.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myIdColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the long column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "longFormat",
                              "longFormat": {}
                            },
                            "example": "1000",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "decimalColumnInitialIncrementalState",
                        "description": "The state for an incremental table import using a column with a decimal data type.\n",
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
                            "name": "columnName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "myPriceColumn",
                            "children": []
                          },
                          {
                            "name": "currentValue",
                            "description": "The initial incremental state value for the decimal column to reference in the query.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": {
                              "type": "decimalFormat",
                              "decimalFormat": {}
                            },
                            "example": "3.25",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              }
            ]
          }
        ]
      },
      "example": "{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"importMode\":\"SNAPSHOT\",\"displayName\":\"My table import\",\"allowSchemaChanges\":true,\"connectionRid\":\"ri.magritte..source.c078b71b-92f9-41b6-b0df-3760f411120b\",\"branchName\":\"master\",\"rid\":\"ri.magritte..extract.27bb4f2b-63b8-44b8-a579-4e2bd65ba158\",\"config\":{\"type\":\"jdbcImportConfig\",\"query\":\"SELECT * FROM table\"}}"
    },
    "errorResponses": [
      {
        "name": "TableImportTypeNotSupported",
        "errorCode": "INTERNAL",
        "description": "The specified table import type is not yet supported in the Platform API.\n",
        "parameters": [
          "tableImportType"
        ]
      },
      {
        "name": "ConnectionDetailsNotDetermined",
        "errorCode": "INTERNAL",
        "description": "Details of the connection (such as which types of import it supports) could not be determined.\n",
        "parameters": [
          "connectionRid",
          "connectionType"
        ]
      },
      {
        "name": "TableImportNotSupportedForConnection",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The specified connection does not support creating or replacing a table import with the specified config.\n",
        "parameters": [
          "connectionRid",
          "tableImportType"
        ]
      },
      {
        "name": "DatasetNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested dataset could not be found, or the client token does not have access to it.\n",
        "parameters": [
          "datasetRid"
        ]
      },
      {
        "name": "CreateTableImportPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not create the TableImport.",
        "parameters": [
          "connectionRid"
        ]
      },
      {
        "name": "ConnectionNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Connection could not be found.",
        "parameters": [
          "connectionRid"
        ]
      }
    ]
  }
}
```
