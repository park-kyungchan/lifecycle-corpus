---
title: "Create Ontology Scenario"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/ontology-scenarios/create-ontology-scenario/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Ontology Scenario

`POST /api/v2/ontologies/{ontology}/scenarios/create`

Operation: `v2.createOntologyScenario`

Creates an ontology scenario.


Third-party applications using this endpoint via OAuth2 must request the following operation scopes: `api:ontologies-read api:ontologies-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.createOntologyScenario",
    "path": "/api/v2/ontologies/{ontology}/scenarios/create",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Creates an ontology scenario.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scopes: `api:ontologies-read api:ontologies-write`.\n",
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
      }
    ],
    "queryParameters": [],
    "request": {
      "body": {
        "name": "CreateOntologyScenarioRequest",
        "description": "The request payload for creating an ontology scenario.",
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
            "name": "base",
            "description": "The base used to initialize a scenario.",
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "branch": {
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
                "name": "branch",
                "description": "A branch reference used to initialize a scenario.",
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
                    "name": "branch",
                    "description": "The global Foundry branch, specified as either its rid or its dataset branch identifier.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "ri.branch..branch.d827184f-ee0e-4351-8b70-efbe51e07252",
                    "children": []
                  }
                ]
              }
            ]
          },
          {
            "name": "expireAfter",
            "description": "The date after which the scenario expires and is automatically cleaned up.\nDefaults to 31 days after creation. Must be after creation and no later\nthan 31 days after creation.\n",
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
            "example": "",
            "children": []
          }
        ]
      },
      "example": "{\"base\":{\"type\":\"branch\",\"branch\":\"my-branch\"}}"
    },
    "response": {
      "body": {
        "name": "CreateOntologyScenarioResponse",
        "description": "Successfully created a scenario.",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"scenarioRid\":\"ri.actions..scenario.cf2a8a49-8b56-446d-ab04-a6bc7fadef48\"}",
        "children": [
          {
            "name": "scenarioRid",
            "description": "The unique resource identifier of an ontology scenario.",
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
            "example": "ri.actions..scenario.a1b2c3d4-e5f6-7890-abcd-ef1234567890",
            "children": []
          }
        ]
      },
      "example": "{\"scenarioRid\":\"ri.actions..scenario.cf2a8a49-8b56-446d-ab04-a6bc7fadef48\"}"
    },
    "errorResponses": []
  }
}
```
