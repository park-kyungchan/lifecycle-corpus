---
title: "Create Virtual Table"
source_url: "https://www.palantir.com/docs/foundry/api/v2/connectivity-v2-resources/virtual-tables/create-virtual-table/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Virtual Table

`POST /api/v2/connectivity/connections/{connectionRid}/virtualTables`

Operation: `v2.createVirtualTable`

Creates a new [Virtual Table](/docs/foundry/data-integration/virtual-tables/) from an upstream table. The VirtualTable will be created
in the specified parent folder and can be queried through Foundry's data access APIs.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-virtual-table-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.createVirtualTable",
    "path": "/api/v2/connectivity/connections/{connectionRid}/virtualTables",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Creates a new [Virtual Table](/docs/foundry/data-integration/virtual-tables/) from an upstream table. The VirtualTable will be created\nin the specified parent folder and can be queried through Foundry's data access APIs.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-virtual-table-write`.\n",
    "scopes": [
      {
        "name": "api:connectivity-virtual-table-write"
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
        "name": "CreateVirtualTableRequest",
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
            "name": "markings",
            "description": null,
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
            "example": "",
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
            "name": "parentRid",
            "description": "The unique resource identifier (RID) of a Folder.",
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
            "example": "ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791",
            "children": []
          },
          {
            "name": "name",
            "description": "The name of a VirtualTable.\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "my_table",
            "children": []
          },
          {
            "name": "config",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "snowflake": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "unity": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "glue": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "delta": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "iceberg": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "files": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "bigquery": {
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
                "name": "snowflake",
                "description": "Pointer to the table in Snowflake. Uses the Snowflake table identifier of database, schema and table.",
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
                    "name": "database",
                    "description": "The database name.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "MY_DATABASE",
                    "children": []
                  },
                  {
                    "name": "schema",
                    "description": "The schema name.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "PUBLIC",
                    "children": []
                  },
                  {
                    "name": "table",
                    "description": "The table name.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "MY_TABLE",
                    "children": []
                  }
                ]
              },
              {
                "name": "unity",
                "description": "Pointer to the table in Unity Catalog. Uses the Databricks table identifier of catalog, schema and table.",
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
                    "name": "catalog",
                    "description": "The catalog name.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "my_catalog",
                    "children": []
                  },
                  {
                    "name": "schema",
                    "description": "The schema name.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "default",
                    "children": []
                  },
                  {
                    "name": "table",
                    "description": "The table name.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "my_table",
                    "children": []
                  }
                ]
              },
              {
                "name": "glue",
                "description": "Pointer to the table in AWS Glue.",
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
                    "name": "database",
                    "description": "The database name.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "my_database",
                    "children": []
                  },
                  {
                    "name": "table",
                    "description": "The table name.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "my_table",
                    "children": []
                  }
                ]
              },
              {
                "name": "delta",
                "description": "Pointer to the Delta table in cloud object storage (e.g., Azure Data Lake Storage, Google Cloud Storage, S3).",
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
                    "name": "path",
                    "description": "The path of the Delta table in object storage.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "var/tmp/mytable",
                    "children": []
                  }
                ]
              },
              {
                "name": "iceberg",
                "description": "Pointer to the Iceberg table.",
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
                    "name": "tableIdentifier",
                    "description": "The identifier of the Iceberg table.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "mytable",
                    "children": []
                  },
                  {
                    "name": "warehousePath",
                    "description": "The path to the folder in the file system containing the Iceberg table. Can be omitted when the\nconnection is configured with a catalog that does not rely on warehouse path.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "/var/tmp/iceberg",
                    "children": []
                  }
                ]
              },
              {
                "name": "files",
                "description": "Pointer to the table in cloud object storage (e.g., Azure Data Lake Storage, Google Cloud Storage, S3).",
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
                    "name": "format",
                    "description": "The format of files in the upstream source.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "AVRO",
                          "CSV",
                          "PARQUET"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "PARQUET",
                    "children": []
                  },
                  {
                    "name": "path",
                    "description": "Storage path for the data in the underlying file system, i.e. paths like `/foo/bar`. The scheme is not \nincluded. May be either a folder or file. A non-partitioned table will have a single location. A \npartitioned table can have multiple locations, one for each partition.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "/var/tmp/myfolder",
                    "children": []
                  }
                ]
              },
              {
                "name": "bigquery",
                "description": "Pointer to the table in BigQuery. Uses the BigQuery table identifier of project, dataset and table.",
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
                    "name": "project",
                    "description": "The BigQuery project name.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "my-project",
                    "children": []
                  },
                  {
                    "name": "dataset",
                    "description": "The BigQuery dataset name.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "mydataset",
                    "children": []
                  },
                  {
                    "name": "table",
                    "description": "The BigQuery table name.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "mytable",
                    "children": []
                  }
                ]
              }
            ]
          }
        ]
      },
      "example": "{\"markings\":[\"18212f9a-0e63-4b79-96a0-aae04df23336\"],\"parentRid\":\"ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791\",\"name\":\"my_table\"}"
    },
    "response": {
      "body": {
        "name": "VirtualTable",
        "description": "The created VirtualTable",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"markings\":[\"18212f9a-0e63-4b79-96a0-aae04df23336\"],\"parentRid\":\"ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791\",\"name\":\"my_table\",\"rid\":\"ri.foundry.main.table.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\"}",
        "children": [
          {
            "name": "rid",
            "description": "The Resource Identifier (RID) of a registered VirtualTable.\n",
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
            "example": "ri.foundry.main.table.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da",
            "children": []
          },
          {
            "name": "name",
            "description": "The name of a VirtualTable.\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "my_table",
            "children": []
          },
          {
            "name": "parentRid",
            "description": "The unique resource identifier (RID) of a Folder.",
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
            "example": "ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791",
            "children": []
          },
          {
            "name": "config",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "snowflake": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "unity": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "glue": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "delta": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "iceberg": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "files": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "bigquery": {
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
                "name": "snowflake",
                "description": "Pointer to the table in Snowflake. Uses the Snowflake table identifier of database, schema and table.",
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
                    "name": "database",
                    "description": "The database name.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "MY_DATABASE",
                    "children": []
                  },
                  {
                    "name": "schema",
                    "description": "The schema name.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "PUBLIC",
                    "children": []
                  },
                  {
                    "name": "table",
                    "description": "The table name.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "MY_TABLE",
                    "children": []
                  }
                ]
              },
              {
                "name": "unity",
                "description": "Pointer to the table in Unity Catalog. Uses the Databricks table identifier of catalog, schema and table.",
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
                    "name": "catalog",
                    "description": "The catalog name.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "my_catalog",
                    "children": []
                  },
                  {
                    "name": "schema",
                    "description": "The schema name.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "default",
                    "children": []
                  },
                  {
                    "name": "table",
                    "description": "The table name.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "my_table",
                    "children": []
                  }
                ]
              },
              {
                "name": "glue",
                "description": "Pointer to the table in AWS Glue.",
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
                    "name": "database",
                    "description": "The database name.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "my_database",
                    "children": []
                  },
                  {
                    "name": "table",
                    "description": "The table name.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "my_table",
                    "children": []
                  }
                ]
              },
              {
                "name": "delta",
                "description": "Pointer to the Delta table in cloud object storage (e.g., Azure Data Lake Storage, Google Cloud Storage, S3).",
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
                    "name": "path",
                    "description": "The path of the Delta table in object storage.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "var/tmp/mytable",
                    "children": []
                  }
                ]
              },
              {
                "name": "iceberg",
                "description": "Pointer to the Iceberg table.",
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
                    "name": "tableIdentifier",
                    "description": "The identifier of the Iceberg table.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "mytable",
                    "children": []
                  },
                  {
                    "name": "warehousePath",
                    "description": "The path to the folder in the file system containing the Iceberg table. Can be omitted when the\nconnection is configured with a catalog that does not rely on warehouse path.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "/var/tmp/iceberg",
                    "children": []
                  }
                ]
              },
              {
                "name": "files",
                "description": "Pointer to the table in cloud object storage (e.g., Azure Data Lake Storage, Google Cloud Storage, S3).",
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
                    "name": "format",
                    "description": "The format of files in the upstream source.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "AVRO",
                          "CSV",
                          "PARQUET"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "PARQUET",
                    "children": []
                  },
                  {
                    "name": "path",
                    "description": "Storage path for the data in the underlying file system, i.e. paths like `/foo/bar`. The scheme is not \nincluded. May be either a folder or file. A non-partitioned table will have a single location. A \npartitioned table can have multiple locations, one for each partition.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "/var/tmp/myfolder",
                    "children": []
                  }
                ]
              },
              {
                "name": "bigquery",
                "description": "Pointer to the table in BigQuery. Uses the BigQuery table identifier of project, dataset and table.",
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
                    "name": "project",
                    "description": "The BigQuery project name.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "my-project",
                    "children": []
                  },
                  {
                    "name": "dataset",
                    "description": "The BigQuery dataset name.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "mydataset",
                    "children": []
                  },
                  {
                    "name": "table",
                    "description": "The BigQuery table name.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "mytable",
                    "children": []
                  }
                ]
              }
            ]
          },
          {
            "name": "markings",
            "description": null,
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
            "example": "",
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
        ]
      },
      "example": "{\"markings\":[\"18212f9a-0e63-4b79-96a0-aae04df23336\"],\"parentRid\":\"ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791\",\"name\":\"my_table\",\"rid\":\"ri.foundry.main.table.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\"}"
    },
    "errorResponses": [
      {
        "name": "InvalidVirtualTableConnection",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The specified connection is invalid or inaccessible.\n",
        "parameters": [
          "connection",
          "reason"
        ]
      },
      {
        "name": "VirtualTableAlreadyExists",
        "errorCode": "CONFLICT",
        "description": "A VirtualTable with the same name already exists in the parent folder.\n",
        "parameters": [
          "parentRid",
          "name"
        ]
      },
      {
        "name": "VirtualTableRegisterFromSourcePermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "User lacks permission to use the specified connection for virtual table registration.\n",
        "parameters": []
      },
      {
        "name": "CreateVirtualTablePermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not create the VirtualTable.",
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
