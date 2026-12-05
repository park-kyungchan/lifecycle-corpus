---
title: "Get Users Batch"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/users/get-users-batch/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Users Batch

`POST /api/v2/admin/users/getBatch`

Operation: `v2.getUsersBatch`

Execute multiple get requests on User.

The maximum batch size for this endpoint is 500.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.getUsersBatch",
    "path": "/api/v2/admin/users/getBatch",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Execute multiple get requests on User.\n\nThe maximum batch size for this endpoint is 500.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.\n",
    "scopes": [
      {
        "name": "api:admin-read"
      }
    ],
    "pathParameters": [],
    "queryParameters": [],
    "request": {
      "body": {
        "name": "body",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "listType",
          "listType": {
            "listItemAlias": "GetUsersBatchRequestElement",
            "listItemType": {
              "type": "objectType",
              "objectType": {}
            }
          }
        },
        "required": true,
        "format": null,
        "example": null,
        "children": [
          {
            "name": "GetUsersBatchRequestElement",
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
                "name": "userId",
                "description": "A Foundry User ID.\n",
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
                "example": "dd05feb8-662a-445d-8f4c-ce92d46bedeb",
                "children": []
              },
              {
                "name": "status",
                "description": "Present status of user.",
                "generalDescription": null,
                "type": {
                  "type": "enumType",
                  "enumType": {
                    "items": [
                      "ACTIVE",
                      "DELETED"
                    ]
                  }
                },
                "required": false,
                "format": null,
                "example": "ACTIVE",
                "children": []
              }
            ]
          }
        ]
      },
      "example": "[{\"userId\":\"0d1fe74e-2b70-4a93-9b1a-80070637788b\",\"status\":\"ACTIVE\"}]"
    },
    "response": {
      "body": {
        "name": "GetUsersBatchResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":{\"0d1fe74e-2b70-4a93-9b1a-80070637788b\":{\"givenName\":\"John\",\"familyName\":\"Smith\",\"organization\":\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\",\"realm\":\"palantir-internal-realm\",\"attributes\":{\"multipass:givenName\":[\"John\"],\"multipass:familyName\":[\"Smith\"],\"multipass:email:primary\":[\"jsmith@example.com\"],\"multipass:realm\":[\"eab0a251-ca1a-4a84-a482-200edfb8026f\"],\"multipass:organization-rid\":[\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\"],\"department\":[\"Finance\"],\"jobTitle\":[\"Accountant\"]},\"id\":\"0d1fe74e-2b70-4a93-9b1a-80070637788b\",\"email\":\"jsmith@example.com\",\"username\":\"jsmith\",\"status\":\"ACTIVE\"}}}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "mapType",
              "mapType": {
                "mapKeyAlias": "UserId",
                "mapKeyType": {
                  "type": "stringType",
                  "stringType": {}
                },
                "mapValueAlias": "User",
                "mapValueType": {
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
                "name": "UserId",
                "description": "A Foundry User ID.\n",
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
                "name": "User",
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
                    "description": "A Foundry User ID.\n",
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
                    "example": "dd05feb8-662a-445d-8f4c-ce92d46bedeb",
                    "children": []
                  },
                  {
                    "name": "username",
                    "description": "The Foundry username of the User. This is unique within the realm.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "jsmith",
                    "children": []
                  },
                  {
                    "name": "givenName",
                    "description": "The given name of the User.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "John",
                    "children": []
                  },
                  {
                    "name": "familyName",
                    "description": "The family name (last name) of the User.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "Smith",
                    "children": []
                  },
                  {
                    "name": "email",
                    "description": "The email at which to contact a User. Multiple users may have the same email address.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "jsmith@example.com",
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
                    "name": "organization",
                    "description": "The RID of the user's primary Organization. This will be blank for third-party application service users.",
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
                    "example": "ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa",
                    "children": []
                  },
                  {
                    "name": "status",
                    "description": "The current status of the user.",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "ACTIVE",
                          "DELETED"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "ACTIVE",
                    "children": []
                  },
                  {
                    "name": "attributes",
                    "description": "A map of the User's attributes. Attributes prefixed with \"multipass:\" are reserved for internal use by\nFoundry and are subject to change. Additional attributes may be configured by Foundry administrators in \nControl Panel and populated by the User's SSO provider upon login.\n",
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
                    "example": "{\"multipass:givenName\":[\"John\"],\"multipass:familyName\":[\"Smith\"],\"multipass:email:primary\":[\"jsmith@example.com\"],\"multipass:realm\":[\"eab0a251-ca1a-4a84-a482-200edfb8026f\"],\"multipass:organization-rid\":[\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\"],\"department\":[\"Finance\"],\"jobTitle\":[\"Accountant\"]}",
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
      "example": "{\"data\":{\"0d1fe74e-2b70-4a93-9b1a-80070637788b\":{\"givenName\":\"John\",\"familyName\":\"Smith\",\"organization\":\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\",\"realm\":\"palantir-internal-realm\",\"attributes\":{\"multipass:givenName\":[\"John\"],\"multipass:familyName\":[\"Smith\"],\"multipass:email:primary\":[\"jsmith@example.com\"],\"multipass:realm\":[\"eab0a251-ca1a-4a84-a482-200edfb8026f\"],\"multipass:organization-rid\":[\"ri.multipass..organization.c30ee6ad-b5e4-4afe-a74f-fe4a289f2faa\"],\"department\":[\"Finance\"],\"jobTitle\":[\"Accountant\"]},\"id\":\"0d1fe74e-2b70-4a93-9b1a-80070637788b\",\"email\":\"jsmith@example.com\",\"username\":\"jsmith\",\"status\":\"ACTIVE\"}}}"
    },
    "errorResponses": []
  }
}
```
