---
title: "Load Geotemporal Series Entries"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/geotemporal-series-properties/load-geotemporal-series-entries/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Load Geotemporal Series Entries

`POST /api/v2/ontologies/{ontology}/objects/{objectType}/{primaryKey}/geotemporalSeries/{property}/loadEntries`

Operation: `v2.loadGeotemporalSeriesEntries`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Load the geotemporal series entries for a given object's geotemporal series reference property within the
specified time range.

Each entry in the response is a map of property names to values, following the same structure as
`OntologyObjectV2`. Use the `additionalProperties` field in the request to control which properties are included
in each entry depending on the underlying geotemporal integration.

Results are paginated. Use the `nextPageToken` from the response to retrieve subsequent pages.

:::callout{theme=warning title=Warning}
  Geotemporal series integrations with only "cold storage" enabled are not supported.
:::


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.loadGeotemporalSeriesEntries",
    "path": "/api/v2/ontologies/{ontology}/objects/{objectType}/{primaryKey}/geotemporalSeries/{property}/loadEntries",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nLoad the geotemporal series entries for a given object's geotemporal series reference property within the\nspecified time range.\n\nEach entry in the response is a map of property names to values, following the same structure as\n`OntologyObjectV2`. Use the `additionalProperties` field in the request to control which properties are included\nin each entry depending on the underlying geotemporal integration.\n\nResults are paginated. Use the `nextPageToken` from the response to retrieve subsequent pages.\n\n:::callout{theme=warning title=Warning}\n  Geotemporal series integrations with only \"cold storage\" enabled are not supported.\n:::\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.\n",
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
        "description": "The API name of the object type. To find the API name, use the **List object types** endpoint or check the\n**Ontology Manager**.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "airplane",
        "children": []
      },
      {
        "name": "primaryKey",
        "description": "The primary key of the object with the geotemporal series property.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "XYZ123",
        "children": []
      },
      {
        "name": "property",
        "description": "The API name of the geotemporal series property. To find the API name for your property, check the\n**Ontology Manager** or use the **Get object type** endpoint.\n",
        "generalDescription": null,
        "type": {
          "type": "stringType",
          "stringType": {}
        },
        "required": true,
        "format": null,
        "example": "locationHistory",
        "children": []
      }
    ],
    "queryParameters": [
      {
        "name": "sdkPackageRid",
        "description": "The package RID of the generated SDK.\n",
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
    "request": {
      "body": {
        "name": "LoadGeotemporalSeriesRequest",
        "description": "The request body for loading entries from a geotemporal series reference property.\n\nA geotemporal series represents time-indexed geographic observations for an object, such as the location history\nof a vehicle or aircraft. Each entry in the response is a map of property names to values, following the same\nstructure as `OntologyObjectV2`.\n\nThe `range` field is required and restricts results to a specific time window. Both `startTime` and `endTime`\nare required on `range`. The `additionalProperties` field controls which additional properties appear in each\nreturned entry. Results are paginated; use `pageToken` from a previous response to retrieve additional pages.\n",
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
            "name": "range",
            "description": "ISO 8601 timestamps forming a range for a time series query. Start is inclusive and end is exclusive.",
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
                "name": "startTime",
                "description": null,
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
              },
              {
                "name": "endTime",
                "description": null,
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
          {
            "name": "additionalProperties",
            "description": "The additional property API names to include in each entry. The \"time\" and \"position\" properties are always\nincluded and do not need to be specified here. Use this to request additional geotemporal series metadata\nproperties such as \"speed\" or \"heading\". Properties that are not available for the underlying geotemporal\nintegration will be omitted from the response entries.\n",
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
            "name": "pageSize",
            "description": "The page size to use for the endpoint.",
            "generalDescription": null,
            "type": {
              "type": "integerType",
              "integerType": {}
            },
            "required": false,
            "format": null,
            "example": "",
            "children": []
          }
        ]
      },
      "example": "{\"range\":{\"startTime\":\"2020-01-01T00:00:00Z\",\"endTime\":\"2020-06-01T00:00:00Z\"},\"additionalProperties\":[\"speed\",\"heading\"],\"pageSize\":100}"
    },
    "response": {
      "body": {
        "name": "LoadGeotemporalSeriesResponse",
        "description": "Success response.",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"time\":\"2020-03-06T12:00:00Z\",\"position\":{\"type\":\"Point\",\"coordinates\":[-122.4194,37.7749]},\"speed\":120.5,\"heading\":275.3},{\"time\":\"2020-03-06T13:00:00Z\",\"position\":{\"type\":\"Point\",\"coordinates\":[-122.4095,37.7845]},\"speed\":95.0,\"heading\":180.0}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZQ\"}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "GeotemporalSeriesEntry",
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
                "name": "GeotemporalSeriesEntry",
                "description": "A single geotemporal data point. Each entry is a map from property API names to property values. Standard\nentries include \"time\" (ISO 8601 timestamp) and \"position\" (GeoPoint), and may include additional geotemporal\nseries metadata fields such as speed, heading, or altitude.\n",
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
      "example": "{\"data\":[{\"time\":\"2020-03-06T12:00:00Z\",\"position\":{\"type\":\"Point\",\"coordinates\":[-122.4194,37.7749]},\"speed\":120.5,\"heading\":275.3},{\"time\":\"2020-03-06T13:00:00Z\",\"position\":{\"type\":\"Point\",\"coordinates\":[-122.4095,37.7845]},\"speed\":95.0,\"heading\":180.0}],\"nextPageToken\":\"v1.QnVpbGQgdGhlIEZ1dHVyZQ\"}"
    },
    "errorResponses": []
  }
}
```
