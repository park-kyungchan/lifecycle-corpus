---
title: "Get Agent Definition Version"
source_url: "https://www.palantir.com/docs/foundry/api/v2/agents-v2-resources/agent-definition-versions/get-agent-definition-version/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Agent Definition Version

`GET /api/v2/agents/agentDefinitions/{agentDefinitionApiName}/versions/{agentDefinitionVersionVersion}`

Operation: `v2.getAgentDefinitionVersion`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Get the AgentDefinitionVersion with the specified version.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:agents-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getAgentDefinitionVersion",
    "path": "/api/v2/agents/agentDefinitions/{agentDefinitionApiName}/versions/{agentDefinitionVersionVersion}",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nGet the AgentDefinitionVersion with the specified version.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:agents-read`.\n",
    "scopes": [
      {
        "name": "api:agents-read"
      }
    ],
    "pathParameters": [
      {
        "name": "agentDefinitionApiName",
        "description": "The name of the Agent in the API.",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "customerSupportAgent",
        "children": []
      },
      {
        "name": "agentDefinitionVersionVersion",
        "description": "Identifies a version of an Agent. Written `<major>.<minor>.<patch>-<tag>`, where `-<tag>` is optional.\nExamples: `1.2.3`, `1.2.3-rc1`.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "1.2.0",
        "children": []
      }
    ],
    "queryParameters": [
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
        "example": "",
        "children": []
      },
      {
        "name": "preview",
        "description": "Enables the use of preview functionality.",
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
        "name": "AgentDefinitionVersion",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"eventDefinitions\":[{\"eventType\":\"userMessage\",\"payloadType\":{\"type\":\"struct\",\"fields\":[{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}}],\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"contextItemDefinitions\":[{\"contextItemType\":\"message\",\"dataType\":{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}}],\"agentStateType\":{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]},\"createdTime\":\"2003-05-06T12:34:56.789Z\",\"argumentDefinitions\":[{\"name\":\"customer\",\"dataType\":{\"type\":\"string\"},\"requirement\":{\"type\":\"required\"}}],\"version\":\"1.2.0\"}",
        "children": [
          {
            "name": "version",
            "description": "Identifies a version of an Agent. Written `<major>.<minor>.<patch>-<tag>`, where `-<tag>` is optional.\nExamples: `1.2.3`, `1.2.3-rc1`.\n",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "1.2.0",
            "children": []
          },
          {
            "name": "createdTime",
            "description": "The time at which the resource was created.\n",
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
            "example": "2003-05-06T12:34:56.789Z",
            "children": []
          },
          {
            "name": "createdBy",
            "description": "The Foundry user who created this resource",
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
            "example": "f05f8da4-b84c-4fca-9c77-8af0b13d11de",
            "children": []
          },
          {
            "name": "argumentDefinitions",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "ArgumentDefinition",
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
                "name": "ArgumentDefinition",
                "description": "The definition of a single argument.\n",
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
                    "name": "name",
                    "description": "The name of an input accepted when creating an Agent session.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "customer",
                    "children": []
                  },
                  {
                    "name": "dataType",
                    "description": "Describes the supported schema for a piece of data, for example an event payload or the data for a context\nitem.\n\nValues of the following types are represented directly in JSON:\n\n| Type | JSON representation | Example |\n| --- | --- | --- |\n| `boolean` | A JSON boolean. | `true` |\n| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |\n| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |\n| `float` | A finite 32-bit floating-point JSON number. | `1.5` |\n| `double` | A finite 64-bit floating-point JSON number. | `3.14` |\n| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |\n| `string` | A JSON string. | `\"hello\"` |\n| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `\"2026-01-15\"` |\n| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `\"2026-01-15T12:30:00Z\"` |\n\nFor other types, see the documentation on the types themselves.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "date": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "struct": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "string": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "nullable": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "double": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "integer": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "float": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "list": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "discriminatedUnion": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "long": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "boolean": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "objectSet": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "record": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "short": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "timestamp": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "object": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}",
                    "children": [
                      {
                        "name": "date",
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
                        "name": "struct",
                        "description": "An object with fixed keys, where values can be of mixed types. A value of this type is represented by a JSON\nobject, for example `{\"entityType\": \"customer\", \"id\": 123}`.\n",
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
                            "name": "fields",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "StructField",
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
                                "name": "StructField",
                                "description": "A single field for a `StructType`.\n",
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
                                    "name": "name",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "dataType",
                                    "description": "Describes the supported schema for a piece of data, for example an event payload or the data for a context\nitem.\n\nValues of the following types are represented directly in JSON:\n\n| Type | JSON representation | Example |\n| --- | --- | --- |\n| `boolean` | A JSON boolean. | `true` |\n| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |\n| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |\n| `float` | A finite 32-bit floating-point JSON number. | `1.5` |\n| `double` | A finite 64-bit floating-point JSON number. | `3.14` |\n| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |\n| `string` | A JSON string. | `\"hello\"` |\n| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `\"2026-01-15\"` |\n| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `\"2026-01-15T12:30:00Z\"` |\n\nFor other types, see the documentation on the types themselves.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "date": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "struct": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "string": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "nullable": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "double": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "integer": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "float": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "list": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "discriminatedUnion": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "long": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "boolean": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "objectSet": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "record": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "short": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "timestamp": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "object": {
                                            "type": "objectType",
                                            "objectType": {}
                                          }
                                        }
                                      }
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}",
                                    "children": []
                                  },
                                  {
                                    "name": "isOptional",
                                    "description": "If the field is optional. If absent, the field is required.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "booleanType",
                                      "booleanType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  }
                                ]
                              }
                            ]
                          }
                        ]
                      },
                      {
                        "name": "string",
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
                        "name": "nullable",
                        "description": "A value of this type is either JSON `null` or a value represented according to `wrappedType`.\n",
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
                            "name": "wrappedType",
                            "description": "Describes the supported schema for a piece of data, for example an event payload or the data for a context\nitem.\n\nValues of the following types are represented directly in JSON:\n\n| Type | JSON representation | Example |\n| --- | --- | --- |\n| `boolean` | A JSON boolean. | `true` |\n| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |\n| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |\n| `float` | A finite 32-bit floating-point JSON number. | `1.5` |\n| `double` | A finite 64-bit floating-point JSON number. | `3.14` |\n| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |\n| `string` | A JSON string. | `\"hello\"` |\n| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `\"2026-01-15\"` |\n| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `\"2026-01-15T12:30:00Z\"` |\n\nFor other types, see the documentation on the types themselves.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "date": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "struct": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "string": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "nullable": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "double": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "integer": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "float": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "list": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "discriminatedUnion": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "long": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "boolean": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "objectSet": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "record": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "short": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "timestamp": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "object": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "double",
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
                        "name": "integer",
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
                        "name": "float",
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
                        "name": "list",
                        "description": "A list of elements where each element has the same type. A value of this type is represented by a JSON array,\nfor example `[1, 2, 3]`.\n",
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
                            "name": "elementType",
                            "description": "Describes the supported schema for a piece of data, for example an event payload or the data for a context\nitem.\n\nValues of the following types are represented directly in JSON:\n\n| Type | JSON representation | Example |\n| --- | --- | --- |\n| `boolean` | A JSON boolean. | `true` |\n| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |\n| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |\n| `float` | A finite 32-bit floating-point JSON number. | `1.5` |\n| `double` | A finite 64-bit floating-point JSON number. | `3.14` |\n| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |\n| `string` | A JSON string. | `\"hello\"` |\n| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `\"2026-01-15\"` |\n| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `\"2026-01-15T12:30:00Z\"` |\n\nFor other types, see the documentation on the types themselves.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "date": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "struct": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "string": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "nullable": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "double": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "integer": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "float": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "list": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "discriminatedUnion": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "long": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "boolean": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "objectSet": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "record": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "short": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "timestamp": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "object": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "discriminatedUnion",
                        "description": "An object where the value is one of multiple known types. A value of this type is represented by a JSON object\nwhere one property is named after the `discriminatorKey` field and the remaining properties satisfy the\nconstraints of the `fields` of the corresponding member. For example `{\"type\": \"customer\", \"customerId\": 123}`\nor `{\"type\": \"employee\", \"employeeId\": \"1ff8ceda-7354-4aea-8412-a7434164aca9\"}`.\n",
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
                            "name": "discriminatorKey",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "",
                            "children": []
                          },
                          {
                            "name": "members",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "DiscriminatedUnionMember",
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
                                "name": "DiscriminatedUnionMember",
                                "description": "The definition of a single member of a discriminated union.\n",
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
                                    "name": "discriminatorValue",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "fields",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "StructField",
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
                                        "name": "StructField",
                                        "description": "A single field for a `StructType`.\n",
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
                                            "name": "name",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "stringType",
                                              "stringType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "",
                                            "children": []
                                          },
                                          {
                                            "name": "dataType",
                                            "description": "Describes the supported schema for a piece of data, for example an event payload or the data for a context\nitem.\n\nValues of the following types are represented directly in JSON:\n\n| Type | JSON representation | Example |\n| --- | --- | --- |\n| `boolean` | A JSON boolean. | `true` |\n| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |\n| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |\n| `float` | A finite 32-bit floating-point JSON number. | `1.5` |\n| `double` | A finite 64-bit floating-point JSON number. | `3.14` |\n| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |\n| `string` | A JSON string. | `\"hello\"` |\n| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `\"2026-01-15\"` |\n| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `\"2026-01-15T12:30:00Z\"` |\n\nFor other types, see the documentation on the types themselves.\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "date": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "struct": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "string": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "nullable": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "double": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "integer": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "float": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "list": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "discriminatedUnion": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "long": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "boolean": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "objectSet": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "record": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "short": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "timestamp": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "object": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  }
                                                }
                                              }
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}",
                                            "children": []
                                          },
                                          {
                                            "name": "isOptional",
                                            "description": "If the field is optional. If absent, the field is required.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "booleanType",
                                              "booleanType": {}
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": "",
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
                      {
                        "name": "long",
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
                        "name": "boolean",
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
                        "name": "objectSet",
                        "description": "A reference to an object set containing objects of a specific object type. A value of this type is represented\nby a JSON string containing an object set RID, for example `\"ri.object-set.main.object-set.082ecf59-4302-4a75-9283-810166df1900\"`.\n",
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
                            "name": "ontologyApiName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "",
                            "children": []
                          },
                          {
                            "name": "objectTypeApiName",
                            "description": "The name of the object type in the API in camelCase format. To find the API name for your Object Type, use the\n`List object types` endpoint or check the **Ontology Manager**.\n",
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
                        "name": "record",
                        "description": "An object that supports arbitrary string keys. The values all need to have the same type. A value of this type\nis represented by a JSON object, for example `{\"first\": 1, \"second\": 2}`.\n",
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
                            "name": "valueType",
                            "description": "Describes the supported schema for a piece of data, for example an event payload or the data for a context\nitem.\n\nValues of the following types are represented directly in JSON:\n\n| Type | JSON representation | Example |\n| --- | --- | --- |\n| `boolean` | A JSON boolean. | `true` |\n| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |\n| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |\n| `float` | A finite 32-bit floating-point JSON number. | `1.5` |\n| `double` | A finite 64-bit floating-point JSON number. | `3.14` |\n| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |\n| `string` | A JSON string. | `\"hello\"` |\n| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `\"2026-01-15\"` |\n| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `\"2026-01-15T12:30:00Z\"` |\n\nFor other types, see the documentation on the types themselves.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "date": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "struct": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "string": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "nullable": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "double": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "integer": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "float": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "list": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "discriminatedUnion": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "long": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "boolean": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "objectSet": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "record": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "short": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "timestamp": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "object": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "short",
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
                        "name": "timestamp",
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
                        "name": "object",
                        "description": "A reference to an object of a specific object type in the Ontology. A value of this type is represented by a\nJSON object of the format `{\"ontologyRid\": \"ri.ontology.main.ontology.def0ca71-bafa-4a0b-9575-5174961ac9d2\", \"objectTypeApiName\": \"Customer\", \"primaryKey\": {\"customerId\": 123}}`,\nwhere `primaryKey` is an object where the keys are `propertyApiName` and the values are values of the given\nproperty type.\n",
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
                            "name": "ontologyApiName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "",
                            "children": []
                          },
                          {
                            "name": "objectTypeApiName",
                            "description": "The name of the object type in the API in camelCase format. To find the API name for your Object Type, use the\n`List object types` endpoint or check the **Ontology Manager**.\n",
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
                      }
                    ]
                  },
                  {
                    "name": "isOptional",
                    "description": "Deprecated. Use `requirement` instead.\nWhether the argument is optional. If false or absent, the argument is required unless a default value is declared.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "booleanType",
                      "booleanType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": []
                  },
                  {
                    "name": "requirement",
                    "description": "Whether the caller must provide this argument when starting an agent session.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "optional": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "required": {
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
                        "name": "optional",
                        "description": "The argument can be omitted when starting an agent session.",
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
                            "name": "defaultValue",
                            "description": "The default value used by the agent runtime if this argument is omitted when starting an agent session.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "anyType",
                              "anyType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": "{\"name\":\"Alice\"}",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "required",
                        "description": "The caller must provide this argument when starting an agent session.",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": null,
                        "children": []
                      }
                    ]
                  }
                ]
              }
            ]
          },
          {
            "name": "eventDefinitions",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "EventDefinition",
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
                "name": "EventDefinition",
                "description": "The definition of a single type of event that can be sent to an Agent. Events are used to interact with agent sessions after\nthey have been created. Event definitions are declared when the Agent is published.\n",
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
                    "name": "eventType",
                    "description": "Discriminator value which identifies the event kind.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "userMessage",
                    "children": []
                  },
                  {
                    "name": "payloadType",
                    "description": "Describes the supported schema for a piece of data, for example an event payload or the data for a context\nitem.\n\nValues of the following types are represented directly in JSON:\n\n| Type | JSON representation | Example |\n| --- | --- | --- |\n| `boolean` | A JSON boolean. | `true` |\n| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |\n| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |\n| `float` | A finite 32-bit floating-point JSON number. | `1.5` |\n| `double` | A finite 64-bit floating-point JSON number. | `3.14` |\n| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |\n| `string` | A JSON string. | `\"hello\"` |\n| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `\"2026-01-15\"` |\n| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `\"2026-01-15T12:30:00Z\"` |\n\nFor other types, see the documentation on the types themselves.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "date": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "struct": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "string": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "nullable": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "double": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "integer": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "float": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "list": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "discriminatedUnion": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "long": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "boolean": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "objectSet": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "record": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "short": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "timestamp": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "object": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}",
                    "children": [
                      {
                        "name": "date",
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
                        "name": "struct",
                        "description": "An object with fixed keys, where values can be of mixed types. A value of this type is represented by a JSON\nobject, for example `{\"entityType\": \"customer\", \"id\": 123}`.\n",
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
                            "name": "fields",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "StructField",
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
                                "name": "StructField",
                                "description": "A single field for a `StructType`.\n",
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
                                    "name": "name",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "dataType",
                                    "description": "Describes the supported schema for a piece of data, for example an event payload or the data for a context\nitem.\n\nValues of the following types are represented directly in JSON:\n\n| Type | JSON representation | Example |\n| --- | --- | --- |\n| `boolean` | A JSON boolean. | `true` |\n| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |\n| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |\n| `float` | A finite 32-bit floating-point JSON number. | `1.5` |\n| `double` | A finite 64-bit floating-point JSON number. | `3.14` |\n| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |\n| `string` | A JSON string. | `\"hello\"` |\n| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `\"2026-01-15\"` |\n| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `\"2026-01-15T12:30:00Z\"` |\n\nFor other types, see the documentation on the types themselves.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "date": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "struct": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "string": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "nullable": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "double": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "integer": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "float": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "list": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "discriminatedUnion": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "long": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "boolean": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "objectSet": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "record": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "short": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "timestamp": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "object": {
                                            "type": "objectType",
                                            "objectType": {}
                                          }
                                        }
                                      }
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}",
                                    "children": []
                                  },
                                  {
                                    "name": "isOptional",
                                    "description": "If the field is optional. If absent, the field is required.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "booleanType",
                                      "booleanType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  }
                                ]
                              }
                            ]
                          }
                        ]
                      },
                      {
                        "name": "string",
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
                        "name": "nullable",
                        "description": "A value of this type is either JSON `null` or a value represented according to `wrappedType`.\n",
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
                            "name": "wrappedType",
                            "description": "Describes the supported schema for a piece of data, for example an event payload or the data for a context\nitem.\n\nValues of the following types are represented directly in JSON:\n\n| Type | JSON representation | Example |\n| --- | --- | --- |\n| `boolean` | A JSON boolean. | `true` |\n| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |\n| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |\n| `float` | A finite 32-bit floating-point JSON number. | `1.5` |\n| `double` | A finite 64-bit floating-point JSON number. | `3.14` |\n| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |\n| `string` | A JSON string. | `\"hello\"` |\n| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `\"2026-01-15\"` |\n| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `\"2026-01-15T12:30:00Z\"` |\n\nFor other types, see the documentation on the types themselves.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "date": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "struct": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "string": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "nullable": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "double": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "integer": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "float": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "list": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "discriminatedUnion": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "long": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "boolean": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "objectSet": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "record": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "short": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "timestamp": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "object": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "double",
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
                        "name": "integer",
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
                        "name": "float",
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
                        "name": "list",
                        "description": "A list of elements where each element has the same type. A value of this type is represented by a JSON array,\nfor example `[1, 2, 3]`.\n",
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
                            "name": "elementType",
                            "description": "Describes the supported schema for a piece of data, for example an event payload or the data for a context\nitem.\n\nValues of the following types are represented directly in JSON:\n\n| Type | JSON representation | Example |\n| --- | --- | --- |\n| `boolean` | A JSON boolean. | `true` |\n| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |\n| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |\n| `float` | A finite 32-bit floating-point JSON number. | `1.5` |\n| `double` | A finite 64-bit floating-point JSON number. | `3.14` |\n| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |\n| `string` | A JSON string. | `\"hello\"` |\n| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `\"2026-01-15\"` |\n| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `\"2026-01-15T12:30:00Z\"` |\n\nFor other types, see the documentation on the types themselves.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "date": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "struct": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "string": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "nullable": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "double": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "integer": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "float": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "list": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "discriminatedUnion": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "long": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "boolean": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "objectSet": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "record": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "short": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "timestamp": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "object": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "discriminatedUnion",
                        "description": "An object where the value is one of multiple known types. A value of this type is represented by a JSON object\nwhere one property is named after the `discriminatorKey` field and the remaining properties satisfy the\nconstraints of the `fields` of the corresponding member. For example `{\"type\": \"customer\", \"customerId\": 123}`\nor `{\"type\": \"employee\", \"employeeId\": \"1ff8ceda-7354-4aea-8412-a7434164aca9\"}`.\n",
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
                            "name": "discriminatorKey",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "",
                            "children": []
                          },
                          {
                            "name": "members",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "DiscriminatedUnionMember",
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
                                "name": "DiscriminatedUnionMember",
                                "description": "The definition of a single member of a discriminated union.\n",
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
                                    "name": "discriminatorValue",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "fields",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "StructField",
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
                                        "name": "StructField",
                                        "description": "A single field for a `StructType`.\n",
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
                                            "name": "name",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "stringType",
                                              "stringType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "",
                                            "children": []
                                          },
                                          {
                                            "name": "dataType",
                                            "description": "Describes the supported schema for a piece of data, for example an event payload or the data for a context\nitem.\n\nValues of the following types are represented directly in JSON:\n\n| Type | JSON representation | Example |\n| --- | --- | --- |\n| `boolean` | A JSON boolean. | `true` |\n| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |\n| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |\n| `float` | A finite 32-bit floating-point JSON number. | `1.5` |\n| `double` | A finite 64-bit floating-point JSON number. | `3.14` |\n| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |\n| `string` | A JSON string. | `\"hello\"` |\n| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `\"2026-01-15\"` |\n| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `\"2026-01-15T12:30:00Z\"` |\n\nFor other types, see the documentation on the types themselves.\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "date": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "struct": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "string": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "nullable": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "double": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "integer": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "float": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "list": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "discriminatedUnion": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "long": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "boolean": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "objectSet": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "record": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "short": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "timestamp": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "object": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  }
                                                }
                                              }
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}",
                                            "children": []
                                          },
                                          {
                                            "name": "isOptional",
                                            "description": "If the field is optional. If absent, the field is required.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "booleanType",
                                              "booleanType": {}
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": "",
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
                      {
                        "name": "long",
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
                        "name": "boolean",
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
                        "name": "objectSet",
                        "description": "A reference to an object set containing objects of a specific object type. A value of this type is represented\nby a JSON string containing an object set RID, for example `\"ri.object-set.main.object-set.082ecf59-4302-4a75-9283-810166df1900\"`.\n",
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
                            "name": "ontologyApiName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "",
                            "children": []
                          },
                          {
                            "name": "objectTypeApiName",
                            "description": "The name of the object type in the API in camelCase format. To find the API name for your Object Type, use the\n`List object types` endpoint or check the **Ontology Manager**.\n",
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
                        "name": "record",
                        "description": "An object that supports arbitrary string keys. The values all need to have the same type. A value of this type\nis represented by a JSON object, for example `{\"first\": 1, \"second\": 2}`.\n",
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
                            "name": "valueType",
                            "description": "Describes the supported schema for a piece of data, for example an event payload or the data for a context\nitem.\n\nValues of the following types are represented directly in JSON:\n\n| Type | JSON representation | Example |\n| --- | --- | --- |\n| `boolean` | A JSON boolean. | `true` |\n| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |\n| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |\n| `float` | A finite 32-bit floating-point JSON number. | `1.5` |\n| `double` | A finite 64-bit floating-point JSON number. | `3.14` |\n| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |\n| `string` | A JSON string. | `\"hello\"` |\n| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `\"2026-01-15\"` |\n| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `\"2026-01-15T12:30:00Z\"` |\n\nFor other types, see the documentation on the types themselves.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "date": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "struct": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "string": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "nullable": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "double": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "integer": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "float": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "list": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "discriminatedUnion": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "long": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "boolean": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "objectSet": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "record": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "short": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "timestamp": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "object": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "short",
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
                        "name": "timestamp",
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
                        "name": "object",
                        "description": "A reference to an object of a specific object type in the Ontology. A value of this type is represented by a\nJSON object of the format `{\"ontologyRid\": \"ri.ontology.main.ontology.def0ca71-bafa-4a0b-9575-5174961ac9d2\", \"objectTypeApiName\": \"Customer\", \"primaryKey\": {\"customerId\": 123}}`,\nwhere `primaryKey` is an object where the keys are `propertyApiName` and the values are values of the given\nproperty type.\n",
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
                            "name": "ontologyApiName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "",
                            "children": []
                          },
                          {
                            "name": "objectTypeApiName",
                            "description": "The name of the object type in the API in camelCase format. To find the API name for your Object Type, use the\n`List object types` endpoint or check the **Ontology Manager**.\n",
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
                      }
                    ]
                  }
                ]
              }
            ]
          },
          {
            "name": "agentStateType",
            "description": "Describes the supported schema for a piece of data, for example an event payload or the data for a context\nitem.\n\nValues of the following types are represented directly in JSON:\n\n| Type | JSON representation | Example |\n| --- | --- | --- |\n| `boolean` | A JSON boolean. | `true` |\n| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |\n| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |\n| `float` | A finite 32-bit floating-point JSON number. | `1.5` |\n| `double` | A finite 64-bit floating-point JSON number. | `3.14` |\n| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |\n| `string` | A JSON string. | `\"hello\"` |\n| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `\"2026-01-15\"` |\n| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `\"2026-01-15T12:30:00Z\"` |\n\nFor other types, see the documentation on the types themselves.\n",
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "date": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "struct": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "string": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "nullable": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "double": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "integer": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "float": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "list": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "discriminatedUnion": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "long": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "boolean": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "objectSet": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "record": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "short": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "timestamp": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "object": {
                    "type": "objectType",
                    "objectType": {}
                  }
                }
              }
            },
            "required": true,
            "format": null,
            "example": "{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}",
            "children": [
              {
                "name": "date",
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
                "name": "struct",
                "description": "An object with fixed keys, where values can be of mixed types. A value of this type is represented by a JSON\nobject, for example `{\"entityType\": \"customer\", \"id\": 123}`.\n",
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
                    "name": "fields",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "StructField",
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
                        "name": "StructField",
                        "description": "A single field for a `StructType`.\n",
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
                            "name": "name",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "",
                            "children": []
                          },
                          {
                            "name": "dataType",
                            "description": "Describes the supported schema for a piece of data, for example an event payload or the data for a context\nitem.\n\nValues of the following types are represented directly in JSON:\n\n| Type | JSON representation | Example |\n| --- | --- | --- |\n| `boolean` | A JSON boolean. | `true` |\n| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |\n| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |\n| `float` | A finite 32-bit floating-point JSON number. | `1.5` |\n| `double` | A finite 64-bit floating-point JSON number. | `3.14` |\n| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |\n| `string` | A JSON string. | `\"hello\"` |\n| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `\"2026-01-15\"` |\n| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `\"2026-01-15T12:30:00Z\"` |\n\nFor other types, see the documentation on the types themselves.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "date": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "struct": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "string": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "nullable": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "double": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "integer": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "float": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "list": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "discriminatedUnion": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "long": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "boolean": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "objectSet": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "record": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "short": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "timestamp": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "object": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}",
                            "children": []
                          },
                          {
                            "name": "isOptional",
                            "description": "If the field is optional. If absent, the field is required.",
                            "generalDescription": null,
                            "type": {
                              "type": "booleanType",
                              "booleanType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": "",
                            "children": []
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "string",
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
                "name": "nullable",
                "description": "A value of this type is either JSON `null` or a value represented according to `wrappedType`.\n",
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
                    "name": "wrappedType",
                    "description": "Describes the supported schema for a piece of data, for example an event payload or the data for a context\nitem.\n\nValues of the following types are represented directly in JSON:\n\n| Type | JSON representation | Example |\n| --- | --- | --- |\n| `boolean` | A JSON boolean. | `true` |\n| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |\n| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |\n| `float` | A finite 32-bit floating-point JSON number. | `1.5` |\n| `double` | A finite 64-bit floating-point JSON number. | `3.14` |\n| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |\n| `string` | A JSON string. | `\"hello\"` |\n| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `\"2026-01-15\"` |\n| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `\"2026-01-15T12:30:00Z\"` |\n\nFor other types, see the documentation on the types themselves.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "date": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "struct": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "string": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "nullable": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "double": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "integer": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "float": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "list": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "discriminatedUnion": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "long": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "boolean": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "objectSet": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "record": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "short": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "timestamp": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "object": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}",
                    "children": []
                  }
                ]
              },
              {
                "name": "double",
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
                "name": "integer",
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
                "name": "float",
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
                "name": "list",
                "description": "A list of elements where each element has the same type. A value of this type is represented by a JSON array,\nfor example `[1, 2, 3]`.\n",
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
                    "name": "elementType",
                    "description": "Describes the supported schema for a piece of data, for example an event payload or the data for a context\nitem.\n\nValues of the following types are represented directly in JSON:\n\n| Type | JSON representation | Example |\n| --- | --- | --- |\n| `boolean` | A JSON boolean. | `true` |\n| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |\n| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |\n| `float` | A finite 32-bit floating-point JSON number. | `1.5` |\n| `double` | A finite 64-bit floating-point JSON number. | `3.14` |\n| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |\n| `string` | A JSON string. | `\"hello\"` |\n| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `\"2026-01-15\"` |\n| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `\"2026-01-15T12:30:00Z\"` |\n\nFor other types, see the documentation on the types themselves.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "date": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "struct": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "string": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "nullable": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "double": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "integer": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "float": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "list": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "discriminatedUnion": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "long": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "boolean": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "objectSet": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "record": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "short": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "timestamp": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "object": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}",
                    "children": []
                  }
                ]
              },
              {
                "name": "discriminatedUnion",
                "description": "An object where the value is one of multiple known types. A value of this type is represented by a JSON object\nwhere one property is named after the `discriminatorKey` field and the remaining properties satisfy the\nconstraints of the `fields` of the corresponding member. For example `{\"type\": \"customer\", \"customerId\": 123}`\nor `{\"type\": \"employee\", \"employeeId\": \"1ff8ceda-7354-4aea-8412-a7434164aca9\"}`.\n",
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
                    "name": "discriminatorKey",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "",
                    "children": []
                  },
                  {
                    "name": "members",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "DiscriminatedUnionMember",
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
                        "name": "DiscriminatedUnionMember",
                        "description": "The definition of a single member of a discriminated union.\n",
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
                            "name": "discriminatorValue",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "",
                            "children": []
                          },
                          {
                            "name": "fields",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "StructField",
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
                                "name": "StructField",
                                "description": "A single field for a `StructType`.\n",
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
                                    "name": "name",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "dataType",
                                    "description": "Describes the supported schema for a piece of data, for example an event payload or the data for a context\nitem.\n\nValues of the following types are represented directly in JSON:\n\n| Type | JSON representation | Example |\n| --- | --- | --- |\n| `boolean` | A JSON boolean. | `true` |\n| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |\n| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |\n| `float` | A finite 32-bit floating-point JSON number. | `1.5` |\n| `double` | A finite 64-bit floating-point JSON number. | `3.14` |\n| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |\n| `string` | A JSON string. | `\"hello\"` |\n| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `\"2026-01-15\"` |\n| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `\"2026-01-15T12:30:00Z\"` |\n\nFor other types, see the documentation on the types themselves.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "date": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "struct": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "string": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "nullable": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "double": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "integer": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "float": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "list": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "discriminatedUnion": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "long": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "boolean": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "objectSet": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "record": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "short": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "timestamp": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "object": {
                                            "type": "objectType",
                                            "objectType": {}
                                          }
                                        }
                                      }
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}",
                                    "children": []
                                  },
                                  {
                                    "name": "isOptional",
                                    "description": "If the field is optional. If absent, the field is required.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "booleanType",
                                      "booleanType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "",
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
              {
                "name": "long",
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
                "name": "boolean",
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
                "name": "objectSet",
                "description": "A reference to an object set containing objects of a specific object type. A value of this type is represented\nby a JSON string containing an object set RID, for example `\"ri.object-set.main.object-set.082ecf59-4302-4a75-9283-810166df1900\"`.\n",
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
                    "name": "ontologyApiName",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "",
                    "children": []
                  },
                  {
                    "name": "objectTypeApiName",
                    "description": "The name of the object type in the API in camelCase format. To find the API name for your Object Type, use the\n`List object types` endpoint or check the **Ontology Manager**.\n",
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
                "name": "record",
                "description": "An object that supports arbitrary string keys. The values all need to have the same type. A value of this type\nis represented by a JSON object, for example `{\"first\": 1, \"second\": 2}`.\n",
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
                    "name": "valueType",
                    "description": "Describes the supported schema for a piece of data, for example an event payload or the data for a context\nitem.\n\nValues of the following types are represented directly in JSON:\n\n| Type | JSON representation | Example |\n| --- | --- | --- |\n| `boolean` | A JSON boolean. | `true` |\n| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |\n| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |\n| `float` | A finite 32-bit floating-point JSON number. | `1.5` |\n| `double` | A finite 64-bit floating-point JSON number. | `3.14` |\n| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |\n| `string` | A JSON string. | `\"hello\"` |\n| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `\"2026-01-15\"` |\n| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `\"2026-01-15T12:30:00Z\"` |\n\nFor other types, see the documentation on the types themselves.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "date": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "struct": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "string": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "nullable": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "double": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "integer": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "float": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "list": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "discriminatedUnion": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "long": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "boolean": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "objectSet": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "record": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "short": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "timestamp": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "object": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}",
                    "children": []
                  }
                ]
              },
              {
                "name": "short",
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
                "name": "timestamp",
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
                "name": "object",
                "description": "A reference to an object of a specific object type in the Ontology. A value of this type is represented by a\nJSON object of the format `{\"ontologyRid\": \"ri.ontology.main.ontology.def0ca71-bafa-4a0b-9575-5174961ac9d2\", \"objectTypeApiName\": \"Customer\", \"primaryKey\": {\"customerId\": 123}}`,\nwhere `primaryKey` is an object where the keys are `propertyApiName` and the values are values of the given\nproperty type.\n",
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
                    "name": "ontologyApiName",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "",
                    "children": []
                  },
                  {
                    "name": "objectTypeApiName",
                    "description": "The name of the object type in the API in camelCase format. To find the API name for your Object Type, use the\n`List object types` endpoint or check the **Ontology Manager**.\n",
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
              }
            ]
          },
          {
            "name": "contextItemDefinitions",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "ContextItemDefinition",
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
                "name": "ContextItemDefinition",
                "description": "The definition of a single type of context item that the Agent supports. Context items are a strongly typed unit of context\ndata in a session, and can be used to build rich UIs for sessions. Context items definitions are declared when the Agent is published.\n",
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
                    "name": "contextItemType",
                    "description": "Discriminator value which identifies the context item kind.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "message",
                    "children": []
                  },
                  {
                    "name": "dataType",
                    "description": "Describes the supported schema for a piece of data, for example an event payload or the data for a context\nitem.\n\nValues of the following types are represented directly in JSON:\n\n| Type | JSON representation | Example |\n| --- | --- | --- |\n| `boolean` | A JSON boolean. | `true` |\n| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |\n| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |\n| `float` | A finite 32-bit floating-point JSON number. | `1.5` |\n| `double` | A finite 64-bit floating-point JSON number. | `3.14` |\n| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |\n| `string` | A JSON string. | `\"hello\"` |\n| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `\"2026-01-15\"` |\n| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `\"2026-01-15T12:30:00Z\"` |\n\nFor other types, see the documentation on the types themselves.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "date": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "struct": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "string": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "nullable": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "double": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "integer": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "float": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "list": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "discriminatedUnion": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "long": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "boolean": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "objectSet": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "record": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "short": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "timestamp": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "object": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}",
                    "children": [
                      {
                        "name": "date",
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
                        "name": "struct",
                        "description": "An object with fixed keys, where values can be of mixed types. A value of this type is represented by a JSON\nobject, for example `{\"entityType\": \"customer\", \"id\": 123}`.\n",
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
                            "name": "fields",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "StructField",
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
                                "name": "StructField",
                                "description": "A single field for a `StructType`.\n",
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
                                    "name": "name",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "dataType",
                                    "description": "Describes the supported schema for a piece of data, for example an event payload or the data for a context\nitem.\n\nValues of the following types are represented directly in JSON:\n\n| Type | JSON representation | Example |\n| --- | --- | --- |\n| `boolean` | A JSON boolean. | `true` |\n| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |\n| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |\n| `float` | A finite 32-bit floating-point JSON number. | `1.5` |\n| `double` | A finite 64-bit floating-point JSON number. | `3.14` |\n| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |\n| `string` | A JSON string. | `\"hello\"` |\n| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `\"2026-01-15\"` |\n| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `\"2026-01-15T12:30:00Z\"` |\n\nFor other types, see the documentation on the types themselves.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "date": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "struct": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "string": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "nullable": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "double": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "integer": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "float": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "list": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "discriminatedUnion": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "long": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "boolean": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "objectSet": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "record": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "short": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "timestamp": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "object": {
                                            "type": "objectType",
                                            "objectType": {}
                                          }
                                        }
                                      }
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}",
                                    "children": []
                                  },
                                  {
                                    "name": "isOptional",
                                    "description": "If the field is optional. If absent, the field is required.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "booleanType",
                                      "booleanType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  }
                                ]
                              }
                            ]
                          }
                        ]
                      },
                      {
                        "name": "string",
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
                        "name": "nullable",
                        "description": "A value of this type is either JSON `null` or a value represented according to `wrappedType`.\n",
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
                            "name": "wrappedType",
                            "description": "Describes the supported schema for a piece of data, for example an event payload or the data for a context\nitem.\n\nValues of the following types are represented directly in JSON:\n\n| Type | JSON representation | Example |\n| --- | --- | --- |\n| `boolean` | A JSON boolean. | `true` |\n| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |\n| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |\n| `float` | A finite 32-bit floating-point JSON number. | `1.5` |\n| `double` | A finite 64-bit floating-point JSON number. | `3.14` |\n| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |\n| `string` | A JSON string. | `\"hello\"` |\n| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `\"2026-01-15\"` |\n| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `\"2026-01-15T12:30:00Z\"` |\n\nFor other types, see the documentation on the types themselves.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "date": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "struct": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "string": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "nullable": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "double": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "integer": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "float": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "list": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "discriminatedUnion": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "long": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "boolean": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "objectSet": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "record": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "short": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "timestamp": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "object": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "double",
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
                        "name": "integer",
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
                        "name": "float",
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
                        "name": "list",
                        "description": "A list of elements where each element has the same type. A value of this type is represented by a JSON array,\nfor example `[1, 2, 3]`.\n",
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
                            "name": "elementType",
                            "description": "Describes the supported schema for a piece of data, for example an event payload or the data for a context\nitem.\n\nValues of the following types are represented directly in JSON:\n\n| Type | JSON representation | Example |\n| --- | --- | --- |\n| `boolean` | A JSON boolean. | `true` |\n| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |\n| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |\n| `float` | A finite 32-bit floating-point JSON number. | `1.5` |\n| `double` | A finite 64-bit floating-point JSON number. | `3.14` |\n| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |\n| `string` | A JSON string. | `\"hello\"` |\n| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `\"2026-01-15\"` |\n| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `\"2026-01-15T12:30:00Z\"` |\n\nFor other types, see the documentation on the types themselves.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "date": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "struct": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "string": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "nullable": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "double": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "integer": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "float": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "list": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "discriminatedUnion": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "long": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "boolean": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "objectSet": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "record": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "short": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "timestamp": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "object": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "discriminatedUnion",
                        "description": "An object where the value is one of multiple known types. A value of this type is represented by a JSON object\nwhere one property is named after the `discriminatorKey` field and the remaining properties satisfy the\nconstraints of the `fields` of the corresponding member. For example `{\"type\": \"customer\", \"customerId\": 123}`\nor `{\"type\": \"employee\", \"employeeId\": \"1ff8ceda-7354-4aea-8412-a7434164aca9\"}`.\n",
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
                            "name": "discriminatorKey",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "",
                            "children": []
                          },
                          {
                            "name": "members",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "DiscriminatedUnionMember",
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
                                "name": "DiscriminatedUnionMember",
                                "description": "The definition of a single member of a discriminated union.\n",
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
                                    "name": "discriminatorValue",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "fields",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "StructField",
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
                                        "name": "StructField",
                                        "description": "A single field for a `StructType`.\n",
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
                                            "name": "name",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "stringType",
                                              "stringType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "",
                                            "children": []
                                          },
                                          {
                                            "name": "dataType",
                                            "description": "Describes the supported schema for a piece of data, for example an event payload or the data for a context\nitem.\n\nValues of the following types are represented directly in JSON:\n\n| Type | JSON representation | Example |\n| --- | --- | --- |\n| `boolean` | A JSON boolean. | `true` |\n| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |\n| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |\n| `float` | A finite 32-bit floating-point JSON number. | `1.5` |\n| `double` | A finite 64-bit floating-point JSON number. | `3.14` |\n| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |\n| `string` | A JSON string. | `\"hello\"` |\n| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `\"2026-01-15\"` |\n| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `\"2026-01-15T12:30:00Z\"` |\n\nFor other types, see the documentation on the types themselves.\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "unionType",
                                              "unionType": {
                                                "subTypes": {
                                                  "date": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "struct": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "string": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "nullable": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "double": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "integer": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "float": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "list": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "discriminatedUnion": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "long": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "boolean": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "objectSet": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "record": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "short": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "timestamp": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  },
                                                  "object": {
                                                    "type": "objectType",
                                                    "objectType": {}
                                                  }
                                                }
                                              }
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}",
                                            "children": []
                                          },
                                          {
                                            "name": "isOptional",
                                            "description": "If the field is optional. If absent, the field is required.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "booleanType",
                                              "booleanType": {}
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": "",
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
                      {
                        "name": "long",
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
                        "name": "boolean",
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
                        "name": "objectSet",
                        "description": "A reference to an object set containing objects of a specific object type. A value of this type is represented\nby a JSON string containing an object set RID, for example `\"ri.object-set.main.object-set.082ecf59-4302-4a75-9283-810166df1900\"`.\n",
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
                            "name": "ontologyApiName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "",
                            "children": []
                          },
                          {
                            "name": "objectTypeApiName",
                            "description": "The name of the object type in the API in camelCase format. To find the API name for your Object Type, use the\n`List object types` endpoint or check the **Ontology Manager**.\n",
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
                        "name": "record",
                        "description": "An object that supports arbitrary string keys. The values all need to have the same type. A value of this type\nis represented by a JSON object, for example `{\"first\": 1, \"second\": 2}`.\n",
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
                            "name": "valueType",
                            "description": "Describes the supported schema for a piece of data, for example an event payload or the data for a context\nitem.\n\nValues of the following types are represented directly in JSON:\n\n| Type | JSON representation | Example |\n| --- | --- | --- |\n| `boolean` | A JSON boolean. | `true` |\n| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |\n| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |\n| `float` | A finite 32-bit floating-point JSON number. | `1.5` |\n| `double` | A finite 64-bit floating-point JSON number. | `3.14` |\n| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |\n| `string` | A JSON string. | `\"hello\"` |\n| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `\"2026-01-15\"` |\n| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `\"2026-01-15T12:30:00Z\"` |\n\nFor other types, see the documentation on the types themselves.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "date": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "struct": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "string": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "nullable": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "double": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "integer": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "float": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "list": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "discriminatedUnion": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "long": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "boolean": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "objectSet": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "record": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "short": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "timestamp": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "object": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "short",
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
                        "name": "timestamp",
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
                        "name": "object",
                        "description": "A reference to an object of a specific object type in the Ontology. A value of this type is represented by a\nJSON object of the format `{\"ontologyRid\": \"ri.ontology.main.ontology.def0ca71-bafa-4a0b-9575-5174961ac9d2\", \"objectTypeApiName\": \"Customer\", \"primaryKey\": {\"customerId\": 123}}`,\nwhere `primaryKey` is an object where the keys are `propertyApiName` and the values are values of the given\nproperty type.\n",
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
                            "name": "ontologyApiName",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "",
                            "children": []
                          },
                          {
                            "name": "objectTypeApiName",
                            "description": "The name of the object type in the API in camelCase format. To find the API name for your Object Type, use the\n`List object types` endpoint or check the **Ontology Manager**.\n",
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
                      }
                    ]
                  }
                ]
              }
            ]
          }
        ]
      },
      "example": "{\"eventDefinitions\":[{\"eventType\":\"userMessage\",\"payloadType\":{\"type\":\"struct\",\"fields\":[{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}}],\"createdBy\":\"f05f8da4-b84c-4fca-9c77-8af0b13d11de\",\"contextItemDefinitions\":[{\"contextItemType\":\"message\",\"dataType\":{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]}}],\"agentStateType\":{\"type\":\"struct\",\"fields\":[{\"name\":\"role\",\"dataType\":{\"type\":\"string\"}},{\"name\":\"text\",\"dataType\":{\"type\":\"string\"}}]},\"createdTime\":\"2003-05-06T12:34:56.789Z\",\"argumentDefinitions\":[{\"name\":\"customer\",\"dataType\":{\"type\":\"string\"},\"requirement\":{\"type\":\"required\"}}],\"version\":\"1.2.0\"}"
    },
    "errorResponses": [
      {
        "name": "AgentDefinitionNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Agent could not be found.",
        "parameters": [
          "agentDefinitionApiName"
        ]
      },
      {
        "name": "OntologyNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested Ontology is not found, or the client token does not have access to it.",
        "parameters": [
          "ontologyRid",
          "apiName"
        ]
      },
      {
        "name": "ObjectTypeNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The requested object type is not found, or the client token does not have access to it.",
        "parameters": [
          "objectType",
          "objectTypeRid"
        ]
      },
      {
        "name": "UnsupportedDataType",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The Agent definition version contains a data type that is not supported by this API.",
        "parameters": [
          "dataType"
        ]
      },
      {
        "name": "AgentDefinitionVersionNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given AgentDefinitionVersion could not be found.",
        "parameters": [
          "agentDefinitionVersionVersion",
          "agentDefinitionApiName"
        ]
      }
    ]
  }
}
```
