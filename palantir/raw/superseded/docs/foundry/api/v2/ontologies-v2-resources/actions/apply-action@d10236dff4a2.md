---
title: "Apply Action"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/actions/apply-action/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Apply Action

`POST /api/v2/ontologies/{ontology}/actions/{action}/apply`

Operation: `v2.applyActionV2`

Applies an action using the given parameters. 

Changes to objects or links stored in Object Storage V1 are eventually consistent and may take some time to be visible.
Edits to objects or links in Object Storage V2 will be visible immediately after the action completes.

Note that a 200 HTTP status code only indicates that the request was received and processed by the server. 
See the validation result in the response body to determine if the action was applied successfully.

Omitted parameters use their configured [default values](/docs/foundry/action-types/parameters-default-value/).
Without a configured default, omitted scalar parameters resolve to null and list parameters resolve to empty lists.
Passing null explicitly does not use the parameter's default value. The resolved values must pass action validation.

For rules-based actions, a property edit configured to use a parameter writes the resolved parameter value.
Omitting that parameter does not by itself preserve the property's existing value.


Third-party applications using this endpoint via OAuth2 must request the following operation scopes: `api:ontologies-read api:ontologies-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.applyActionV2",
    "path": "/api/v2/ontologies/{ontology}/actions/{action}/apply",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Applies an action using the given parameters. \n\nChanges to objects or links stored in Object Storage V1 are eventually consistent and may take some time to be visible.\nEdits to objects or links in Object Storage V2 will be visible immediately after the action completes.\n\nNote that a 200 HTTP status code only indicates that the request was received and processed by the server. \nSee the validation result in the response body to determine if the action was applied successfully.\n\nOmitted parameters use their configured [default values](/docs/foundry/action-types/parameters-default-value/).\nWithout a configured default, omitted scalar parameters resolve to null and list parameters resolve to empty lists.\nPassing null explicitly does not use the parameter's default value. The resolved values must pass action validation.\n\nFor rules-based actions, a property edit configured to use a parameter writes the resolved parameter value.\nOmitting that parameter does not by itself preserve the property's existing value.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scopes: `api:ontologies-read api:ontologies-write`.\n",
    "scopes": [
      {
        "name": "api:ontologies-read"
      },
      {
        "name": "api:ontologies-write"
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
        "name": "action",
        "description": "The API name of the action to apply. To find the API name for your action, use the **List action types**\nendpoint or check the **Ontology Manager**.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "rename-employee",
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
      },
      {
        "name": "transactionId",
        "description": "The ID of an Ontology transaction to apply the action against.\nTransactions are an experimental feature and all workflows may not be supported.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": false,
        "format": null,
        "example": "",
        "children": []
      },
      {
        "name": "scenarioRid",
        "description": "The resource identifier of an ontology scenario to apply the action against.\n",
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
        "example": "ri.actions..scenario.a1b2c3d4-e5f6-7890-abcd-ef1234567890",
        "children": []
      },
      {
        "name": "branch",
        "description": "The Foundry branch to apply the action against. If not specified, the default branch is used.\nBranches are an experimental feature and not all workflows are supported.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": false,
        "format": null,
        "example": "ri.branch..branch.d827184f-ee0e-4351-8b70-efbe51e07252",
        "children": []
      }
    ],
    "request": {
      "body": {
        "name": "ApplyActionRequestV2",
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
            "name": "options",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": false,
            "format": null,
            "example": "",
            "children": [
              {
                "name": "mode",
                "description": "If not specified, defaults to `VALIDATE_AND_EXECUTE`.",
                "generalDescription": null,
                "type": {
                  "type": "enumType",
                  "enumType": {
                    "items": [
                      "VALIDATE_ONLY",
                      "VALIDATE_AND_EXECUTE"
                    ]
                  }
                },
                "required": false,
                "format": null,
                "example": "",
                "children": []
              },
              {
                "name": "returnEdits",
                "description": "If not specified, defaults to `NONE`.",
                "generalDescription": null,
                "type": {
                  "type": "enumType",
                  "enumType": {
                    "items": [
                      "ALL",
                      "ALL_V2_WITH_DELETIONS",
                      "NONE"
                    ]
                  }
                },
                "required": false,
                "format": null,
                "example": "",
                "children": []
              }
            ]
          },
          {
            "name": "parameters",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "ParameterId",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "DataValue",
                "mapValueType": {
                  "type": "anyType",
                  "anyType": {}
                }
              }
            },
            "required": false,
            "format": null,
            "example": "",
            "children": [
              {
                "name": "ParameterId",
                "description": "The unique identifier of the parameter. Parameters are used as inputs when an action or query is applied.\nParameters can be viewed and managed in the **Ontology Manager**.\n",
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
                "example": null,
                "children": []
              },
              {
                "name": "DataValue",
                "description": "Represents the value of data in the following format. Note that these values can be nested, for example an array of structs.\n| Type                                | JSON encoding                                         | Example                                                                                                                                                       |\n|-------------------------------------|-------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|\n| Array                               | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Attachment                          | string                                                | `\"ri.attachments.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"`                                                                                       |\n| Boolean                             | boolean                                               | `true`                                                                                                                                                        |\n| Byte                                | number                                                | `31`                                                                                                                                                          |\n| CipherText                          | string                                                | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"` |\n| Date                                | ISO 8601 extended local date string                   | `\"2021-05-01\"`                                                                                                                                                |\n| Decimal                             | string                                                | `\"2.718281828\"`                                                                                                                                               |\n| Double                              | number                                                | `3.14159265`                                                                                                                                                  |\n| EntrySet                            | array of JSON objects                                 | `[{\"key\": \"EMP1234\", \"value\": \"true\"}, {\"key\": \"EMP4444\", \"value\": \"false\"}]`                                                                                 |\n| Float                               | number                                                | `3.14159265`                                                                                                                                                  |\n| Geoshape                            | GeoJSON geometry, as an object or string              | `{\"type\": \"Point\", \"coordinates\": [102.0, 0.5]}`                                                                                                              |\n| Integer                             | number                                                | `238940`                                                                                                                                                      |\n| Long                                | string                                                | `\"58319870951433\"`                                                                                                                                            |\n| Marking                             | string                                                | `\"MU\"`                                                                                                                                                        |\n| Null                                | null                                                  | `null`                                                                                                                                                        |\n| Object Set                          | string OR the object set definition                   | `ri.object-set.main.versioned-object-set.h13274m8-23f5-431c-8aee-a4554157c57z`                                                                                |\n| Ontology Object Reference           | JSON encoding of the object's primary key             | `10033123` or `\"EMP1234\"`                                                                                                                                     |\n| Ontology Interface Object Reference | JSON encoding of the object's API name and primary key| `{\"objectTypeApiName\":\"Employee\", \"primaryKeyValue\":\"EMP1234\"}`                                                                                               |\n| Ontology Object Type Reference      | string of the object type's api name                  | `\"Employee\"`                                                                                                                                                  |\n| Scenario Reference                  | string of the scenario RID                            | `\"ri.actions..scenario.cf2a8a49-8b56-446d-ab04-a6bc7fadef48\"`                                                                                                 |\n| Set                                 | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Short                               | number                                                | `8739`                                                                                                                                                        |\n| String                              | string                                                | `\"Call me Ishmael\"`                                                                                                                                           |\n| Struct                              | JSON object                                           | `{\"name\": \"John Doe\", \"age\": 42}`                                                                                                                             |\n| TwoDimensionalAggregation           | JSON object                                           | `{\"groups\": [{\"key\": \"alpha\", \"value\": 100}, {\"key\": \"beta\", \"value\": 101}]}`                                                                                 |\n| ThreeDimensionalAggregation         | JSON object                                           | `{\"groups\": [{\"key\": \"NYC\", \"groups\": [{\"key\": \"Engineer\", \"value\" : 100}]}]}`                                                                                |\n| Timestamp                           | ISO 8601 extended offset date-time string in UTC zone | `\"2021-01-04T05:00:00Z\"`                                                                                                                                      |\n| Time Series Reference               | seriesId string or JSON object                        | `\"sensor-123\"`, `{\"seriesId\": \"sensor-123\", \"syncRid\": \"ri.time-series-catalog.main.sync.2f944bae-5851-4204-8615-920c969a9f2e\"}`, or `{\"templateRid\": \"ri.time-series-catalog.main.template.2f944bae-5851-4204-8615-920c969a9f2e\", \"templateVersion\": \"1\"}` |\n",
                "generalDescription": null,
                "type": {
                  "type": "anyType",
                  "anyType": {}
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
      "example": "{\"parameters\":{\"id\":80060,\"newName\":\"Anna Smith-Doe\"}}"
    },
    "response": {
      "body": {
        "name": "SyncApplyActionResponseV2",
        "description": "Success response.",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"operationId\":\"ri.actions.main.action.c61d9ab5-2919-4127-a0a1-ac64c0ce6367\",\"validation\":{\"result\":\"VALID\"},\"parameters\":{\"id\":{\"evaluatedConstraints\":[],\"result\":\"VALID\",\"required\":true},\"newName\":{\"evaluatedConstraints\":[],\"result\":\"VALID\",\"required\":true}},\"returnValue\":\"Anna Smith-Doe\"}",
        "children": [
          {
            "name": "operationId",
            "description": null,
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
            "name": "validation",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": false,
            "format": null,
            "example": "",
            "children": [
              {
                "name": "result",
                "description": "Represents the state of a validation.\n",
                "generalDescription": null,
                "type": {
                  "type": "enumType",
                  "enumType": {
                    "items": [
                      "VALID",
                      "INVALID"
                    ]
                  }
                },
                "required": true,
                "format": null,
                "example": "",
                "children": []
              },
              {
                "name": "submissionCriteria",
                "description": null,
                "generalDescription": null,
                "type": {
                  "type": "listType",
                  "listType": {
                    "listItemAlias": "SubmissionCriteriaEvaluation",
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
                    "name": "SubmissionCriteriaEvaluation",
                    "description": "Contains the status of the **submission criteria**.\n**Submission criteria** are the prerequisites that need to be satisfied before an Action can be applied.\nThese are configured in the **Ontology Manager**.\n",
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
                        "name": "configuredFailureMessage",
                        "description": "The message indicating one of the **submission criteria** was not satisfied.\nThis is configured per **submission criteria** in the **Ontology Manager**.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "result",
                        "description": "Represents the state of a validation.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "VALID",
                              "INVALID"
                            ]
                          }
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
                "name": "parameters",
                "description": null,
                "generalDescription": null,
                "type": {
                  "type": "mapType",
                  "mapType": {
                    "mapKeyAlias": "ParameterId",
                    "mapKeyType": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "mapValueAlias": "ParameterEvaluationResult",
                    "mapValueType": {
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
                    "name": "ParameterId",
                    "description": "The unique identifier of the parameter. Parameters are used as inputs when an action or query is applied.\nParameters can be viewed and managed in the **Ontology Manager**.\n",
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
                    "example": null,
                    "children": []
                  },
                  {
                    "name": "ParameterEvaluationResult",
                    "description": "Represents the validity of a parameter against the configured constraints.",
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
                        "name": "result",
                        "description": "Represents the state of a validation.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "VALID",
                              "INVALID"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "evaluatedConstraints",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "ParameterEvaluatedConstraint",
                            "listItemType": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "struct": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "oneOf": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "array": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "groupMember": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "objectPropertyValue": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "range": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "arraySize": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "objectQueryResult": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "stringLength": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "stringRegexMatch": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "unevaluable": {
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
                            "name": "ParameterEvaluatedConstraint",
                            "description": "A constraint that an action parameter value must satisfy in order to be considered valid.\nConstraints can be configured on action parameters in the **Ontology Manager**. \nApplicable constraints are determined dynamically based on parameter inputs. \nParameter values are evaluated against the final set of constraints.\n\nThe type of the constraint.\n| Type                  | Description                                                                                                                                                                                                                     |\n|-----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|\n| `arraySize`           | The parameter expects an array of values and the size of the array must fall within the defined range.                                                                                                                          |\n| `groupMember`         | The parameter value must be the user id of a member belonging to at least one of the groups defined by the constraint.                                                                                                          |\n| `objectPropertyValue` | The parameter value must be a property value of an object found within an object set.                                                                                                                                           |\n| `objectQueryResult`   | The parameter value must be the primary key of an object found within an object set.                                                                                                                                            |\n| `oneOf`               | The parameter has a manually predefined set of options.                                                                                                                                                                         |\n| `range`               | The parameter value must be within the defined range.                                                                                                                                                                           |\n| `stringLength`        | The parameter value must have a length within the defined range.                                                                                                                                                                |\n| `stringRegexMatch`    | The parameter value must match a predefined regular expression.                                                                                                                                                                 |\n| `unevaluable`         | The parameter cannot be evaluated because it depends on another parameter or object set that can't be evaluated. This can happen when a parameter's allowed values are defined by another parameter that is missing or invalid. |\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "struct": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "oneOf": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "array": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "groupMember": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "objectPropertyValue": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "range": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "arraySize": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "objectQueryResult": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "stringLength": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "stringRegexMatch": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "unevaluable": {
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
                                "name": "struct",
                                "description": "Represents the validity of a singleton struct parameter.",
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
                                    "name": "structFields",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "mapType",
                                      "mapType": {
                                        "mapKeyAlias": "StructParameterFieldApiName",
                                        "mapKeyType": {
                                          "type": "stringType",
                                          "stringType": {}
                                        },
                                        "mapValueAlias": "StructFieldEvaluationResult",
                                        "mapValueType": {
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
                                        "name": "StructParameterFieldApiName",
                                        "description": "The unique identifier of the struct parameter field.\n",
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
                                        "example": null,
                                        "children": []
                                      },
                                      {
                                        "name": "StructFieldEvaluationResult",
                                        "description": "Represents the validity of a struct parameter's fields against the configured constraints.",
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
                                            "name": "result",
                                            "description": "Represents the state of a validation.\n",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "enumType",
                                              "enumType": {
                                                "items": [
                                                  "VALID",
                                                  "INVALID"
                                                ]
                                              }
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "",
                                            "children": []
                                          },
                                          {
                                            "name": "evaluatedConstraints",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "listType",
                                              "listType": {
                                                "listItemAlias": "StructFieldEvaluatedConstraint",
                                                "listItemType": {
                                                  "type": "unionType",
                                                  "unionType": {
                                                    "subTypes": {
                                                      "oneOf": {
                                                        "type": "objectType",
                                                        "objectType": {}
                                                      },
                                                      "range": {
                                                        "type": "objectType",
                                                        "objectType": {}
                                                      },
                                                      "objectQueryResult": {
                                                        "type": "objectType",
                                                        "objectType": {}
                                                      },
                                                      "stringLength": {
                                                        "type": "objectType",
                                                        "objectType": {}
                                                      },
                                                      "stringRegexMatch": {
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
                                                "name": "StructFieldEvaluatedConstraint",
                                                "description": "A constraint that an action struct parameter field value must satisfy in order to be considered valid.\nConstraints can be configured on fields of struct parameters in the **Ontology Manager**. \nApplicable constraints are determined dynamically based on parameter inputs. \nParameter values are evaluated against the final set of constraints.\n\nThe type of the constraint.\n| Type                  | Description                                                                                                                                                                                                                     |\n|-----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|\n| `oneOf`               | The struct parameter field has a manually predefined set of options.                                                                                                                                                            |\n| `range`               | The struct parameter field value must be within the defined range.                                                                                                                                                              |\n| `stringLength`        | The struct parameter field value must have a length within the defined range.                                                                                                                                                   |\n| `stringRegexMatch`    | The struct parameter field value must match a predefined regular expression.                                                                                                                                                    |\n| `objectQueryResult`   | The struct parameter field value must be the primary key of an object found within an object set.                                                                                                                               |\n",
                                                "generalDescription": null,
                                                "type": {
                                                  "type": "unionType",
                                                  "unionType": {
                                                    "subTypes": {
                                                      "oneOf": {
                                                        "type": "objectType",
                                                        "objectType": {}
                                                      },
                                                      "range": {
                                                        "type": "objectType",
                                                        "objectType": {}
                                                      },
                                                      "objectQueryResult": {
                                                        "type": "objectType",
                                                        "objectType": {}
                                                      },
                                                      "stringLength": {
                                                        "type": "objectType",
                                                        "objectType": {}
                                                      },
                                                      "stringRegexMatch": {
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
                                                    "name": "oneOf",
                                                    "description": "The parameter has a manually predefined set of options.\n",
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
                                                        "name": "options",
                                                        "description": null,
                                                        "generalDescription": null,
                                                        "type": {
                                                          "type": "listType",
                                                          "listType": {
                                                            "listItemAlias": "ParameterOption",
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
                                                            "name": "ParameterOption",
                                                            "description": "A possible value for the parameter. This is defined in the **Ontology Manager** by Actions admins.\n",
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
                                                                "name": "displayName",
                                                                "description": "The display name of the entity.",
                                                                "generalDescription": null,
                                                                "type": {
                                                                  "type": "stringType",
                                                                  "stringType": {}
                                                                },
                                                                "required": false,
                                                                "format": null,
                                                                "example": "",
                                                                "children": []
                                                              },
                                                              {
                                                                "name": "value",
                                                                "description": "An allowed configured value for a parameter within an action.",
                                                                "generalDescription": null,
                                                                "type": {
                                                                  "type": "anyType",
                                                                  "anyType": {}
                                                                },
                                                                "required": false,
                                                                "format": null,
                                                                "example": "",
                                                                "children": []
                                                              }
                                                            ]
                                                          }
                                                        ]
                                                      },
                                                      {
                                                        "name": "otherValuesAllowed",
                                                        "description": "A flag denoting whether custom, user provided values will be considered valid. This is configured via the **Allowed \"Other\" value** toggle in the **Ontology Manager**.",
                                                        "generalDescription": null,
                                                        "type": {
                                                          "type": "booleanType",
                                                          "booleanType": {}
                                                        },
                                                        "required": true,
                                                        "format": null,
                                                        "example": "",
                                                        "children": []
                                                      }
                                                    ]
                                                  },
                                                  {
                                                    "name": "range",
                                                    "description": "The parameter value must be within the defined range.\n",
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
                                                        "name": "lt",
                                                        "description": "Less than",
                                                        "generalDescription": null,
                                                        "type": {
                                                          "type": "anyType",
                                                          "anyType": {}
                                                        },
                                                        "required": false,
                                                        "format": null,
                                                        "example": "",
                                                        "children": []
                                                      },
                                                      {
                                                        "name": "lte",
                                                        "description": "Less than or equal",
                                                        "generalDescription": null,
                                                        "type": {
                                                          "type": "anyType",
                                                          "anyType": {}
                                                        },
                                                        "required": false,
                                                        "format": null,
                                                        "example": "",
                                                        "children": []
                                                      },
                                                      {
                                                        "name": "gt",
                                                        "description": "Greater than",
                                                        "generalDescription": null,
                                                        "type": {
                                                          "type": "anyType",
                                                          "anyType": {}
                                                        },
                                                        "required": false,
                                                        "format": null,
                                                        "example": "",
                                                        "children": []
                                                      },
                                                      {
                                                        "name": "gte",
                                                        "description": "Greater than or equal",
                                                        "generalDescription": null,
                                                        "type": {
                                                          "type": "anyType",
                                                          "anyType": {}
                                                        },
                                                        "required": false,
                                                        "format": null,
                                                        "example": "",
                                                        "children": []
                                                      }
                                                    ]
                                                  },
                                                  {
                                                    "name": "objectQueryResult",
                                                    "description": "The parameter value must be the primary key of an object found within an object set.\n",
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
                                                    "name": "stringLength",
                                                    "description": "The parameter value must have a length within the defined range.\n*This range is always inclusive.*\n",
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
                                                        "name": "lt",
                                                        "description": "Less than",
                                                        "generalDescription": null,
                                                        "type": {
                                                          "type": "anyType",
                                                          "anyType": {}
                                                        },
                                                        "required": false,
                                                        "format": null,
                                                        "example": "",
                                                        "children": []
                                                      },
                                                      {
                                                        "name": "lte",
                                                        "description": "Less than or equal",
                                                        "generalDescription": null,
                                                        "type": {
                                                          "type": "anyType",
                                                          "anyType": {}
                                                        },
                                                        "required": false,
                                                        "format": null,
                                                        "example": "",
                                                        "children": []
                                                      },
                                                      {
                                                        "name": "gt",
                                                        "description": "Greater than",
                                                        "generalDescription": null,
                                                        "type": {
                                                          "type": "anyType",
                                                          "anyType": {}
                                                        },
                                                        "required": false,
                                                        "format": null,
                                                        "example": "",
                                                        "children": []
                                                      },
                                                      {
                                                        "name": "gte",
                                                        "description": "Greater than or equal",
                                                        "generalDescription": null,
                                                        "type": {
                                                          "type": "anyType",
                                                          "anyType": {}
                                                        },
                                                        "required": false,
                                                        "format": null,
                                                        "example": "",
                                                        "children": []
                                                      }
                                                    ]
                                                  },
                                                  {
                                                    "name": "stringRegexMatch",
                                                    "description": "The parameter value must match a predefined regular expression.\n",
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
                                                        "description": "The regular expression configured in the **Ontology Manager**.",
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
                                                        "name": "configuredFailureMessage",
                                                        "description": "The message indicating that the regular expression was not matched.\nThis is configured per parameter in the **Ontology Manager**.\n",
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
                                                  }
                                                ]
                                              }
                                            ]
                                          },
                                          {
                                            "name": "required",
                                            "description": "Represents whether the parameter is a required input to the action.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "booleanType",
                                              "booleanType": {}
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
                              },
                              {
                                "name": "oneOf",
                                "description": "The parameter has a manually predefined set of options.\n",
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
                                    "name": "options",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "ParameterOption",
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
                                        "name": "ParameterOption",
                                        "description": "A possible value for the parameter. This is defined in the **Ontology Manager** by Actions admins.\n",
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
                                            "name": "displayName",
                                            "description": "The display name of the entity.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "stringType",
                                              "stringType": {}
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": "",
                                            "children": []
                                          },
                                          {
                                            "name": "value",
                                            "description": "An allowed configured value for a parameter within an action.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "anyType",
                                              "anyType": {}
                                            },
                                            "required": false,
                                            "format": null,
                                            "example": "",
                                            "children": []
                                          }
                                        ]
                                      }
                                    ]
                                  },
                                  {
                                    "name": "otherValuesAllowed",
                                    "description": "A flag denoting whether custom, user provided values will be considered valid. This is configured via the **Allowed \"Other\" value** toggle in the **Ontology Manager**.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "booleanType",
                                      "booleanType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "array",
                                "description": "Evaluated constraints of array parameters that support per-entry constraint evaluations.",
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
                                    "name": "entries",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "listType",
                                      "listType": {
                                        "listItemAlias": "ArrayEntryEvaluatedConstraint",
                                        "listItemType": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "struct": {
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
                                        "name": "ArrayEntryEvaluatedConstraint",
                                        "description": "Evaluated constraints for entries of array parameters for which per-entry evaluation is supported.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "unionType",
                                          "unionType": {
                                            "subTypes": {
                                              "struct": {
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
                                            "name": "struct",
                                            "description": "Represents the validity of a singleton struct parameter.",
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
                                                "name": "structFields",
                                                "description": null,
                                                "generalDescription": null,
                                                "type": {
                                                  "type": "mapType",
                                                  "mapType": {
                                                    "mapKeyAlias": "StructParameterFieldApiName",
                                                    "mapKeyType": {
                                                      "type": "stringType",
                                                      "stringType": {}
                                                    },
                                                    "mapValueAlias": "StructFieldEvaluationResult",
                                                    "mapValueType": {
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
                                                    "name": "StructParameterFieldApiName",
                                                    "description": "The unique identifier of the struct parameter field.\n",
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
                                                    "example": null,
                                                    "children": []
                                                  },
                                                  {
                                                    "name": "StructFieldEvaluationResult",
                                                    "description": "Represents the validity of a struct parameter's fields against the configured constraints.",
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
                                                        "name": "result",
                                                        "description": "Represents the state of a validation.\n",
                                                        "generalDescription": null,
                                                        "type": {
                                                          "type": "enumType",
                                                          "enumType": {
                                                            "items": [
                                                              "VALID",
                                                              "INVALID"
                                                            ]
                                                          }
                                                        },
                                                        "required": true,
                                                        "format": null,
                                                        "example": "",
                                                        "children": []
                                                      },
                                                      {
                                                        "name": "evaluatedConstraints",
                                                        "description": null,
                                                        "generalDescription": null,
                                                        "type": {
                                                          "type": "listType",
                                                          "listType": {
                                                            "listItemAlias": "StructFieldEvaluatedConstraint",
                                                            "listItemType": {
                                                              "type": "unionType",
                                                              "unionType": {
                                                                "subTypes": {
                                                                  "oneOf": {
                                                                    "type": "objectType",
                                                                    "objectType": {}
                                                                  },
                                                                  "range": {
                                                                    "type": "objectType",
                                                                    "objectType": {}
                                                                  },
                                                                  "objectQueryResult": {
                                                                    "type": "objectType",
                                                                    "objectType": {}
                                                                  },
                                                                  "stringLength": {
                                                                    "type": "objectType",
                                                                    "objectType": {}
                                                                  },
                                                                  "stringRegexMatch": {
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
                                                            "name": "StructFieldEvaluatedConstraint",
                                                            "description": "A constraint that an action struct parameter field value must satisfy in order to be considered valid.\nConstraints can be configured on fields of struct parameters in the **Ontology Manager**. \nApplicable constraints are determined dynamically based on parameter inputs. \nParameter values are evaluated against the final set of constraints.\n\nThe type of the constraint.\n| Type                  | Description                                                                                                                                                                                                                     |\n|-----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|\n| `oneOf`               | The struct parameter field has a manually predefined set of options.                                                                                                                                                            |\n| `range`               | The struct parameter field value must be within the defined range.                                                                                                                                                              |\n| `stringLength`        | The struct parameter field value must have a length within the defined range.                                                                                                                                                   |\n| `stringRegexMatch`    | The struct parameter field value must match a predefined regular expression.                                                                                                                                                    |\n| `objectQueryResult`   | The struct parameter field value must be the primary key of an object found within an object set.                                                                                                                               |\n",
                                                            "generalDescription": null,
                                                            "type": {
                                                              "type": "unionType",
                                                              "unionType": {
                                                                "subTypes": {
                                                                  "oneOf": {
                                                                    "type": "objectType",
                                                                    "objectType": {}
                                                                  },
                                                                  "range": {
                                                                    "type": "objectType",
                                                                    "objectType": {}
                                                                  },
                                                                  "objectQueryResult": {
                                                                    "type": "objectType",
                                                                    "objectType": {}
                                                                  },
                                                                  "stringLength": {
                                                                    "type": "objectType",
                                                                    "objectType": {}
                                                                  },
                                                                  "stringRegexMatch": {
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
                                                                "name": "oneOf",
                                                                "description": "The parameter has a manually predefined set of options.\n",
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
                                                                    "name": "options",
                                                                    "description": null,
                                                                    "generalDescription": null,
                                                                    "type": {
                                                                      "type": "listType",
                                                                      "listType": {
                                                                        "listItemAlias": "ParameterOption",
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
                                                                        "name": "ParameterOption",
                                                                        "description": "A possible value for the parameter. This is defined in the **Ontology Manager** by Actions admins.\n",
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
                                                                            "name": "displayName",
                                                                            "description": "The display name of the entity.",
                                                                            "generalDescription": null,
                                                                            "type": {
                                                                              "type": "stringType",
                                                                              "stringType": {}
                                                                            },
                                                                            "required": false,
                                                                            "format": null,
                                                                            "example": "",
                                                                            "children": []
                                                                          },
                                                                          {
                                                                            "name": "value",
                                                                            "description": "An allowed configured value for a parameter within an action.",
                                                                            "generalDescription": null,
                                                                            "type": {
                                                                              "type": "anyType",
                                                                              "anyType": {}
                                                                            },
                                                                            "required": false,
                                                                            "format": null,
                                                                            "example": "",
                                                                            "children": []
                                                                          }
                                                                        ]
                                                                      }
                                                                    ]
                                                                  },
                                                                  {
                                                                    "name": "otherValuesAllowed",
                                                                    "description": "A flag denoting whether custom, user provided values will be considered valid. This is configured via the **Allowed \"Other\" value** toggle in the **Ontology Manager**.",
                                                                    "generalDescription": null,
                                                                    "type": {
                                                                      "type": "booleanType",
                                                                      "booleanType": {}
                                                                    },
                                                                    "required": true,
                                                                    "format": null,
                                                                    "example": "",
                                                                    "children": []
                                                                  }
                                                                ]
                                                              },
                                                              {
                                                                "name": "range",
                                                                "description": "The parameter value must be within the defined range.\n",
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
                                                                    "name": "lt",
                                                                    "description": "Less than",
                                                                    "generalDescription": null,
                                                                    "type": {
                                                                      "type": "anyType",
                                                                      "anyType": {}
                                                                    },
                                                                    "required": false,
                                                                    "format": null,
                                                                    "example": "",
                                                                    "children": []
                                                                  },
                                                                  {
                                                                    "name": "lte",
                                                                    "description": "Less than or equal",
                                                                    "generalDescription": null,
                                                                    "type": {
                                                                      "type": "anyType",
                                                                      "anyType": {}
                                                                    },
                                                                    "required": false,
                                                                    "format": null,
                                                                    "example": "",
                                                                    "children": []
                                                                  },
                                                                  {
                                                                    "name": "gt",
                                                                    "description": "Greater than",
                                                                    "generalDescription": null,
                                                                    "type": {
                                                                      "type": "anyType",
                                                                      "anyType": {}
                                                                    },
                                                                    "required": false,
                                                                    "format": null,
                                                                    "example": "",
                                                                    "children": []
                                                                  },
                                                                  {
                                                                    "name": "gte",
                                                                    "description": "Greater than or equal",
                                                                    "generalDescription": null,
                                                                    "type": {
                                                                      "type": "anyType",
                                                                      "anyType": {}
                                                                    },
                                                                    "required": false,
                                                                    "format": null,
                                                                    "example": "",
                                                                    "children": []
                                                                  }
                                                                ]
                                                              },
                                                              {
                                                                "name": "objectQueryResult",
                                                                "description": "The parameter value must be the primary key of an object found within an object set.\n",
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
                                                                "name": "stringLength",
                                                                "description": "The parameter value must have a length within the defined range.\n*This range is always inclusive.*\n",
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
                                                                    "name": "lt",
                                                                    "description": "Less than",
                                                                    "generalDescription": null,
                                                                    "type": {
                                                                      "type": "anyType",
                                                                      "anyType": {}
                                                                    },
                                                                    "required": false,
                                                                    "format": null,
                                                                    "example": "",
                                                                    "children": []
                                                                  },
                                                                  {
                                                                    "name": "lte",
                                                                    "description": "Less than or equal",
                                                                    "generalDescription": null,
                                                                    "type": {
                                                                      "type": "anyType",
                                                                      "anyType": {}
                                                                    },
                                                                    "required": false,
                                                                    "format": null,
                                                                    "example": "",
                                                                    "children": []
                                                                  },
                                                                  {
                                                                    "name": "gt",
                                                                    "description": "Greater than",
                                                                    "generalDescription": null,
                                                                    "type": {
                                                                      "type": "anyType",
                                                                      "anyType": {}
                                                                    },
                                                                    "required": false,
                                                                    "format": null,
                                                                    "example": "",
                                                                    "children": []
                                                                  },
                                                                  {
                                                                    "name": "gte",
                                                                    "description": "Greater than or equal",
                                                                    "generalDescription": null,
                                                                    "type": {
                                                                      "type": "anyType",
                                                                      "anyType": {}
                                                                    },
                                                                    "required": false,
                                                                    "format": null,
                                                                    "example": "",
                                                                    "children": []
                                                                  }
                                                                ]
                                                              },
                                                              {
                                                                "name": "stringRegexMatch",
                                                                "description": "The parameter value must match a predefined regular expression.\n",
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
                                                                    "description": "The regular expression configured in the **Ontology Manager**.",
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
                                                                    "name": "configuredFailureMessage",
                                                                    "description": "The message indicating that the regular expression was not matched.\nThis is configured per parameter in the **Ontology Manager**.\n",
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
                                                              }
                                                            ]
                                                          }
                                                        ]
                                                      },
                                                      {
                                                        "name": "required",
                                                        "description": "Represents whether the parameter is a required input to the action.",
                                                        "generalDescription": null,
                                                        "type": {
                                                          "type": "booleanType",
                                                          "booleanType": {}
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
                                  }
                                ]
                              },
                              {
                                "name": "groupMember",
                                "description": "The parameter value must be the user id of a member belonging to at least one of the groups defined by the constraint.\n",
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
                                "name": "objectPropertyValue",
                                "description": "The parameter value must be a property value of an object found within an object set.\n",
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
                                "name": "range",
                                "description": "The parameter value must be within the defined range.\n",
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
                                    "name": "lt",
                                    "description": "Less than",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "anyType",
                                      "anyType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "lte",
                                    "description": "Less than or equal",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "anyType",
                                      "anyType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "gt",
                                    "description": "Greater than",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "anyType",
                                      "anyType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "gte",
                                    "description": "Greater than or equal",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "anyType",
                                      "anyType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "arraySize",
                                "description": "The parameter expects an array of values and the size of the array must fall within the defined range.\n",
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
                                    "name": "lt",
                                    "description": "Less than",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "anyType",
                                      "anyType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "lte",
                                    "description": "Less than or equal",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "anyType",
                                      "anyType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "gt",
                                    "description": "Greater than",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "anyType",
                                      "anyType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "gte",
                                    "description": "Greater than or equal",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "anyType",
                                      "anyType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "objectQueryResult",
                                "description": "The parameter value must be the primary key of an object found within an object set.\n",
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
                                "name": "stringLength",
                                "description": "The parameter value must have a length within the defined range.\n*This range is always inclusive.*\n",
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
                                    "name": "lt",
                                    "description": "Less than",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "anyType",
                                      "anyType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "lte",
                                    "description": "Less than or equal",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "anyType",
                                      "anyType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "gt",
                                    "description": "Greater than",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "anyType",
                                      "anyType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "gte",
                                    "description": "Greater than or equal",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "anyType",
                                      "anyType": {}
                                    },
                                    "required": false,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "stringRegexMatch",
                                "description": "The parameter value must match a predefined regular expression.\n",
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
                                    "description": "The regular expression configured in the **Ontology Manager**.",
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
                                    "name": "configuredFailureMessage",
                                    "description": "The message indicating that the regular expression was not matched.\nThis is configured per parameter in the **Ontology Manager**.\n",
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
                              {
                                "name": "unevaluable",
                                "description": "The parameter cannot be evaluated because it depends on another parameter or object set that can't be evaluated.\nThis can happen when a parameter's allowed values are defined by another parameter that is missing or invalid.\n",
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
                      },
                      {
                        "name": "required",
                        "description": "Represents whether the parameter is a required input to the action.",
                        "generalDescription": null,
                        "type": {
                          "type": "booleanType",
                          "booleanType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "defaultValue",
                        "description": "Represents the value of data in the following format. Note that these values can be nested, for example an array of structs.\n| Type                                | JSON encoding                                         | Example                                                                                                                                                       |\n|-------------------------------------|-------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|\n| Array                               | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Attachment                          | string                                                | `\"ri.attachments.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"`                                                                                       |\n| Boolean                             | boolean                                               | `true`                                                                                                                                                        |\n| Byte                                | number                                                | `31`                                                                                                                                                          |\n| CipherText                          | string                                                | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"` |\n| Date                                | ISO 8601 extended local date string                   | `\"2021-05-01\"`                                                                                                                                                |\n| Decimal                             | string                                                | `\"2.718281828\"`                                                                                                                                               |\n| Double                              | number                                                | `3.14159265`                                                                                                                                                  |\n| EntrySet                            | array of JSON objects                                 | `[{\"key\": \"EMP1234\", \"value\": \"true\"}, {\"key\": \"EMP4444\", \"value\": \"false\"}]`                                                                                 |\n| Float                               | number                                                | `3.14159265`                                                                                                                                                  |\n| Geoshape                            | GeoJSON geometry, as an object or string              | `{\"type\": \"Point\", \"coordinates\": [102.0, 0.5]}`                                                                                                              |\n| Integer                             | number                                                | `238940`                                                                                                                                                      |\n| Long                                | string                                                | `\"58319870951433\"`                                                                                                                                            |\n| Marking                             | string                                                | `\"MU\"`                                                                                                                                                        |\n| Null                                | null                                                  | `null`                                                                                                                                                        |\n| Object Set                          | string OR the object set definition                   | `ri.object-set.main.versioned-object-set.h13274m8-23f5-431c-8aee-a4554157c57z`                                                                                |\n| Ontology Object Reference           | JSON encoding of the object's primary key             | `10033123` or `\"EMP1234\"`                                                                                                                                     |\n| Ontology Interface Object Reference | JSON encoding of the object's API name and primary key| `{\"objectTypeApiName\":\"Employee\", \"primaryKeyValue\":\"EMP1234\"}`                                                                                               |\n| Ontology Object Type Reference      | string of the object type's api name                  | `\"Employee\"`                                                                                                                                                  |\n| Scenario Reference                  | string of the scenario RID                            | `\"ri.actions..scenario.cf2a8a49-8b56-446d-ab04-a6bc7fadef48\"`                                                                                                 |\n| Set                                 | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Short                               | number                                                | `8739`                                                                                                                                                        |\n| String                              | string                                                | `\"Call me Ishmael\"`                                                                                                                                           |\n| Struct                              | JSON object                                           | `{\"name\": \"John Doe\", \"age\": 42}`                                                                                                                             |\n| TwoDimensionalAggregation           | JSON object                                           | `{\"groups\": [{\"key\": \"alpha\", \"value\": 100}, {\"key\": \"beta\", \"value\": 101}]}`                                                                                 |\n| ThreeDimensionalAggregation         | JSON object                                           | `{\"groups\": [{\"key\": \"NYC\", \"groups\": [{\"key\": \"Engineer\", \"value\" : 100}]}]}`                                                                                |\n| Timestamp                           | ISO 8601 extended offset date-time string in UTC zone | `\"2021-01-04T05:00:00Z\"`                                                                                                                                      |\n| Time Series Reference               | seriesId string or JSON object                        | `\"sensor-123\"`, `{\"seriesId\": \"sensor-123\", \"syncRid\": \"ri.time-series-catalog.main.sync.2f944bae-5851-4204-8615-920c969a9f2e\"}`, or `{\"templateRid\": \"ri.time-series-catalog.main.template.2f944bae-5851-4204-8615-920c969a9f2e\", \"templateVersion\": \"1\"}` |\n",
                        "generalDescription": null,
                        "type": {
                          "type": "anyType",
                          "anyType": {}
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
            "name": "edits",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "edits": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "largeScaleEdits": {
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
                "name": "edits",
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
                    "name": "edits",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "ObjectEdit",
                        "listItemType": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "modifyObject": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "deleteObject": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "addObject": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "deleteLink": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "addLink": {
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
                        "name": "ObjectEdit",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "modifyObject": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "deleteObject": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "addObject": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "deleteLink": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "addLink": {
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
                            "name": "modifyObject",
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
                                "name": "primaryKey",
                                "description": "Represents the value of a property in the following format.\n\n| Type                                                                                                                      | JSON encoding                                               | Example                                                                                            |\n|---------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|----------------------------------------------------------------------------------------------------|\n| Array                                                                                                                     | array                                                       | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                    |\n| [Attachment](/docs/foundry/api/v2/ontologies-v2-resources/attachment-properties/attachment-property-basics/)              | JSON encoded `AttachmentProperty` object                    | `{\"rid\":\"ri.blobster.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"}`                       |\n| Boolean                                                                                                                   | boolean                                                     | `true`                                                                                             |\n| Byte                                                                                                                      | number                                                      | `31`                                                                                               |\n| CipherText                                                                                                                | string                                                      | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"`                                                                                                                                                                                        |        \n| Date                                                                                                                      | ISO 8601 extended local date string                         | `\"2021-05-01\"`                                                                                     |\n| Decimal                                                                                                                   | string                                                      | `\"2.718281828\"`                                                                                    |\n| Double                                                                                                                    | number                                                      | `3.14159265`                                                                                       |\n| Float                                                                                                                     | number                                                      | `3.14159265`                                                                                       |\n| GeoPoint                                                                                                                  | geojson                                                     | `{\"type\":\"Point\",\"coordinates\":[102.0,0.5]}`                                                       |\n| GeoShape                                                                                                                  | geojson                                                     | `{\"type\":\"LineString\",\"coordinates\":[[102.0,0.0],[103.0,1.0],[104.0,0.0],[105.0,1.0]]}`            |\n| Integer                                                                                                                   | number                                                      | `238940`                                                                                           |\n| Long                                                                                                                      | string                                                      | `\"58319870951433\"`                                                                                 |\n| [MediaReference](/docs/foundry/api/v2/ontologies-v2-resources/media-reference-properties/media-reference-property-basics/)| JSON encoded `MediaReference` object                        | `{\"mimeType\":\"application/pdf\",\"reference\":{\"type\":\"mediaSetViewItem\",\"mediaSetViewItem\":{\"mediaSetRid\":\"ri.mio.main.media-set.4153d42f-ca4b-4e42-8ca5-8e6aa7edb642\",\"mediaSetViewRid\":\"ri.mio.main.view.82a798ad-d637-4595-acc6-987bcf16629b\",\"mediaItemRid\":\"ri.mio.main.media-item.001ec98b-1620-4814-9e17-8e9c4e536225\"}}}`                       |\n| Secured Property Value                                                                                                    | JSON encoded `SecuredPropertyValue` object                  | `{\"value\": 10, \"propertySecurityIndex\" : 5}`                                                       |\n| Short                                                                                                                     | number                                                      | `8739`                                                                                             |\n| String                                                                                                                    | string                                                      | `\"Call me Ishmael\"`                                                                                |\n| Struct                                                                                                                    | JSON object of struct field API name -> value               | {\"firstName\": \"Alex\", \"lastName\": \"Karp\"}                                                          |\n| Timestamp                                                                                                                 | ISO 8601 extended offset date-time string in UTC zone       | `\"2021-01-04T05:00:00Z\"`                                                                           |\n| [Timeseries](/docs/foundry/api/v2/ontologies-v2-resources/time-series-properties/time-series-property-basics/)            | JSON encoded `TimeseriesProperty` object or seriesId string | `{\"seriesId\": \"wellPressureSeriesId\", \"syncRid\": ri.time-series-catalog.main.sync.04f5ac1f-91bf-44f9-a51f-4f34e06e42df\"}` or `{\"templateRid\": \"ri.codex-emu.main.template.367cac64-e53b-4653-b111-f61856a63df9\", \"templateVersion\": \"0.0.0\"}` or `\"wellPressureSeriesId\"`|                                                                           |\n| Vector                                                                                                                    | array                                                       | `[0.1, 0.3, 0.02, 0.05 , 0.8, 0.4]`                                                                |\n\nNote that for backwards compatibility, the Boolean, Byte, Double, Float, Integer, and Short types can also be encoded as JSON strings.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "anyType",
                                  "anyType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "",
                                "children": []
                              },
                              {
                                "name": "objectType",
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
                            "name": "deleteObject",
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
                                "name": "primaryKey",
                                "description": "Represents the value of a property in the following format.\n\n| Type                                                                                                                      | JSON encoding                                               | Example                                                                                            |\n|---------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|----------------------------------------------------------------------------------------------------|\n| Array                                                                                                                     | array                                                       | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                    |\n| [Attachment](/docs/foundry/api/v2/ontologies-v2-resources/attachment-properties/attachment-property-basics/)              | JSON encoded `AttachmentProperty` object                    | `{\"rid\":\"ri.blobster.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"}`                       |\n| Boolean                                                                                                                   | boolean                                                     | `true`                                                                                             |\n| Byte                                                                                                                      | number                                                      | `31`                                                                                               |\n| CipherText                                                                                                                | string                                                      | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"`                                                                                                                                                                                        |        \n| Date                                                                                                                      | ISO 8601 extended local date string                         | `\"2021-05-01\"`                                                                                     |\n| Decimal                                                                                                                   | string                                                      | `\"2.718281828\"`                                                                                    |\n| Double                                                                                                                    | number                                                      | `3.14159265`                                                                                       |\n| Float                                                                                                                     | number                                                      | `3.14159265`                                                                                       |\n| GeoPoint                                                                                                                  | geojson                                                     | `{\"type\":\"Point\",\"coordinates\":[102.0,0.5]}`                                                       |\n| GeoShape                                                                                                                  | geojson                                                     | `{\"type\":\"LineString\",\"coordinates\":[[102.0,0.0],[103.0,1.0],[104.0,0.0],[105.0,1.0]]}`            |\n| Integer                                                                                                                   | number                                                      | `238940`                                                                                           |\n| Long                                                                                                                      | string                                                      | `\"58319870951433\"`                                                                                 |\n| [MediaReference](/docs/foundry/api/v2/ontologies-v2-resources/media-reference-properties/media-reference-property-basics/)| JSON encoded `MediaReference` object                        | `{\"mimeType\":\"application/pdf\",\"reference\":{\"type\":\"mediaSetViewItem\",\"mediaSetViewItem\":{\"mediaSetRid\":\"ri.mio.main.media-set.4153d42f-ca4b-4e42-8ca5-8e6aa7edb642\",\"mediaSetViewRid\":\"ri.mio.main.view.82a798ad-d637-4595-acc6-987bcf16629b\",\"mediaItemRid\":\"ri.mio.main.media-item.001ec98b-1620-4814-9e17-8e9c4e536225\"}}}`                       |\n| Secured Property Value                                                                                                    | JSON encoded `SecuredPropertyValue` object                  | `{\"value\": 10, \"propertySecurityIndex\" : 5}`                                                       |\n| Short                                                                                                                     | number                                                      | `8739`                                                                                             |\n| String                                                                                                                    | string                                                      | `\"Call me Ishmael\"`                                                                                |\n| Struct                                                                                                                    | JSON object of struct field API name -> value               | {\"firstName\": \"Alex\", \"lastName\": \"Karp\"}                                                          |\n| Timestamp                                                                                                                 | ISO 8601 extended offset date-time string in UTC zone       | `\"2021-01-04T05:00:00Z\"`                                                                           |\n| [Timeseries](/docs/foundry/api/v2/ontologies-v2-resources/time-series-properties/time-series-property-basics/)            | JSON encoded `TimeseriesProperty` object or seriesId string | `{\"seriesId\": \"wellPressureSeriesId\", \"syncRid\": ri.time-series-catalog.main.sync.04f5ac1f-91bf-44f9-a51f-4f34e06e42df\"}` or `{\"templateRid\": \"ri.codex-emu.main.template.367cac64-e53b-4653-b111-f61856a63df9\", \"templateVersion\": \"0.0.0\"}` or `\"wellPressureSeriesId\"`|                                                                           |\n| Vector                                                                                                                    | array                                                       | `[0.1, 0.3, 0.02, 0.05 , 0.8, 0.4]`                                                                |\n\nNote that for backwards compatibility, the Boolean, Byte, Double, Float, Integer, and Short types can also be encoded as JSON strings.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "anyType",
                                  "anyType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "",
                                "children": []
                              },
                              {
                                "name": "objectType",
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
                            "name": "addObject",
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
                                "name": "primaryKey",
                                "description": "Represents the value of a property in the following format.\n\n| Type                                                                                                                      | JSON encoding                                               | Example                                                                                            |\n|---------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|----------------------------------------------------------------------------------------------------|\n| Array                                                                                                                     | array                                                       | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                    |\n| [Attachment](/docs/foundry/api/v2/ontologies-v2-resources/attachment-properties/attachment-property-basics/)              | JSON encoded `AttachmentProperty` object                    | `{\"rid\":\"ri.blobster.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"}`                       |\n| Boolean                                                                                                                   | boolean                                                     | `true`                                                                                             |\n| Byte                                                                                                                      | number                                                      | `31`                                                                                               |\n| CipherText                                                                                                                | string                                                      | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"`                                                                                                                                                                                        |        \n| Date                                                                                                                      | ISO 8601 extended local date string                         | `\"2021-05-01\"`                                                                                     |\n| Decimal                                                                                                                   | string                                                      | `\"2.718281828\"`                                                                                    |\n| Double                                                                                                                    | number                                                      | `3.14159265`                                                                                       |\n| Float                                                                                                                     | number                                                      | `3.14159265`                                                                                       |\n| GeoPoint                                                                                                                  | geojson                                                     | `{\"type\":\"Point\",\"coordinates\":[102.0,0.5]}`                                                       |\n| GeoShape                                                                                                                  | geojson                                                     | `{\"type\":\"LineString\",\"coordinates\":[[102.0,0.0],[103.0,1.0],[104.0,0.0],[105.0,1.0]]}`            |\n| Integer                                                                                                                   | number                                                      | `238940`                                                                                           |\n| Long                                                                                                                      | string                                                      | `\"58319870951433\"`                                                                                 |\n| [MediaReference](/docs/foundry/api/v2/ontologies-v2-resources/media-reference-properties/media-reference-property-basics/)| JSON encoded `MediaReference` object                        | `{\"mimeType\":\"application/pdf\",\"reference\":{\"type\":\"mediaSetViewItem\",\"mediaSetViewItem\":{\"mediaSetRid\":\"ri.mio.main.media-set.4153d42f-ca4b-4e42-8ca5-8e6aa7edb642\",\"mediaSetViewRid\":\"ri.mio.main.view.82a798ad-d637-4595-acc6-987bcf16629b\",\"mediaItemRid\":\"ri.mio.main.media-item.001ec98b-1620-4814-9e17-8e9c4e536225\"}}}`                       |\n| Secured Property Value                                                                                                    | JSON encoded `SecuredPropertyValue` object                  | `{\"value\": 10, \"propertySecurityIndex\" : 5}`                                                       |\n| Short                                                                                                                     | number                                                      | `8739`                                                                                             |\n| String                                                                                                                    | string                                                      | `\"Call me Ishmael\"`                                                                                |\n| Struct                                                                                                                    | JSON object of struct field API name -> value               | {\"firstName\": \"Alex\", \"lastName\": \"Karp\"}                                                          |\n| Timestamp                                                                                                                 | ISO 8601 extended offset date-time string in UTC zone       | `\"2021-01-04T05:00:00Z\"`                                                                           |\n| [Timeseries](/docs/foundry/api/v2/ontologies-v2-resources/time-series-properties/time-series-property-basics/)            | JSON encoded `TimeseriesProperty` object or seriesId string | `{\"seriesId\": \"wellPressureSeriesId\", \"syncRid\": ri.time-series-catalog.main.sync.04f5ac1f-91bf-44f9-a51f-4f34e06e42df\"}` or `{\"templateRid\": \"ri.codex-emu.main.template.367cac64-e53b-4653-b111-f61856a63df9\", \"templateVersion\": \"0.0.0\"}` or `\"wellPressureSeriesId\"`|                                                                           |\n| Vector                                                                                                                    | array                                                       | `[0.1, 0.3, 0.02, 0.05 , 0.8, 0.4]`                                                                |\n\nNote that for backwards compatibility, the Boolean, Byte, Double, Float, Integer, and Short types can also be encoded as JSON strings.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "anyType",
                                  "anyType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "",
                                "children": []
                              },
                              {
                                "name": "objectType",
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
                            "name": "deleteLink",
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
                                "name": "linkTypeApiNameAtoB",
                                "description": "The name of the link type in the API. To find the API name for your Link Type, check the **Ontology Manager**\napplication.\n",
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
                                "name": "linkTypeApiNameBtoA",
                                "description": "The name of the link type in the API. To find the API name for your Link Type, check the **Ontology Manager**\napplication.\n",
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
                                "name": "aSideObject",
                                "description": null,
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
                                    "name": "primaryKey",
                                    "description": "Represents the value of a property in the following format.\n\n| Type                                                                                                                      | JSON encoding                                               | Example                                                                                            |\n|---------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|----------------------------------------------------------------------------------------------------|\n| Array                                                                                                                     | array                                                       | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                    |\n| [Attachment](/docs/foundry/api/v2/ontologies-v2-resources/attachment-properties/attachment-property-basics/)              | JSON encoded `AttachmentProperty` object                    | `{\"rid\":\"ri.blobster.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"}`                       |\n| Boolean                                                                                                                   | boolean                                                     | `true`                                                                                             |\n| Byte                                                                                                                      | number                                                      | `31`                                                                                               |\n| CipherText                                                                                                                | string                                                      | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"`                                                                                                                                                                                        |        \n| Date                                                                                                                      | ISO 8601 extended local date string                         | `\"2021-05-01\"`                                                                                     |\n| Decimal                                                                                                                   | string                                                      | `\"2.718281828\"`                                                                                    |\n| Double                                                                                                                    | number                                                      | `3.14159265`                                                                                       |\n| Float                                                                                                                     | number                                                      | `3.14159265`                                                                                       |\n| GeoPoint                                                                                                                  | geojson                                                     | `{\"type\":\"Point\",\"coordinates\":[102.0,0.5]}`                                                       |\n| GeoShape                                                                                                                  | geojson                                                     | `{\"type\":\"LineString\",\"coordinates\":[[102.0,0.0],[103.0,1.0],[104.0,0.0],[105.0,1.0]]}`            |\n| Integer                                                                                                                   | number                                                      | `238940`                                                                                           |\n| Long                                                                                                                      | string                                                      | `\"58319870951433\"`                                                                                 |\n| [MediaReference](/docs/foundry/api/v2/ontologies-v2-resources/media-reference-properties/media-reference-property-basics/)| JSON encoded `MediaReference` object                        | `{\"mimeType\":\"application/pdf\",\"reference\":{\"type\":\"mediaSetViewItem\",\"mediaSetViewItem\":{\"mediaSetRid\":\"ri.mio.main.media-set.4153d42f-ca4b-4e42-8ca5-8e6aa7edb642\",\"mediaSetViewRid\":\"ri.mio.main.view.82a798ad-d637-4595-acc6-987bcf16629b\",\"mediaItemRid\":\"ri.mio.main.media-item.001ec98b-1620-4814-9e17-8e9c4e536225\"}}}`                       |\n| Secured Property Value                                                                                                    | JSON encoded `SecuredPropertyValue` object                  | `{\"value\": 10, \"propertySecurityIndex\" : 5}`                                                       |\n| Short                                                                                                                     | number                                                      | `8739`                                                                                             |\n| String                                                                                                                    | string                                                      | `\"Call me Ishmael\"`                                                                                |\n| Struct                                                                                                                    | JSON object of struct field API name -> value               | {\"firstName\": \"Alex\", \"lastName\": \"Karp\"}                                                          |\n| Timestamp                                                                                                                 | ISO 8601 extended offset date-time string in UTC zone       | `\"2021-01-04T05:00:00Z\"`                                                                           |\n| [Timeseries](/docs/foundry/api/v2/ontologies-v2-resources/time-series-properties/time-series-property-basics/)            | JSON encoded `TimeseriesProperty` object or seriesId string | `{\"seriesId\": \"wellPressureSeriesId\", \"syncRid\": ri.time-series-catalog.main.sync.04f5ac1f-91bf-44f9-a51f-4f34e06e42df\"}` or `{\"templateRid\": \"ri.codex-emu.main.template.367cac64-e53b-4653-b111-f61856a63df9\", \"templateVersion\": \"0.0.0\"}` or `\"wellPressureSeriesId\"`|                                                                           |\n| Vector                                                                                                                    | array                                                       | `[0.1, 0.3, 0.02, 0.05 , 0.8, 0.4]`                                                                |\n\nNote that for backwards compatibility, the Boolean, Byte, Double, Float, Integer, and Short types can also be encoded as JSON strings.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "anyType",
                                      "anyType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "objectType",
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
                                "name": "bSideObject",
                                "description": null,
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
                                    "name": "primaryKey",
                                    "description": "Represents the value of a property in the following format.\n\n| Type                                                                                                                      | JSON encoding                                               | Example                                                                                            |\n|---------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|----------------------------------------------------------------------------------------------------|\n| Array                                                                                                                     | array                                                       | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                    |\n| [Attachment](/docs/foundry/api/v2/ontologies-v2-resources/attachment-properties/attachment-property-basics/)              | JSON encoded `AttachmentProperty` object                    | `{\"rid\":\"ri.blobster.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"}`                       |\n| Boolean                                                                                                                   | boolean                                                     | `true`                                                                                             |\n| Byte                                                                                                                      | number                                                      | `31`                                                                                               |\n| CipherText                                                                                                                | string                                                      | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"`                                                                                                                                                                                        |        \n| Date                                                                                                                      | ISO 8601 extended local date string                         | `\"2021-05-01\"`                                                                                     |\n| Decimal                                                                                                                   | string                                                      | `\"2.718281828\"`                                                                                    |\n| Double                                                                                                                    | number                                                      | `3.14159265`                                                                                       |\n| Float                                                                                                                     | number                                                      | `3.14159265`                                                                                       |\n| GeoPoint                                                                                                                  | geojson                                                     | `{\"type\":\"Point\",\"coordinates\":[102.0,0.5]}`                                                       |\n| GeoShape                                                                                                                  | geojson                                                     | `{\"type\":\"LineString\",\"coordinates\":[[102.0,0.0],[103.0,1.0],[104.0,0.0],[105.0,1.0]]}`            |\n| Integer                                                                                                                   | number                                                      | `238940`                                                                                           |\n| Long                                                                                                                      | string                                                      | `\"58319870951433\"`                                                                                 |\n| [MediaReference](/docs/foundry/api/v2/ontologies-v2-resources/media-reference-properties/media-reference-property-basics/)| JSON encoded `MediaReference` object                        | `{\"mimeType\":\"application/pdf\",\"reference\":{\"type\":\"mediaSetViewItem\",\"mediaSetViewItem\":{\"mediaSetRid\":\"ri.mio.main.media-set.4153d42f-ca4b-4e42-8ca5-8e6aa7edb642\",\"mediaSetViewRid\":\"ri.mio.main.view.82a798ad-d637-4595-acc6-987bcf16629b\",\"mediaItemRid\":\"ri.mio.main.media-item.001ec98b-1620-4814-9e17-8e9c4e536225\"}}}`                       |\n| Secured Property Value                                                                                                    | JSON encoded `SecuredPropertyValue` object                  | `{\"value\": 10, \"propertySecurityIndex\" : 5}`                                                       |\n| Short                                                                                                                     | number                                                      | `8739`                                                                                             |\n| String                                                                                                                    | string                                                      | `\"Call me Ishmael\"`                                                                                |\n| Struct                                                                                                                    | JSON object of struct field API name -> value               | {\"firstName\": \"Alex\", \"lastName\": \"Karp\"}                                                          |\n| Timestamp                                                                                                                 | ISO 8601 extended offset date-time string in UTC zone       | `\"2021-01-04T05:00:00Z\"`                                                                           |\n| [Timeseries](/docs/foundry/api/v2/ontologies-v2-resources/time-series-properties/time-series-property-basics/)            | JSON encoded `TimeseriesProperty` object or seriesId string | `{\"seriesId\": \"wellPressureSeriesId\", \"syncRid\": ri.time-series-catalog.main.sync.04f5ac1f-91bf-44f9-a51f-4f34e06e42df\"}` or `{\"templateRid\": \"ri.codex-emu.main.template.367cac64-e53b-4653-b111-f61856a63df9\", \"templateVersion\": \"0.0.0\"}` or `\"wellPressureSeriesId\"`|                                                                           |\n| Vector                                                                                                                    | array                                                       | `[0.1, 0.3, 0.02, 0.05 , 0.8, 0.4]`                                                                |\n\nNote that for backwards compatibility, the Boolean, Byte, Double, Float, Integer, and Short types can also be encoded as JSON strings.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "anyType",
                                      "anyType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "objectType",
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
                            "name": "addLink",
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
                                "name": "linkTypeApiNameAtoB",
                                "description": "The name of the link type in the API. To find the API name for your Link Type, check the **Ontology Manager**\napplication.\n",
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
                                "name": "linkTypeApiNameBtoA",
                                "description": "The name of the link type in the API. To find the API name for your Link Type, check the **Ontology Manager**\napplication.\n",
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
                                "name": "aSideObject",
                                "description": null,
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
                                    "name": "primaryKey",
                                    "description": "Represents the value of a property in the following format.\n\n| Type                                                                                                                      | JSON encoding                                               | Example                                                                                            |\n|---------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|----------------------------------------------------------------------------------------------------|\n| Array                                                                                                                     | array                                                       | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                    |\n| [Attachment](/docs/foundry/api/v2/ontologies-v2-resources/attachment-properties/attachment-property-basics/)              | JSON encoded `AttachmentProperty` object                    | `{\"rid\":\"ri.blobster.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"}`                       |\n| Boolean                                                                                                                   | boolean                                                     | `true`                                                                                             |\n| Byte                                                                                                                      | number                                                      | `31`                                                                                               |\n| CipherText                                                                                                                | string                                                      | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"`                                                                                                                                                                                        |        \n| Date                                                                                                                      | ISO 8601 extended local date string                         | `\"2021-05-01\"`                                                                                     |\n| Decimal                                                                                                                   | string                                                      | `\"2.718281828\"`                                                                                    |\n| Double                                                                                                                    | number                                                      | `3.14159265`                                                                                       |\n| Float                                                                                                                     | number                                                      | `3.14159265`                                                                                       |\n| GeoPoint                                                                                                                  | geojson                                                     | `{\"type\":\"Point\",\"coordinates\":[102.0,0.5]}`                                                       |\n| GeoShape                                                                                                                  | geojson                                                     | `{\"type\":\"LineString\",\"coordinates\":[[102.0,0.0],[103.0,1.0],[104.0,0.0],[105.0,1.0]]}`            |\n| Integer                                                                                                                   | number                                                      | `238940`                                                                                           |\n| Long                                                                                                                      | string                                                      | `\"58319870951433\"`                                                                                 |\n| [MediaReference](/docs/foundry/api/v2/ontologies-v2-resources/media-reference-properties/media-reference-property-basics/)| JSON encoded `MediaReference` object                        | `{\"mimeType\":\"application/pdf\",\"reference\":{\"type\":\"mediaSetViewItem\",\"mediaSetViewItem\":{\"mediaSetRid\":\"ri.mio.main.media-set.4153d42f-ca4b-4e42-8ca5-8e6aa7edb642\",\"mediaSetViewRid\":\"ri.mio.main.view.82a798ad-d637-4595-acc6-987bcf16629b\",\"mediaItemRid\":\"ri.mio.main.media-item.001ec98b-1620-4814-9e17-8e9c4e536225\"}}}`                       |\n| Secured Property Value                                                                                                    | JSON encoded `SecuredPropertyValue` object                  | `{\"value\": 10, \"propertySecurityIndex\" : 5}`                                                       |\n| Short                                                                                                                     | number                                                      | `8739`                                                                                             |\n| String                                                                                                                    | string                                                      | `\"Call me Ishmael\"`                                                                                |\n| Struct                                                                                                                    | JSON object of struct field API name -> value               | {\"firstName\": \"Alex\", \"lastName\": \"Karp\"}                                                          |\n| Timestamp                                                                                                                 | ISO 8601 extended offset date-time string in UTC zone       | `\"2021-01-04T05:00:00Z\"`                                                                           |\n| [Timeseries](/docs/foundry/api/v2/ontologies-v2-resources/time-series-properties/time-series-property-basics/)            | JSON encoded `TimeseriesProperty` object or seriesId string | `{\"seriesId\": \"wellPressureSeriesId\", \"syncRid\": ri.time-series-catalog.main.sync.04f5ac1f-91bf-44f9-a51f-4f34e06e42df\"}` or `{\"templateRid\": \"ri.codex-emu.main.template.367cac64-e53b-4653-b111-f61856a63df9\", \"templateVersion\": \"0.0.0\"}` or `\"wellPressureSeriesId\"`|                                                                           |\n| Vector                                                                                                                    | array                                                       | `[0.1, 0.3, 0.02, 0.05 , 0.8, 0.4]`                                                                |\n\nNote that for backwards compatibility, the Boolean, Byte, Double, Float, Integer, and Short types can also be encoded as JSON strings.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "anyType",
                                      "anyType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "objectType",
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
                                "name": "bSideObject",
                                "description": null,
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
                                    "name": "primaryKey",
                                    "description": "Represents the value of a property in the following format.\n\n| Type                                                                                                                      | JSON encoding                                               | Example                                                                                            |\n|---------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|----------------------------------------------------------------------------------------------------|\n| Array                                                                                                                     | array                                                       | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                    |\n| [Attachment](/docs/foundry/api/v2/ontologies-v2-resources/attachment-properties/attachment-property-basics/)              | JSON encoded `AttachmentProperty` object                    | `{\"rid\":\"ri.blobster.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"}`                       |\n| Boolean                                                                                                                   | boolean                                                     | `true`                                                                                             |\n| Byte                                                                                                                      | number                                                      | `31`                                                                                               |\n| CipherText                                                                                                                | string                                                      | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"`                                                                                                                                                                                        |        \n| Date                                                                                                                      | ISO 8601 extended local date string                         | `\"2021-05-01\"`                                                                                     |\n| Decimal                                                                                                                   | string                                                      | `\"2.718281828\"`                                                                                    |\n| Double                                                                                                                    | number                                                      | `3.14159265`                                                                                       |\n| Float                                                                                                                     | number                                                      | `3.14159265`                                                                                       |\n| GeoPoint                                                                                                                  | geojson                                                     | `{\"type\":\"Point\",\"coordinates\":[102.0,0.5]}`                                                       |\n| GeoShape                                                                                                                  | geojson                                                     | `{\"type\":\"LineString\",\"coordinates\":[[102.0,0.0],[103.0,1.0],[104.0,0.0],[105.0,1.0]]}`            |\n| Integer                                                                                                                   | number                                                      | `238940`                                                                                           |\n| Long                                                                                                                      | string                                                      | `\"58319870951433\"`                                                                                 |\n| [MediaReference](/docs/foundry/api/v2/ontologies-v2-resources/media-reference-properties/media-reference-property-basics/)| JSON encoded `MediaReference` object                        | `{\"mimeType\":\"application/pdf\",\"reference\":{\"type\":\"mediaSetViewItem\",\"mediaSetViewItem\":{\"mediaSetRid\":\"ri.mio.main.media-set.4153d42f-ca4b-4e42-8ca5-8e6aa7edb642\",\"mediaSetViewRid\":\"ri.mio.main.view.82a798ad-d637-4595-acc6-987bcf16629b\",\"mediaItemRid\":\"ri.mio.main.media-item.001ec98b-1620-4814-9e17-8e9c4e536225\"}}}`                       |\n| Secured Property Value                                                                                                    | JSON encoded `SecuredPropertyValue` object                  | `{\"value\": 10, \"propertySecurityIndex\" : 5}`                                                       |\n| Short                                                                                                                     | number                                                      | `8739`                                                                                             |\n| String                                                                                                                    | string                                                      | `\"Call me Ishmael\"`                                                                                |\n| Struct                                                                                                                    | JSON object of struct field API name -> value               | {\"firstName\": \"Alex\", \"lastName\": \"Karp\"}                                                          |\n| Timestamp                                                                                                                 | ISO 8601 extended offset date-time string in UTC zone       | `\"2021-01-04T05:00:00Z\"`                                                                           |\n| [Timeseries](/docs/foundry/api/v2/ontologies-v2-resources/time-series-properties/time-series-property-basics/)            | JSON encoded `TimeseriesProperty` object or seriesId string | `{\"seriesId\": \"wellPressureSeriesId\", \"syncRid\": ri.time-series-catalog.main.sync.04f5ac1f-91bf-44f9-a51f-4f34e06e42df\"}` or `{\"templateRid\": \"ri.codex-emu.main.template.367cac64-e53b-4653-b111-f61856a63df9\", \"templateVersion\": \"0.0.0\"}` or `\"wellPressureSeriesId\"`|                                                                           |\n| Vector                                                                                                                    | array                                                       | `[0.1, 0.3, 0.02, 0.05 , 0.8, 0.4]`                                                                |\n\nNote that for backwards compatibility, the Boolean, Byte, Double, Float, Integer, and Short types can also be encoded as JSON strings.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "anyType",
                                      "anyType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "",
                                    "children": []
                                  },
                                  {
                                    "name": "objectType",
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
                    "name": "addedObjectCount",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "integerType",
                      "integerType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "",
                    "children": []
                  },
                  {
                    "name": "modifiedObjectsCount",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "integerType",
                      "integerType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "",
                    "children": []
                  },
                  {
                    "name": "deletedObjectsCount",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "integerType",
                      "integerType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "",
                    "children": []
                  },
                  {
                    "name": "addedLinksCount",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "integerType",
                      "integerType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "",
                    "children": []
                  },
                  {
                    "name": "deletedLinksCount",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "integerType",
                      "integerType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "",
                    "children": []
                  }
                ]
              },
              {
                "name": "largeScaleEdits",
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
                    "name": "editedObjectTypes",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "ObjectTypeApiName",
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
                        "name": "ObjectTypeApiName",
                        "description": "The name of the object type in the API in camelCase format. To find the API name for your Object Type, use the\n`List object types` endpoint or check the **Ontology Manager**.\n",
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
              }
            ]
          },
          {
            "name": "returnValue",
            "description": "Represents the value of data in the following format. Note that these values can be nested, for example an array of structs.\n| Type                                | JSON encoding                                         | Example                                                                                                                                                       |\n|-------------------------------------|-------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|\n| Array                               | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Attachment                          | string                                                | `\"ri.attachments.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"`                                                                                       |\n| Boolean                             | boolean                                               | `true`                                                                                                                                                        |\n| Byte                                | number                                                | `31`                                                                                                                                                          |\n| CipherText                          | string                                                | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"` |\n| Date                                | ISO 8601 extended local date string                   | `\"2021-05-01\"`                                                                                                                                                |\n| Decimal                             | string                                                | `\"2.718281828\"`                                                                                                                                               |\n| Double                              | number                                                | `3.14159265`                                                                                                                                                  |\n| EntrySet                            | array of JSON objects                                 | `[{\"key\": \"EMP1234\", \"value\": \"true\"}, {\"key\": \"EMP4444\", \"value\": \"false\"}]`                                                                                 |\n| Float                               | number                                                | `3.14159265`                                                                                                                                                  |\n| Geoshape                            | GeoJSON geometry, as an object or string              | `{\"type\": \"Point\", \"coordinates\": [102.0, 0.5]}`                                                                                                              |\n| Integer                             | number                                                | `238940`                                                                                                                                                      |\n| Long                                | string                                                | `\"58319870951433\"`                                                                                                                                            |\n| Marking                             | string                                                | `\"MU\"`                                                                                                                                                        |\n| Null                                | null                                                  | `null`                                                                                                                                                        |\n| Object Set                          | string OR the object set definition                   | `ri.object-set.main.versioned-object-set.h13274m8-23f5-431c-8aee-a4554157c57z`                                                                                |\n| Ontology Object Reference           | JSON encoding of the object's primary key             | `10033123` or `\"EMP1234\"`                                                                                                                                     |\n| Ontology Interface Object Reference | JSON encoding of the object's API name and primary key| `{\"objectTypeApiName\":\"Employee\", \"primaryKeyValue\":\"EMP1234\"}`                                                                                               |\n| Ontology Object Type Reference      | string of the object type's api name                  | `\"Employee\"`                                                                                                                                                  |\n| Scenario Reference                  | string of the scenario RID                            | `\"ri.actions..scenario.cf2a8a49-8b56-446d-ab04-a6bc7fadef48\"`                                                                                                 |\n| Set                                 | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Short                               | number                                                | `8739`                                                                                                                                                        |\n| String                              | string                                                | `\"Call me Ishmael\"`                                                                                                                                           |\n| Struct                              | JSON object                                           | `{\"name\": \"John Doe\", \"age\": 42}`                                                                                                                             |\n| TwoDimensionalAggregation           | JSON object                                           | `{\"groups\": [{\"key\": \"alpha\", \"value\": 100}, {\"key\": \"beta\", \"value\": 101}]}`                                                                                 |\n| ThreeDimensionalAggregation         | JSON object                                           | `{\"groups\": [{\"key\": \"NYC\", \"groups\": [{\"key\": \"Engineer\", \"value\" : 100}]}]}`                                                                                |\n| Timestamp                           | ISO 8601 extended offset date-time string in UTC zone | `\"2021-01-04T05:00:00Z\"`                                                                                                                                      |\n| Time Series Reference               | seriesId string or JSON object                        | `\"sensor-123\"`, `{\"seriesId\": \"sensor-123\", \"syncRid\": \"ri.time-series-catalog.main.sync.2f944bae-5851-4204-8615-920c969a9f2e\"}`, or `{\"templateRid\": \"ri.time-series-catalog.main.template.2f944bae-5851-4204-8615-920c969a9f2e\", \"templateVersion\": \"1\"}` |\n",
            "generalDescription": null,
            "type": {
              "type": "anyType",
              "anyType": {}
            },
            "required": false,
            "format": null,
            "example": "",
            "children": []
          }
        ]
      },
      "example": "{\"operationId\":\"ri.actions.main.action.c61d9ab5-2919-4127-a0a1-ac64c0ce6367\",\"validation\":{\"result\":\"VALID\"},\"parameters\":{\"id\":{\"evaluatedConstraints\":[],\"result\":\"VALID\",\"required\":true},\"newName\":{\"evaluatedConstraints\":[],\"result\":\"VALID\",\"required\":true}},\"returnValue\":\"Anna Smith-Doe\"}"
    },
    "errorResponses": []
  }
}
```
