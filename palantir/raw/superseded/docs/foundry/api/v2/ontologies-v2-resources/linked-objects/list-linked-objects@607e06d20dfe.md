---
title: "List Linked Objects"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/linked-objects/list-linked-objects/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Linked Objects

`GET /api/v2/ontologies/{ontology}/objects/{objectType}/{primaryKey}/links/{linkType}`

Operation: `v2.listLinkedObjectsV2`

Lists the linked objects for a specific object and the given link type.

Note that this endpoint does not guarantee consistency. Changes to the data could result in missing or
repeated objects in the response pages.

For Object Storage V1 backed objects, this endpoint returns a maximum of 10,000 objects. After 10,000 objects have been returned and if more objects
are available, attempting to load another page will result in an `ObjectsExceededLimit` error being returned. There is no limit on Object Storage V2 backed objects.

Each page may be smaller or larger than the requested page size. However, it
is guaranteed that if there are more results available, at least one result will be present
in the response.

Note that null value properties will not be returned.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listLinkedObjectsV2",
    "path": "/api/v2/ontologies/{ontology}/objects/{objectType}/{primaryKey}/links/{linkType}",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": "Lists the linked objects for a specific object and the given link type.\n\nNote that this endpoint does not guarantee consistency. Changes to the data could result in missing or\nrepeated objects in the response pages.\n\nFor Object Storage V1 backed objects, this endpoint returns a maximum of 10,000 objects. After 10,000 objects have been returned and if more objects\nare available, attempting to load another page will result in an `ObjectsExceededLimit` error being returned. There is no limit on Object Storage V2 backed objects.\n\nEach page may be smaller or larger than the requested page size. However, it\nis guaranteed that if there are more results available, at least one result will be present\nin the response.\n\nNote that null value properties will not be returned.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.\n",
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
        "description": "The API name of the object type. To find the API name, use the **List object types** endpoint or\ncheck the **Ontology Manager**.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "employee",
        "children": []
      },
      {
        "name": "primaryKey",
        "description": "The primary key of the object from which the links originate. To look up the expected primary key for your\nobject type, use the `Get object type` endpoint or the **Ontology Manager**.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "50030",
        "children": []
      },
      {
        "name": "linkType",
        "description": "The API name of the link that exists between the object and the requested objects.\nTo find the API name for your link type, check the **Ontology Manager**.\n",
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
        "name": "pageSize",
        "description": "The desired size of the page to be returned. Defaults to 1,000.\nSee [page sizes](/docs/foundry/api/general/overview/paging/#page-sizes) for details.\n",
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
      },
      {
        "name": "select",
        "description": "The properties of the object type that should be included in the response. Omit this parameter to get all\nthe properties.\n",
        "generalDescription": null,
        "type": {
          "type": "listType",
          "listType": {
            "listItemAlias": "SelectedPropertyApiName",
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
            "name": "SelectedPropertyApiName",
            "description": "By default, whenever an object is requested, all of its properties are returned, except for properties of the \nfollowing types:\n- Vector\n\nThe response can be filtered to only include certain properties using the `properties` query parameter. Note\nthat ontology object set endpoints refer to this parameter as `select`.\n\nProperties to include can be specified in one of two ways.\n\n- A comma delimited list as the value for the `properties` query parameter\n  `properties={property1ApiName},{property2ApiName}`\n- Multiple `properties` query parameters.\n  `properties={property1ApiName}&properties={property2ApiName}`\n\nThe primary key of the object will always be returned even if it wasn't specified in the `properties` values.\n\nUnknown properties specified in the `properties` list will result in a `PropertiesNotFound` error.\n\nTo find the API name for your property, use the `Get object type` endpoint or check the **Ontology Manager**.\n",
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
        "name": "orderBy",
        "description": "A command representing the list of properties to order by. Properties should be delimited by commas and\nprefixed by `p` or `properties`. The format expected format is\n`orderBy=properties.{property}:{sortDirection},properties.{property}:{sortDirection}...`\n\nBy default, the ordering for a property is ascending, and this can be explicitly specified by appending \n`:asc` (for ascending) or `:desc` (for descending).\n\nExample: use `orderBy=properties.lastName:asc` to order by a single property, \n`orderBy=properties.lastName,properties.firstName,properties.age:desc` to order by multiple properties. \nYou may also use the shorthand `p` instead of `properties` such as `orderBy=p.lastName:asc`.\n",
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
        "name": "excludeRid",
        "description": "A flag to exclude the retrieval of the `__rid` property. \nSetting this to true may improve performance of this endpoint for object types in OSV2.\n",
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
        "name": "snapshot",
        "description": "A flag to use snapshot consistency when paging.\nSetting this to true will give you a consistent view from before you start paging through the results, ensuring you do not get duplicate or missing items.\nSetting this to false will let new results enter as you page, but you may encounter duplicate or missing items.\nThis defaults to false if not specified, which means you will always get the latest results.\n",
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
        "name": "branch",
        "description": "The Foundry branch to list linked objects from. If not specified, the default branch will be used.\nBranches are an experimental feature and not all workflows are supported.\n",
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
        "name": "loadOntologyDefinedDerivedProperties",
        "description": "A flag to load ontology-defined derived properties (OTDPs) in the response. Defaults to false.\nOnly applies when no explicit property selection is provided; when specific properties are\nselected, this flag has no effect and the selected properties are always returned.\n\nThis feature is experimental and not yet generally available.\n",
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
    ],
    "request": null,
    "response": {
      "body": {
        "name": "ListLinkedObjectsResponseV2",
        "description": "Success response.",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\",\"data\":[{\"__rid\":\"ri.phonograph2-objects.main.object.74f00352-8f13-4764-89ea-28e13e086136\",\"__primaryKey\":80060,\"__apiName\":\"Employee\",\"id\":80060,\"firstName\":\"Anna\",\"lastName\":\"Smith\"},{\"__rid\":\"ri.phonograph2-objects.main.object.74f00352-8f13-4764-89ea-28e13e086136\",\"__primaryKey\":51060,\"__apiName\":\"Employee\",\"id\":51060,\"firstName\":\"James\",\"lastName\":\"Matthews\"}]}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "OntologyObjectV2",
                "listItemType": {
                  "type": "mapType",
                  "mapType": {
                    "mapKeyAlias": "PropertyApiName",
                    "mapKeyType": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "mapValueAlias": "PropertyValue",
                    "mapValueType": {
                      "type": "anyType",
                      "anyType": {}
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
                "name": "OntologyObjectV2",
                "description": "Represents an object in the Ontology.",
                "generalDescription": null,
                "type": {
                  "type": "mapType",
                  "mapType": {
                    "mapKeyAlias": "PropertyApiName",
                    "mapKeyType": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "mapValueAlias": "PropertyValue",
                    "mapValueType": {
                      "type": "anyType",
                      "anyType": {}
                    }
                  }
                },
                "required": true,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "PropertyApiName",
                    "description": "The name of the property in the API. To find the API name for your property, use the `Get object type`\nendpoint or check the **Ontology Manager**.\n",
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
                    "name": "PropertyValue",
                    "description": "Represents the value of a property in the following format.\n\n| Type                                                                                                                      | JSON encoding                                               | Example                                                                                            |\n|---------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|----------------------------------------------------------------------------------------------------|\n| Array                                                                                                                     | array                                                       | `[\"alpha\", \"bravo\", \"charlie\"]`                                                                    |\n| [Attachment](/docs/foundry/api/v2/ontologies-v2-resources/attachment-properties/attachment-property-basics/)              | JSON encoded `AttachmentProperty` object                    | `{\"rid\":\"ri.blobster.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e\"}`                       |\n| Boolean                                                                                                                   | boolean                                                     | `true`                                                                                             |\n| Byte                                                                                                                      | number                                                      | `31`                                                                                               |\n| CipherText                                                                                                                | string                                                      | `\"CIPHER::ri.bellaso.main.cipher-channel.e414ab9e-b606-499a-a0e1-844fa296ba7e::unzjs3VifsTxuIpf1fH1CJ7OaPBr2bzMMdozPaZJtCii8vVG60yXIEmzoOJaEl9mfFFe::CIPHER\"`                                                                                                                                                                                        |        \n| Date                                                                                                                      | ISO 8601 extended local date string                         | `\"2021-05-01\"`                                                                                     |\n| Decimal                                                                                                                   | string                                                      | `\"2.718281828\"`                                                                                    |\n| Double                                                                                                                    | number                                                      | `3.14159265`                                                                                       |\n| Float                                                                                                                     | number                                                      | `3.14159265`                                                                                       |\n| GeoPoint                                                                                                                  | geojson                                                     | `{\"type\":\"Point\",\"coordinates\":[102.0,0.5]}`                                                       |\n| GeoShape                                                                                                                  | geojson                                                     | `{\"type\":\"LineString\",\"coordinates\":[[102.0,0.0],[103.0,1.0],[104.0,0.0],[105.0,1.0]]}`            |\n| Integer                                                                                                                   | number                                                      | `238940`                                                                                           |\n| Long                                                                                                                      | string                                                      | `\"58319870951433\"`                                                                                 |\n| [MediaReference](/docs/foundry/api/v2/ontologies-v2-resources/media-reference-properties/media-reference-property-basics/)| JSON encoded `MediaReference` object                        | `{\"mimeType\":\"application/pdf\",\"reference\":{\"type\":\"mediaSetViewItem\",\"mediaSetViewItem\":{\"mediaSetRid\":\"ri.mio.main.media-set.4153d42f-ca4b-4e42-8ca5-8e6aa7edb642\",\"mediaSetViewRid\":\"ri.mio.main.view.82a798ad-d637-4595-acc6-987bcf16629b\",\"mediaItemRid\":\"ri.mio.main.media-item.001ec98b-1620-4814-9e17-8e9c4e536225\"}}}`                       |\n| Secured Property Value                                                                                                    | JSON encoded `SecuredPropertyValue` object                  | `{\"value\": 10, \"propertySecurityIndex\" : 5}`                                                       |\n| Short                                                                                                                     | number                                                      | `8739`                                                                                             |\n| String                                                                                                                    | string                                                      | `\"Call me Ishmael\"`                                                                                |\n| Struct                                                                                                                    | JSON object of struct field API name -> value               | {\"firstName\": \"Alex\", \"lastName\": \"Karp\"}                                                          |\n| Timestamp                                                                                                                 | ISO 8601 extended offset date-time string in UTC zone       | `\"2021-01-04T05:00:00Z\"`                                                                           |\n| [Timeseries](/docs/foundry/api/v2/ontologies-v2-resources/time-series-properties/time-series-property-basics/)            | JSON encoded `TimeseriesProperty` object or seriesId string | `{\"seriesId\": \"wellPressureSeriesId\", \"syncRid\": ri.time-series-catalog.main.sync.04f5ac1f-91bf-44f9-a51f-4f34e06e42df\"}` or `{\"templateRid\": \"ri.codex-emu.main.template.367cac64-e53b-4653-b111-f61856a63df9\", \"templateVersion\": \"0.0.0\"}` or `\"wellPressureSeriesId\"`|                                                                           |\n| Vector                                                                                                                    | array                                                       | `[0.1, 0.3, 0.02, 0.05 , 0.8, 0.4]`                                                                |\n\nNote that for backwards compatibility, the Boolean, Byte, Double, Float, Integer, and Short types can also be encoded as JSON strings.\n",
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
      "example": "{\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z\",\"data\":[{\"__rid\":\"ri.phonograph2-objects.main.object.74f00352-8f13-4764-89ea-28e13e086136\",\"__primaryKey\":80060,\"__apiName\":\"Employee\",\"id\":80060,\"firstName\":\"Anna\",\"lastName\":\"Smith\"},{\"__rid\":\"ri.phonograph2-objects.main.object.74f00352-8f13-4764-89ea-28e13e086136\",\"__primaryKey\":51060,\"__apiName\":\"Employee\",\"id\":51060,\"firstName\":\"James\",\"lastName\":\"Matthews\"}]}"
    },
    "errorResponses": []
  }
}
```
