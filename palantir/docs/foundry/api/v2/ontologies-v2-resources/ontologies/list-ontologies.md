---
title: "List Ontologies"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/ontologies/list-ontologies/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Ontologies

`GET /api/v2/ontologies`

Operation: `v2.listOntologiesV2`

Lists the Ontologies visible to the current user.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listOntologiesV2",
    "path": "/api/v2/ontologies",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Lists the Ontologies visible to the current user.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.\n",
    "scopes": [
      {
        "name": "api:ontologies-read"
      }
    ],
    "pathParameters": [],
    "queryParameters": [],
    "request": null,
    "response": {
      "body": {
        "name": "ListOntologiesV2Response",
        "description": "Success response.",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"apiName\":\"default-ontology\",\"displayName\":\"Ontology\",\"description\":\"The default ontology\",\"rid\":\"ri.ontology.main.ontology.c61d9ab5-2919-4127-a0a1-ac64c0ce6367\"},{\"apiName\":\"shared-ontology\",\"displayName\":\"Shared ontology\",\"description\":\"The ontology shared with our suppliers\",\"rid\":\"ri.ontology.main.ontology.c61d9ab5-2919-4127-a0a1-ac64c0ce6367\"}]}",
        "children": [
          {
            "name": "data",
            "description": "The list of Ontologies the user has access to.",
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "OntologyV2",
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
                "name": "OntologyV2",
                "description": "Metadata about an Ontology. `defaultBranchOntologyVersion` is the latest version of the Ontology on its\ndefault branch, even when the request targets a different branch.\n",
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
              }
            ]
          }
        ]
      },
      "example": "{\"data\":[{\"apiName\":\"default-ontology\",\"displayName\":\"Ontology\",\"description\":\"The default ontology\",\"rid\":\"ri.ontology.main.ontology.c61d9ab5-2919-4127-a0a1-ac64c0ce6367\"},{\"apiName\":\"shared-ontology\",\"displayName\":\"Shared ontology\",\"description\":\"The ontology shared with our suppliers\",\"rid\":\"ri.ontology.main.ontology.c61d9ab5-2919-4127-a0a1-ac64c0ce6367\"}]}"
    },
    "errorResponses": []
  }
}
```
