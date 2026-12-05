---
title: "Execute Query"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/queries/execute-query/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Execute Query

`POST /api/v2/ontologies/{ontology}/queries/{queryApiName}/execute`

Operation: `v2.executeQueryV2`

Executes a Query using the given parameters. By default, the latest version of the Query is executed. 
The latest version is the one that was most recently published, which may be a pre-release version.

Optional parameters do not need to be supplied.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.executeQueryV2",
    "path": "/api/v2/ontologies/{ontology}/queries/{queryApiName}/execute",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Executes a Query using the given parameters. By default, the latest version of the Query is executed. \nThe latest version is the one that was most recently published, which may be a pre-release version.\n\nOptional parameters do not need to be supplied.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.\n",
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
        "name": "queryApiName",
        "description": "The API name of the Query to execute.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "getEmployeesInCity",
        "children": []
      }
    ],
    "queryParameters": [
      {
        "name": "version",
        "description": "The semantic version range of the Query to execute. Function execution selects a satisfying version from\nthis range. If not specified, the version most recently published is used.\n",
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
        "name": "branch",
        "description": "The Foundry branch to execute the query from. If not specified, the default branch is used.\nBranches are an experimental feature and not all workflows are supported.\nWhen provided without `version`, the latest version on this branch is used, including pre-release versions.\nWhen provided with `version`, the specified version must exist on the branch.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": false,
        "format": null,
        "example": "ri.branch..branch.d827184f-ee0e-4351-8b70-efbe51e07252",
        "children": []
      },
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
        "description": "The ID of an Ontology transaction to read from.\nTransactions are an experimental feature and all workflows may not be supported.\n",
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
        "description": "The resource identifier of an ontology scenario to execute the query on.\n",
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
      }
    ],
    "request": {
      "body": {
        "name": "ExecuteQueryRequest",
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
      "example": "{\"parameters\":{\"city\":\"New York\"}}"
    },
    "response": {
      "body": {
        "name": "ExecuteQueryResponse",
        "description": "Success response.",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"value\":[\"EMP546\",\"EMP609\",\"EMP989\"]}",
        "children": [
          {
            "name": "value",
            "description": "Represents the value of data in the following format. Note that these values can be nested, for example an array of structs.\n| Type                                | JSON encoding                                         | Example                                                                                                                                                       |\n|-------------------------------------|-------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|\n| Array                               | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Attachment                          | string                                                | `\"ri.attachments.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"`                                                                                       |\n| Boolean                             | boolean                                               | `true`                                                                                                                                                        |\n| Byte                                | number                                                | `31`                                                                                                                                                          |\n| CipherText                          | string                                                | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"` |\n| Date                                | ISO 8601 extended local date string                   | `\"2021-05-01\"`                                                                                                                                                |\n| Decimal                             | string                                                | `\"2.718281828\"`                                                                                                                                               |\n| Double                              | number                                                | `3.14159265`                                                                                                                                                  |\n| EntrySet                            | array of JSON objects                                 | `[{\"key\": \"EMP1234\", \"value\": \"true\"}, {\"key\": \"EMP4444\", \"value\": \"false\"}]`                                                                                 |\n| Float                               | number                                                | `3.14159265`                                                                                                                                                  |\n| Geoshape                            | GeoJSON geometry, as an object or string              | `{\"type\": \"Point\", \"coordinates\": [102.0, 0.5]}`                                                                                                              |\n| Integer                             | number                                                | `238940`                                                                                                                                                      |\n| Long                                | string                                                | `\"58319870951433\"`                                                                                                                                            |\n| Marking                             | string                                                | `\"MU\"`                                                                                                                                                        |\n| Null                                | null                                                  | `null`                                                                                                                                                        |\n| Object Set                          | string OR the object set definition                   | `ri.object-set.main.versioned-object-set.h13274m8-23f5-431c-8aee-a4554157c57z`                                                                                |\n| Ontology Object Reference           | JSON encoding of the object's primary key             | `10033123` or `\"EMP1234\"`                                                                                                                                     |\n| Ontology Interface Object Reference | JSON encoding of the object's API name and primary key| `{\"objectTypeApiName\":\"Employee\", \"primaryKeyValue\":\"EMP1234\"}`                                                                                               |\n| Ontology Object Type Reference      | string of the object type's api name                  | `\"Employee\"`                                                                                                                                                  |\n| Scenario Reference                  | string of the scenario RID                            | `\"ri.actions..scenario.cf2a8a49-8b56-446d-ab04-a6bc7fadef48\"`                                                                                                 |\n| Set                                 | array                                                 | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                                                                               |\n| Short                               | number                                                | `8739`                                                                                                                                                        |\n| String                              | string                                                | `\"Call me Ishmael\"`                                                                                                                                           |\n| Struct                              | JSON object                                           | `{\"name\": \"John Doe\", \"age\": 42}`                                                                                                                             |\n| TwoDimensionalAggregation           | JSON object                                           | `{\"groups\": [{\"key\": \"alpha\", \"value\": 100}, {\"key\": \"beta\", \"value\": 101}]}`                                                                                 |\n| ThreeDimensionalAggregation         | JSON object                                           | `{\"groups\": [{\"key\": \"NYC\", \"groups\": [{\"key\": \"Engineer\", \"value\" : 100}]}]}`                                                                                |\n| Timestamp                           | ISO 8601 extended offset date-time string in UTC zone | `\"2021-01-04T05:00:00Z\"`                                                                                                                                      |\n| Time Series Reference               | seriesId string or JSON object                        | `\"sensor-123\"`, `{\"seriesId\": \"sensor-123\", \"syncRid\": \"ri.time-series-catalog.main.sync.2f944bae-5851-4204-8615-920c969a9f2e\"}`, or `{\"templateRid\": \"ri.time-series-catalog.main.template.2f944bae-5851-4204-8615-920c969a9f2e\", \"templateVersion\": \"1\"}` |\n",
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
      "example": "{\"value\":[\"EMP546\",\"EMP609\",\"EMP989\"]}"
    },
    "errorResponses": []
  }
}
```
