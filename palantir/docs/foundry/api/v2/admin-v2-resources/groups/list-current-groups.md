---
title: "List Current Groups"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/groups/list-current-groups/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Current Groups

`GET /api/v2/admin/groups/listCurrent`

Operation: `v2.listCurrentGroups`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Returns all Groups which contain the current user as a direct or transitive member. For example if the current user is a member of Group A and Group A is a member of Group B, this endpoint will return Group A and Group B.

Unlike the list Group Memberships endpoint which requires the `api:admin-read` scope, this endpoint
does not require any particular scopes and can be used by any authenticated user to retrieve their own
group memberships.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listCurrentGroups",
    "path": "/api/v2/admin/groups/listCurrent",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nReturns all Groups which contain the current user as a direct or transitive member. For example if the current user is a member of Group A and Group A is a member of Group B, this endpoint will return Group A and Group B.\n\nUnlike the list Group Memberships endpoint which requires the `api:admin-read` scope, this endpoint\ndoes not require any particular scopes and can be used by any authenticated user to retrieve their own\ngroup memberships.\n",
    "scopes": [],
    "pathParameters": [],
    "queryParameters": [
      {
        "name": "preview",
        "description": "Enables the use of preview functionality.",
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
    "response": {
      "body": {
        "name": "ListCurrentGroupsResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"name\":\"Data Source Admins\",\"organizations\":[\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\"],\"description\":\"Create and modify data sources in the platform\",\"realm\":\"palantir-internal-realm\",\"attributes\":{\"multipass:realm\":[\"eab0a251-ca1a-4a84-a482-200edfb8026f\"],\"multipass:organization-rid\":[\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\"]},\"id\":\"0d1fe74e-2b70-4a93-9b1a-80070637788b\"}]}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "Group",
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
                "name": "Group",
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
                    "name": "id",
                    "description": "A Foundry Group ID.",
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
                    "example": "0d1fe74e-2b70-4a93-9b1a-80070637788b",
                    "children": []
                  },
                  {
                    "name": "name",
                    "description": "The name of the Group.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "Data Source Admins",
                    "children": []
                  },
                  {
                    "name": "description",
                    "description": "A description of the Group.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "Create and modify data sources in the platform",
                    "children": []
                  },
                  {
                    "name": "realm",
                    "description": "Identifies which Realm a User or Group is a member of.\nThe `palantir-internal-realm` is used for Users or Groups that are created in Foundry by administrators and not associated with any SSO provider.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "palantir-internal-realm",
                    "children": []
                  },
                  {
                    "name": "organizations",
                    "description": "The RIDs of the Organizations whose members can see this group. At least one Organization RID must be listed.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "OrganizationRid",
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
                        "name": "OrganizationRid",
                        "description": null,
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
                    "name": "attributes",
                    "description": "A map of the Group's attributes. Attributes prefixed with \"multipass:\" are reserved for internal use by Foundry and are subject to change.",
                    "generalDescription": null,
                    "type": {
                      "type": "mapType",
                      "mapType": {
                        "mapKeyAlias": "AttributeName",
                        "mapKeyType": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "mapValueAlias": "AttributeValues",
                        "mapValueType": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "AttributeValue",
                            "listItemType": {
                              "type": "stringType",
                              "stringType": {}
                            }
                          }
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "{\"multipass:realm\":[\"eab0a251-ca1a-4a84-a482-200edfb8026f\"],\"multipass:organization-rid\":[\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\"]}",
                    "children": [
                      {
                        "name": "AttributeName",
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
                        "example": null,
                        "children": []
                      },
                      {
                        "name": "AttributeValues",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "listType",
                          "listType": {
                            "listItemAlias": "AttributeValue",
                            "listItemType": {
                              "type": "stringType",
                              "stringType": {}
                            }
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": null,
                        "children": [
                          {
                            "name": "AttributeValue",
                            "description": null,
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
          }
        ]
      },
      "example": "{\"data\":[{\"name\":\"Data Source Admins\",\"organizations\":[\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\"],\"description\":\"Create and modify data sources in the platform\",\"realm\":\"palantir-internal-realm\",\"attributes\":{\"multipass:realm\":[\"eab0a251-ca1a-4a84-a482-200edfb8026f\"],\"multipass:organization-rid\":[\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\"]},\"id\":\"0d1fe74e-2b70-4a93-9b1a-80070637788b\"}]}"
    },
    "errorResponses": [
      {
        "name": "ListCurrentGroupsPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not listCurrent the Group.",
        "parameters": []
      }
    ]
  }
}
```
