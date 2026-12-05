---
title: "Get Outgoing Link Type"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/object-types/get-outgoing-link-type/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Outgoing Link Type

`GET /api/v2/ontologies/{ontology}/objectTypes/{objectType}/outgoingLinkTypes/{linkType}`

Operation: `v2.getOutgoingLinkTypeV2`

Get an outgoing link for an object type.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getOutgoingLinkTypeV2",
    "path": "/api/v2/ontologies/{ontology}/objectTypes/{objectType}/outgoingLinkTypes/{linkType}",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Get an outgoing link for an object type.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.\n",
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
        "name": "objectType",
        "description": "The API name of the object type. To find the API name, use the **List object types** endpoint or\ncheck the **Ontology Manager** application.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "Employee",
        "children": []
      },
      {
        "name": "linkType",
        "description": "The API name of the outgoing link.\nTo find the API name for your link type, check the **Ontology Manager**.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "directReport",
        "children": []
      }
    ],
    "queryParameters": [
      {
        "name": "branch",
        "description": "The Foundry branch to get the outgoing link types for an object type from. If not specified, the default branch will be used.\nBranches are an experimental feature and not all workflows are supported.\n",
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
    "request": null,
    "response": {
      "body": {
        "name": "LinkTypeSideV2",
        "description": "Success response.",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"apiName\":\"directReport\",\"objectTypeApiName\":\"Employee\",\"cardinality\":\"MANY\"}",
        "children": [
          {
            "name": "apiName",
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
            "name": "status",
            "description": "The release status of the entity.",
            "generalDescription": null,
            "type": {
              "type": "enumType",
              "enumType": {
                "items": [
                  "ACTIVE",
                  "ENDORSED",
                  "EXPERIMENTAL",
                  "DEPRECATED"
                ]
              }
            },
            "required": true,
            "format": null,
            "example": "ACTIVE",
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
          },
          {
            "name": "cardinality",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "enumType",
              "enumType": {
                "items": [
                  "ONE",
                  "MANY"
                ]
              }
            },
            "required": true,
            "format": null,
            "example": "",
            "children": []
          },
          {
            "name": "foreignKeyPropertyApiName",
            "description": "The name of the property in the API. To find the API name for your property, use the `Get object type`\nendpoint or check the **Ontology Manager**.\n",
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
            "name": "forward",
            "description": "Distinguishes the two sides of a link type: exactly one side is `true` and the other is `false`. This\nholds even for links between an object type and itself, where both sides belong to the same object type.\n\nFor one-to-many and one-to-one links, the forward side is the object type whose primary key is\nreferenced. The other side holds the foreign key and returns `foreignKeyPropertyApiName`. For\nmany-to-many links, one side is designated as forward.\n",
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
            "name": "linkTypeRid",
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
            "example": "",
            "children": []
          }
        ]
      },
      "example": "{\"apiName\":\"directReport\",\"objectTypeApiName\":\"Employee\",\"cardinality\":\"MANY\"}"
    },
    "errorResponses": []
  }
}
```
