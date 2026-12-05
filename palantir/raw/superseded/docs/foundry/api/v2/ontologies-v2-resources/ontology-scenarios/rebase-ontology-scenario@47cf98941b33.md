---
title: "Rebase Ontology Scenario"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/ontology-scenarios/rebase-ontology-scenario/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Rebase Ontology Scenario

`POST /api/v2/ontologies/{ontology}/scenarios/{scenarioRid}/rebase`

Operation: `v2.rebaseOntologyScenario`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Rebases all object types edited within the scenario onto the latest data from the scenario's base.
Rebasing may also cause other scenarios with edits to the same object types on the same base to observe
the updated base data. The caller must have permission to edit the scenario.


Third-party applications using this endpoint via OAuth2 must request the following operation scopes: `api:ontologies-read api:ontologies-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.rebaseOntologyScenario",
    "path": "/api/v2/ontologies/{ontology}/scenarios/{scenarioRid}/rebase",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nRebases all object types edited within the scenario onto the latest data from the scenario's base.\nRebasing may also cause other scenarios with edits to the same object types on the same base to observe\nthe updated base data. The caller must have permission to edit the scenario.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scopes: `api:ontologies-read api:ontologies-write`.\n",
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
    "queryParameters": [
      {
        "name": "preview",
        "description": "A boolean flag that, when set to true, enables the use of beta features in preview mode.\n",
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
    "response": null,
    "errorResponses": []
  }
}
```
