---
title: "List Authentication Providers"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/authentication-providers/list-authentication-providers/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Authentication Providers

`GET /api/v2/admin/enrollments/{enrollmentRid}/authenticationProviders`

Operation: `v2.listAuthenticationProviders`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Lists all AuthenticationProviders.



Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listAuthenticationProviders",
    "path": "/api/v2/admin/enrollments/{enrollmentRid}/authenticationProviders",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nLists all AuthenticationProviders.\n\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.\n",
    "scopes": [
      {
        "name": "api:admin-read"
      }
    ],
    "pathParameters": [
      {
        "name": "enrollmentRid",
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
        "example": "ri.control-panel.main.customer.466f812b-f974-4478-9d4f-90402cd3def6",
        "children": []
      }
    ],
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
        "name": "ListAuthenticationProvidersResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"supportedHosts\":[\"example.palantirfoundry.com\"],\"name\":\"Example SAML Provider\",\"realm\":\"1bd3813a-ef8b-4211-bfbd-8b6485d0eb83\",\"rid\":\"ri.control-panel.main.saml.3faf689c-eaa1-4137-851f-81d58afe4c86\",\"enabled\":true,\"supportedUsernamePatterns\":[\".*@example.com\",\".*@palantir.com\"]}]}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "AuthenticationProvider",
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
                "name": "AuthenticationProvider",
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
                    "name": "rid",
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
                    "example": "ri.control-panel.main.saml.3faf689c-eaa1-4137-851f-81d58afe4c86",
                    "children": []
                  },
                  {
                    "name": "name",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "Example SAML Provider",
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
                    "example": "1bd3813a-ef8b-4211-bfbd-8b6485d0eb83",
                    "children": []
                  },
                  {
                    "name": "enabled",
                    "description": "Whether users can log in using this provider.",
                    "generalDescription": null,
                    "type": {
                      "type": "booleanType",
                      "booleanType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "true",
                    "children": []
                  },
                  {
                    "name": "supportedHosts",
                    "description": "This provider can only be utilized from these hosts.",
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "HostName",
                        "listItemType": {
                          "type": "stringType",
                          "stringType": {}
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "[\"example.palantirfoundry.com\"]",
                    "children": [
                      {
                        "name": "HostName",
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
                    "name": "supportedUsernamePatterns",
                    "description": "Users who enter usernames that match these patterns will be redirected to this authentication provider.",
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "string",
                        "listItemType": {
                          "type": "stringType",
                          "stringType": {}
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "[\".*@example.com\",\".*@palantir.com\"]",
                    "children": []
                  },
                  {
                    "name": "protocol",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "saml": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "oidc": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "saml",
                        "description": null,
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
                            "name": "serviceProviderMetadata",
                            "description": "Information that describes a Foundry Authentication Provider as a SAML service provider. All information listed here is generated by Foundry.",
                            "generalDescription": null,
                            "type": {
                              "type": "objectType",
                              "objectType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"metadataUrl\":\"https://example.palantirfoundry.com/multipass/api/collectors/3faf689c-eaa1-4137-851f-81d58afe4c86/saml/metadata\",\"certificates\":[{\"expiryDate\":\"2025-01-01T00:00:00Z\",\"commonName\":\"example.palantirfoundry.com\",\"pemCertificate\":\"-----BEGIN CERTIFICATE-----\\\\nVGhlcmUncyBzbyBtdWNoIGxlZnQgdG8gYnVpbGQhIGh0dHBzOi8vcGFsYW50aXIuY29tL2NhcmVlcnMK\\\\n-----END CERTIFICATE-----\\n\",\"usageType\":\"SIGNING\"}],\"logoutUrls\":[\"https://example.palantirfoundry.com/multipass/api/collectors/3faf689c-eaa1-4137-851f-81d58afe4c86/saml/SingleLogout\"],\"entityId\":\"urn:uuid:3faf689c-eaa1-4137-851f-81d58afe4c86\",\"acsUrls\":[\"https://example.palantirfoundry.com/multipass/api/collectors/3faf689c-eaa1-4137-851f-81d58afe4c86/saml/SSO\"]}",
                            "children": [
                              {
                                "name": "entityId",
                                "description": "The static SAML entity ID that represents this service provider.",
                                "generalDescription": null,
                                "type": {
                                  "type": "stringType",
                                  "stringType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "urn:uuid:3faf689c-eaa1-4137-851f-81d58afe4c86",
                                "children": []
                              },
                              {
                                "name": "metadataUrl",
                                "description": "A public URL from which this service provider metadata can be downloaded as XML.",
                                "generalDescription": null,
                                "type": {
                                  "type": "stringType",
                                  "stringType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "https://example.palantirfoundry.com/multipass/api/collectors/3faf689c-eaa1-4137-851f-81d58afe4c86/saml/metadata",
                                "children": []
                              },
                              {
                                "name": "acsUrls",
                                "description": "The Assertion Consumer Service (ACS) URLs for this service provider, to which the SAML identity provider\nredirects authentication responses.\n",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "string",
                                    "listItemType": {
                                      "type": "stringType",
                                      "stringType": {}
                                    }
                                  }
                                },
                                "required": false,
                                "format": null,
                                "example": "[\"https://example.palantirfoundry.com/multipass/api/collectors/3faf689c-eaa1-4137-851f-81d58afe4c86/saml/SSO\"]",
                                "children": []
                              },
                              {
                                "name": "logoutUrls",
                                "description": "The URLs for this service provider to which the SAML identity provider sends logout requests.",
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "string",
                                    "listItemType": {
                                      "type": "stringType",
                                      "stringType": {}
                                    }
                                  }
                                },
                                "required": false,
                                "format": null,
                                "example": "[\"https://example.palantirfoundry.com/multipass/api/collectors/3faf689c-eaa1-4137-851f-81d58afe4c86/saml/SingleLogout\"]",
                                "children": []
                              },
                              {
                                "name": "certificates",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "listType",
                                  "listType": {
                                    "listItemAlias": "CertificateInfo",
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
                                    "name": "CertificateInfo",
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
                                        "name": "pemCertificate",
                                        "description": "The certificate, in PEM format.",
                                        "generalDescription": null,
                                        "type": {
                                          "type": "stringType",
                                          "stringType": {}
                                        },
                                        "required": true,
                                        "format": null,
                                        "example": "-----BEGIN CERTIFICATE-----\\nVGhlcmUncyBzbyBtdWNoIGxlZnQgdG8gYnVpbGQhIGh0dHBzOi8vcGFsYW50aXIuY29tL2NhcmVlcnMK\\n-----END CERTIFICATE-----\n",
                                        "children": []
                                      },
                                      {
                                        "name": "commonName",
                                        "description": null,
                                        "generalDescription": null,
                                        "type": {
                                          "type": "stringType",
                                          "stringType": {}
                                        },
                                        "required": false,
                                        "format": null,
                                        "example": "example.palantirfoundry.com",
                                        "children": []
                                      },
                                      {
                                        "name": "expiryDate",
                                        "description": null,
                                        "generalDescription": null,
                                        "type": {
                                          "type": "stringType",
                                          "stringType": {}
                                        },
                                        "required": true,
                                        "format": {
                                          "type": "dateTimeFormat",
                                          "dateTimeFormat": {}
                                        },
                                        "example": "2025-01-01T00:00:00Z",
                                        "children": []
                                      },
                                      {
                                        "name": "usageType",
                                        "description": null,
                                        "generalDescription": null,
                                        "type": {
                                          "type": "enumType",
                                          "enumType": {
                                            "items": [
                                              "ENCRYPTION",
                                              "SIGNING",
                                              "UNSPECIFIED"
                                            ]
                                          }
                                        },
                                        "required": true,
                                        "format": null,
                                        "example": "SIGNING",
                                        "children": []
                                      }
                                    ]
                                  }
                                ]
                              }
                            ]
                          }
                        ]
                      },
                      {
                        "name": "oidc",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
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
      },
      "example": "{\"data\":[{\"supportedHosts\":[\"example.palantirfoundry.com\"],\"name\":\"Example SAML Provider\",\"realm\":\"1bd3813a-ef8b-4211-bfbd-8b6485d0eb83\",\"rid\":\"ri.control-panel.main.saml.3faf689c-eaa1-4137-851f-81d58afe4c86\",\"enabled\":true,\"supportedUsernamePatterns\":[\".*@example.com\",\".*@palantir.com\"]}]}"
    },
    "errorResponses": [
      {
        "name": "EnrollmentNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Enrollment could not be found.",
        "parameters": [
          "enrollmentRid"
        ]
      }
    ]
  }
}
```
