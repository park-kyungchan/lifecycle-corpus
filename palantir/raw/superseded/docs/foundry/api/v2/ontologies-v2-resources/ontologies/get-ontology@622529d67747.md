---
title: "Get Ontology"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/ontologies/get-ontology/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Ontology

`GET /api/v2/ontologies/{ontology}`

Operation: `v2.getOntologyV2`

Gets a specific ontology for a given Ontology API name or RID.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getOntologyV2",
    "path": "/api/v2/ontologies/{ontology}",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Gets a specific ontology for a given Ontology API name or RID.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.\n",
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
      }
    ],
    "queryParameters": [],
    "request": null,
    "response": {
      "body": {
        "name": "OntologyV2",
        "description": "Success response.",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"apiName\":\"default-ontology\",\"displayName\":\"Ontology\",\"description\":\"The default ontology\",\"rid\":\"ri.ontology.main.ontology.c61d9ab5-2919-4127-a0a1-ac64c0ce6367\"}",
        "children": [
          {
            "name": "apiName",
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
            "name": "displayName",
            "description": "The display name of the entity.",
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
            "name": "description",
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
            "name": "rid",
            "description": "The unique Resource Identifier (RID) of the Ontology. To look up your Ontology RID, please use the\n`List ontologies` endpoint or check the **Ontology Manager**.\n",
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
            "example": "",
            "children": []
          },
          {
            "name": "defaultBranchOntologyVersion",
            "description": null,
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
            "example": "0000000d-2acf-537c-a228-3a9fe3cdc523",
            "children": []
          }
        ]
      },
      "example": "{\"apiName\":\"default-ontology\",\"displayName\":\"Ontology\",\"description\":\"The default ontology\",\"rid\":\"ri.ontology.main.ontology.c61d9ab5-2919-4127-a0a1-ac64c0ce6367\"}"
    },
    "errorResponses": []
  }
}
```
