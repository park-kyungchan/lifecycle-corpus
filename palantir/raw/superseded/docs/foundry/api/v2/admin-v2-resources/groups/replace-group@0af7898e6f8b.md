---
title: "Replace Group"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/groups/replace-group/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Replace Group

`PUT /api/v2/admin/groups/{groupId}`

Operation: `v2.replaceGroup`

When replacing groups, you must send all attributes that begin with `multipass:` exactly as they appear when calling the Get Group endpoint.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.replaceGroup",
    "path": "/api/v2/admin/groups/{groupId}",
    "operationType": {
      "type": "put",
      "put": {}
    },
    "description": "When replacing groups, you must send all attributes that begin with `multipass:` exactly as they appear when calling the Get Group endpoint.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-write`.\n",
    "scopes": [
      {
        "name": "api:admin-write"
      }
    ],
    "pathParameters": [
      {
        "name": "groupId",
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
      }
    ],
    "queryParameters": [],
    "request": {
      "body": {
        "name": "ReplaceGroupRequest",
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
      },
      "example": "{\"name\":\"Data Source Admins\",\"organizations\":[\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\"],\"description\":\"Create and modify data sources in the platform\",\"attributes\":{\"multipass:realm\":[\"eab0a251-ca1a-4a84-a482-200edfb8026f\"],\"multipass:organization-rid\":[\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\"]}}"
    },
    "response": {
      "body": {
        "name": "Group",
        "description": "The replaced Group",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"name\":\"Data Source Admins\",\"organizations\":[\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\"],\"description\":\"Create and modify data sources in the platform\",\"realm\":\"palantir-internal-realm\",\"attributes\":{\"multipass:realm\":[\"eab0a251-ca1a-4a84-a482-200edfb8026f\"],\"multipass:organization-rid\":[\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\"]},\"id\":\"0d1fe74e-2b70-4a93-9b1a-80070637788b\"}",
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
      },
      "example": "{\"name\":\"Data Source Admins\",\"organizations\":[\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\"],\"description\":\"Create and modify data sources in the platform\",\"realm\":\"palantir-internal-realm\",\"attributes\":{\"multipass:realm\":[\"eab0a251-ca1a-4a84-a482-200edfb8026f\"],\"multipass:organization-rid\":[\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\"]},\"id\":\"0d1fe74e-2b70-4a93-9b1a-80070637788b\"}"
    },
    "errorResponses": [
      {
        "name": "InvalidGroupOrganizations",
        "errorCode": "INVALID_ARGUMENT",
        "description": "At least one Organization RID must be provided for a group",
        "parameters": []
      },
      {
        "name": "GroupNameAlreadyExists",
        "errorCode": "INVALID_ARGUMENT",
        "description": "A group with this name already exists",
        "parameters": [
          "groupName"
        ]
      },
      {
        "name": "AttributesNotEditable",
        "errorCode": "INVALID_ARGUMENT",
        "description": "One or more attributes are not editable. Attributes prefixed with \"multipass:\" are reserved for internal use by Foundry and are not editable.",
        "parameters": [
          "attributeNames"
        ]
      },
      {
        "name": "ReplaceGroupPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not replace the Group.",
        "parameters": [
          "groupId"
        ]
      },
      {
        "name": "GroupNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Group could not be found.",
        "parameters": [
          "groupId"
        ]
      }
    ]
  }
}
```
