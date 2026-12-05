---
title: "List Scenario Edited Entity Types"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/ontology-scenarios/list-scenario-edited-entity-types/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Scenario Edited Entity Types

`GET /api/v2/ontologies/{ontology}/scenarios/{scenarioRid}/editedEntityTypes`

Operation: `v2.listScenarioEditedEntityTypes`

Returns the object types and link types that have been modified within a given scenario.

The response contains the list of object type API names that have been modified, and the list of
many-to-many link types that have been modified, grouped by their source object type. One-to-many
link type edits are surfaced as object edits on the object type that owns the foreign key property.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listScenarioEditedEntityTypes",
    "path": "/api/v2/ontologies/{ontology}/scenarios/{scenarioRid}/editedEntityTypes",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Returns the object types and link types that have been modified within a given scenario.\n\nThe response contains the list of object type API names that have been modified, and the list of\nmany-to-many link types that have been modified, grouped by their source object type. One-to-many\nlink type edits are surfaced as object edits on the object type that owns the foreign key property.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.\n",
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
        "name": "scenarioRid",
        "description": "The unique resource identifier of the scenario.\n",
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
        "example": "ri.actions..scenario.c61d9ab5-2919-4127-a0a1-ac64c0ce6367",
        "children": []
      }
    ],
    "queryParameters": [],
    "request": null,
    "response": {
      "body": {
        "name": "ListScenarioEditedEntityTypesResponse",
        "description": "Success response.",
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
            "name": "objectTypes",
            "description": "The list of object type API names that have been modified within the scenario.",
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
          },
          {
            "name": "linkTypes",
            "description": "The list of edited link types grouped by source object type.\n\nNote that only many-to-many link types are returned. One-to-many link type edits are surfaced as object\nedits on the object type that owns the foreign key property.\n",
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "ObjectTypeLinkTypeApiNameMapping",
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
                "name": "ObjectTypeLinkTypeApiNameMapping",
                "description": "Groups link type API names by the object type they're scoped to. Link type API names are only unique within\nan object type, so this pairing is required to identify a link type unambiguously.\n",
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
                  },
                  {
                    "name": "linkTypes",
                    "description": "The list of link type API names scoped by the object type.",
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "LinkTypeApiName",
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
                        "name": "LinkTypeApiName",
                        "description": "The name of the link type in the API. To find the API name for your Link Type, check the **Ontology Manager**\napplication.\n",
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
          }
        ]
      },
      "example": ""
    },
    "errorResponses": []
  }
}
```
