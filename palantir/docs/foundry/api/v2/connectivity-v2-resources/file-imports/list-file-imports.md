---
title: "List File Imports"
source_url: "https://www.palantir.com/docs/foundry/api/v2/connectivity-v2-resources/file-imports/list-file-imports/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List File Imports

`GET /api/v2/connectivity/connections/{connectionRid}/fileImports`

Operation: `v2.listFileImports`

Lists all file imports defined for this connection.
Only file imports that the user has permissions to view will be returned.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-file-import-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listFileImports",
    "path": "/api/v2/connectivity/connections/{connectionRid}/fileImports",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Lists all file imports defined for this connection.\nOnly file imports that the user has permissions to view will be returned.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-file-import-read`.\n",
    "scopes": [
      {
        "name": "api:connectivity-file-import-read"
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
    "queryParameters": [
      {
        "name": "pageSize",
        "description": "The page size to use for the endpoint.",
        "generalDescription": null,
        "type": {
          "type": "integerType",
          "integerType": {}
        },
        "required": false,
        "format": null,
        "example": "",
        "children": []
      },
      {
        "name": "pageToken",
        "description": "The page token indicates where to start paging. This should be omitted from the first page's request.\nTo fetch the next page, clients should take the value from the `nextPageToken` field of the previous response\nand use it to populate the `pageToken` field of the next request.",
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
        "name": "ListFileImportsResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"importMode\":\"SNAPSHOT\",\"displayName\":\"My file import\",\"connectionRid\":\"ri.magritte..source.c078b71b-92f9-41b6-b0df-3760f411120b\",\"branchName\":\"master\",\"subfolder\":\"subfolder1/subfolder2\",\"rid\":\"ri.magritte..extract.27bb4f2b-63b8-44b8-a579-4e2bd65ba158\",\"fileImportFilters\":[{\"type\":\"pathMatchesFilter\",\"regex\":\"my-subfolder\"}]}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "FileImport",
                "listItemType": {
                  "type": "objectType",
                  "objectType": {}
                }
              }
            },
            "required": false,
            "format": null,
            "example": "",
            "children": [
              {
                "name": "FileImport",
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
                    "name": "rid",
                    "description": "The Resource Identifier (RID) of a FileImport (also known as a batch sync).\n",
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
                    "description": "The RID of the Connection (also known as a source) that the File Import uses to import data.",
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
                    "description": "The RID of the output dataset. Can not be modified after the file import is created.",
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
                    "description": "The branch name in the output dataset that will contain the imported data. Defaults to `master` for most enrollments. Can not be modified after the file import is created.",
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
                    "example": "My file import",
                    "children": []
                  },
                  {
                    "name": "fileImportFilters",
                    "description": "Use filters to limit which files should be imported. Filters are applied in the order they are defined. A different ordering of filters may lead to a more optimized import. [Learn more about optimizing file imports.](/docs/foundry/data-connection/file-based-syncs/#optimize-file-based-syncs)",
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "FileImportFilter",
                        "listItemType": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "pathNotMatchesFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "anyPathMatchesFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "filesCountLimitFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "changedSinceLastUploadFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "customFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "lastModifiedAfterFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "pathMatchesFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "atLeastCountFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "fileSizeFilter": {
                                "type": "objectType",
                                "objectType": {}
                              }
                            }
                          }
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "FileImportFilter",
                        "description": "[Filters](/docs/foundry/data-connection/file-based-syncs/#filters) allow you to filter source files\nbefore they are imported into Foundry.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "pathNotMatchesFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "anyPathMatchesFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "filesCountLimitFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "changedSinceLastUploadFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "customFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "lastModifiedAfterFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "pathMatchesFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "atLeastCountFilter": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "fileSizeFilter": {
                                "type": "objectType",
                                "objectType": {}
                              }
                            }
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "pathNotMatchesFilter",
                            "description": "Only import files whose path (relative to the root of the source) does not match the regular expression.\n\n**Example**\nSuppose we are importing files from `relative/subfolder`.\n`relative/subfolder` contains:\n- `relative/subfolder/include-file.txt`\n- `relative/subfolder/exclude-file.txt`\n- `relative/subfolder/other-file.txt`\n\nWith the `relative/subfolder/exclude-.*.txt` regex, both `relative/subfolder/include-file.txt` and `relative/subfolder/other-file.txt` will be imported,\nand `relative/subfolder/exclude-file.txt` will be excluded from the import.\n",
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
                                "name": "regex",
                                "description": "Must be written to match the paths relative to the root of the source, even if a subfolder is specified.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "stringType",
                                  "stringType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "my-subfolder",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "anyPathMatchesFilter",
                            "description": "If any file has a relative path matching the regular expression, sync all files in the subfolder that are not otherwise filtered.\n",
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
                                "name": "regex",
                                "description": "The regular expression for the relative path to match against.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "stringType",
                                  "stringType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "my-subfolder",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "filesCountLimitFilter",
                            "description": "Only retain `filesCount` number of files in each transaction.\nThe choice of files to retain is made without any guarantee of order.\nThis option can increase the reliability of incremental syncs.\n",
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
                                "name": "filesCount",
                                "description": "The number of files to import in the transaction. The value specified must be positive.",
                                "generalDescription": null,
                                "type": {
                                  "type": "integerType",
                                  "integerType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "5",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "changedSinceLastUploadFilter",
                            "description": "Only import files that have changed or been added since the last import run. Whether or not a file is considered to be changed is determined by the specified file properties.\nThis will exclude files uploaded in any previous imports, regardless of the file import mode used. A SNAPSHOT file import mode does not reset the filter.\n",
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
                                "name": "fileProperties",
                                "description": "The criteria on which to determine whether a file has been changed or not since the last import. \nIf any of the specified criteria have changed, the file is consider changed. The criteria include:\n\nLAST_MODIFIED: The file's last modified timestamp has changed since the last import.\nSIZE: The file's size has changed since the last import.\n\nIf no criteria are specified, only newly added files will be imported.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "FileProperty",
                                    "listItemType": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "LAST_MODIFIED",
                                          "SIZE"
                                        ]
                                      }
                                    }
                                  }
                                },
                                "required": false,
                                "format": null,
                                "example": "",
                                "children": [
                                  {
                                    "name": "FileProperty",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "enumType",
                                      "enumType": {
                                        "items": [
                                          "LAST_MODIFIED",
                                          "SIZE"
                                        ]
                                      }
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
                          {
                            "name": "customFilter",
                            "description": "A custom file import filter. Custom file import filters can be fetched but cannot currently be used\nwhen creating or updating file imports.\n",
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
                                "name": "config",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "anyType",
                                  "anyType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "{\"type\":\"my-custom-file-filter\",\"my-custom-property\":\"my value\"}",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "lastModifiedAfterFilter",
                            "description": "Only import files that have been modified after a specified timestamp\n",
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
                                "name": "afterTimestamp",
                                "description": "Timestamp threshold, specified in ISO-8601 format.\nIf not specified, defaults to the timestamp the filter is added to the file import.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "stringType",
                                  "stringType": {}
                                },
                                "required": false,
                                "format": {
                                  "type": "dateTimeFormat",
                                  "dateTimeFormat": {}
                                },
                                "example": "2020-01-01T00:00:00Z",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "pathMatchesFilter",
                            "description": "Only import files whose path (relative to the root of the source) matches the regular expression.\n\n**Example**\nSuppose we are importing files from `relative/subfolder`.\n`relative/subfolder` contains:\n- `relative/subfolder/include-file.txt`\n- `relative/subfolder/exclude-file.txt`\n- `relative/subfolder/other-file.txt`\n\nWith the `relative/subfolder/include-.*.txt` regex, only `relative/subfolder/include-file.txt` will be imported.\n",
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
                                "name": "regex",
                                "description": "Must be written to match the paths relative to the root of the source, even if a subfolder is specified.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "stringType",
                                  "stringType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "my-subfolder",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "atLeastCountFilter",
                            "description": "Import all filtered files only if there are at least the specified number of files remaining.",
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
                                "name": "minFilesCount",
                                "description": "The minimum number of files remaining expected.\nThe value specified must be greater than 0.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "integerType",
                                  "integerType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "5",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "fileSizeFilter",
                            "description": "Only import files whose size is between the specified minimum and maximum values.\nAt least one of `gt` or `lt` should be present.\nIf both are present, the value specified for `gt` must be strictly less than `lt - 1`.\n",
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
                                "name": "gt",
                                "description": "File size must be greater than this number for it to be imported.\nThe value specified cannot be a negative number.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "stringType",
                                  "stringType": {}
                                },
                                "required": false,
                                "format": {
                                  "type": "longFormat",
                                  "longFormat": {}
                                },
                                "example": "72526847",
                                "children": []
                              },
                              {
                                "name": "lt",
                                "description": "File size must be less than this number for it to be imported.\nThe value specified must be at least 1 byte.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "stringType",
                                  "stringType": {}
                                },
                                "required": false,
                                "format": {
                                  "type": "longFormat",
                                  "longFormat": {}
                                },
                                "example": "72526847",
                                "children": []
                              }
                            ]
                          }
                        ]
                      }
                    ]
                  },
                  {
                    "name": "importMode",
                    "description": "Import mode governs how raw files are read from an external system, and written into a Foundry dataset. \n\nSNAPSHOT: Defines a new dataset state consisting only of files from a particular import execution.\nAPPEND: Purely additive and yields data from previous import executions in addition to newly added files.\nUPDATE: Replaces existing files from previous import executions based on file names.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "SNAPSHOT",
                          "APPEND",
                          "UPDATE"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "SNAPSHOT",
                    "children": []
                  },
                  {
                    "name": "subfolder",
                    "description": "A subfolder in the external system that will be imported. If not specified, defaults to the root folder of the external system.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "subfolder1/subfolder2",
                    "children": []
                  }
                ]
              }
            ]
          },
          {
            "name": "nextPageToken",
            "description": "The page token indicates where to start paging. This should be omitted from the first page's request.\nTo fetch the next page, clients should take the value from the `nextPageToken` field of the previous response\nand use it to populate the `pageToken` field of the next request.\n",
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
        ]
      },
      "example": "{\"data\":[{\"datasetRid\":\"ri.foundry.main.dataset.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da\",\"importMode\":\"SNAPSHOT\",\"displayName\":\"My file import\",\"connectionRid\":\"ri.magritte..source.c078b71b-92f9-41b6-b0df-3760f411120b\",\"branchName\":\"master\",\"subfolder\":\"subfolder1/subfolder2\",\"rid\":\"ri.magritte..extract.27bb4f2b-63b8-44b8-a579-4e2bd65ba158\",\"fileImportFilters\":[{\"type\":\"pathMatchesFilter\",\"regex\":\"my-subfolder\"}]}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\"}"
    },
    "errorResponses": [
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
