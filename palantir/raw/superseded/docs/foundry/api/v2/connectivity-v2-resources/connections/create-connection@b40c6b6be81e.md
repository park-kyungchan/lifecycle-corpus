---
title: "Create Connection"
source_url: "https://www.palantir.com/docs/foundry/api/v2/connectivity-v2-resources/connections/create-connection/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Connection

`POST /api/v2/connectivity/connections`

Operation: `v2.createConnection`

Creates a new Connection with a [direct connection](/docs/foundry/data-connection/core-concepts/#direct-connection) runtime.

Any secrets specified in the request body are transmitted over the network encrypted using TLS. Once the
secrets reach Foundry's servers, they will be temporarily decrypted and remain in plaintext in memory to
be processed as needed. They will stay in plaintext in memory until the garbage collection process cleans
up the memory. The secrets are always stored encrypted on our servers.
By using this endpoint, you acknowledge and accept any potential risks associated with the temporary
in-memory handling of secrets. If you do not want your secrets to be temporarily decrypted, you should
use the Foundry UI instead.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-connection-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.createConnection",
    "path": "/api/v2/connectivity/connections",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Creates a new Connection with a [direct connection](/docs/foundry/data-connection/core-concepts/#direct-connection) runtime.\n\nAny secrets specified in the request body are transmitted over the network encrypted using TLS. Once the\nsecrets reach Foundry's servers, they will be temporarily decrypted and remain in plaintext in memory to\nbe processed as needed. They will stay in plaintext in memory until the garbage collection process cleans\nup the memory. The secrets are always stored encrypted on our servers.\nBy using this endpoint, you acknowledge and accept any potential risks associated with the temporary\nin-memory handling of secrets. If you do not want your secrets to be temporarily decrypted, you should\nuse the Foundry UI instead.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-connection-write`.\n",
    "scopes": [
      {
        "name": "api:connectivity-connection-write"
      }
    ],
    "pathParameters": [],
    "queryParameters": [],
    "request": {
      "body": {
        "name": "CreateConnectionRequest",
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
            "name": "parentFolderRid",
            "description": "The unique resource identifier (RID) of a Folder.",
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
            "example": "ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791",
            "children": []
          },
          {
            "name": "configuration",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "s3": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "rest": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "snowflake": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "databricks": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "smb": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "jdbc": {
                    "type": "objectType",
                    "objectType": {}
                  }
                }
              }
            },
            "required": true,
            "format": null,
            "example": "{\"type\":\"jdbc\",\"url\":\"jdbc:postgresql://localhost:5432/test\",\"driverClass\":\"org.postgresql.Driver\"}",
            "children": [
              {
                "name": "s3",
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
                    "name": "connectionTimeoutMillis",
                    "description": "The amount of time (in milliseconds) to wait when initially establishing a connection before giving up and timing out.\nIf not specified, defaults to 10000 as defined by the [AWS SDK default](https://docs.aws.amazon.com/AWSJavaSDK/latest/javadoc/com/amazonaws/ClientConfiguration.html#DEFAULT_CONNECTION_TIMEOUT).\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": {
                      "type": "longFormat",
                      "longFormat": {}
                    },
                    "example": "",
                    "children": []
                  },
                  {
                    "name": "maxErrorRetry",
                    "description": "The maximum number of retry attempts for failed requests to the S3 service.\nIf not specified, defaults to 3 as defined by the [AWS SDK default](https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/retry-strategy.html#retry-strategies).\n",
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
                    "name": "bucketUrl",
                    "description": "The URL of the S3 bucket. The URL should contain a trailing slash.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "s3://my-test-bucket/",
                    "children": []
                  },
                  {
                    "name": "clientKmsConfiguration",
                    "description": "The client-side KMS key to use for encryption and decryption of data in the S3 bucket.\nIf not specified, the default KMS key for the bucket is used.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "{\"kmsRegion\":\"us-west-1\",\"kmsKey\":\"arn:aws:kms:us-west-1:123456789012:key/1234abcd-12ab-34cd-56ef-1234567890ab\"}",
                    "children": [
                      {
                        "name": "kmsKey",
                        "description": "The client-side KMS key to use for encryption and decryption of data in the S3 bucket.\nIf not specified, the default KMS key for the bucket is used.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "arn:aws:kms:us-west-1:123456789012:key/1234abcd-12ab-34cd-56ef-1234567890ab",
                        "children": []
                      },
                      {
                        "name": "kmsRegion",
                        "description": "The region of the client-side KMS key to use for encryption and decryption of data in the S3 bucket.\nIf not specified, the default KMS key region for the bucket is used.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "us-west-1",
                        "children": []
                      }
                    ]
                  },
                  {
                    "name": "matchSubfolderExactly",
                    "description": "If true, only files in the subfolder specified in the bucket URL will be synced.\nIf false, all files in the bucket will be synced.\nIf not specified, defaults to false.\n",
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
                    "name": "stsRoleConfiguration",
                    "description": "The configuration needed to assume a role to connect to the S3 external system.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "{\"stsEndpoint\":\"https://sts.us-west-1.amazonaws.com\",\"roleArn\":\"arn:aws:iam::123456789012:role/my-role\",\"roleSessionDuration\":{\"unit\":\"SECONDS\",\"value\":30}}",
                    "children": [
                      {
                        "name": "roleArn",
                        "description": "The Amazon Resource Name (ARN) of the role to assume.\nFor more information, see the official [AWS documentation](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#principal-arn-format).\n",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "arn:aws:iam::123456789012:role/my-role",
                        "children": []
                      },
                      {
                        "name": "roleSessionName",
                        "description": "An identifier for the assumed role session.\nThe value can be any string that you assume will be unique within the AWS account.\nFor more information, see the official [AWS documentation](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html#API_AssumeRole_RequestParameters).\n",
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
                        "name": "roleSessionDuration",
                        "description": "The duration of the role session.\nThe value specified can range from 900 seconds (15 minutes) up to the maximum session duration set for the role.\nThe maximum session duration setting can have a value from 1 hour to 12 hours. For more details see the official [AWS documentation](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html#API_AssumeRole_RequestParameters).\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"unit\":\"SECONDS\",\"value\":30}",
                        "children": [
                          {
                            "name": "value",
                            "description": "The duration value.",
                            "generalDescription": null,
                            "type": {
                              "type": "integerType",
                              "integerType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "30",
                            "children": []
                          },
                          {
                            "name": "unit",
                            "description": "The unit of duration.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MILLISECONDS",
                                  "SECONDS",
                                  "MINUTES",
                                  "HOURS",
                                  "DAYS",
                                  "WEEKS",
                                  "MONTHS",
                                  "YEARS"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "SECONDS",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "externalId",
                        "description": "A unique identifier that is used by third parties when assuming roles in their customers' accounts.\nFor more information, see the official [AWS documentation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-user_externalid.html).\n",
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
                        "name": "stsEndpoint",
                        "description": "By default, the AWS Security Token Service (AWS STS) is available as a global service, and all AWS STS requests go to a single endpoint at https://sts.amazonaws.com.\nAWS recommends using Regional AWS STS endpoints instead of the global endpoint to reduce latency, build in redundancy, and increase session token validity.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "https://sts.us-west-1.amazonaws.com",
                        "children": []
                      }
                    ]
                  },
                  {
                    "name": "s3Endpoint",
                    "description": "The endpoint of the S3 service. This is used to connect to a custom S3 service that is not AWS S3.\nIf not specified, defaults to the [AWS S3 endpoint](https://docs.aws.amazon.com/general/latest/gr/s3.html).\nWarning: Specifying a region and a custom endpoint containing a region can lead to unexpected behavior.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "https://my-custom-s3-endpoint.com",
                    "children": []
                  },
                  {
                    "name": "socketTimeoutMillis",
                    "description": "The amount of time (in milliseconds) to wait for data to be transferred over an established, open connection.\nIf not specified, defaults to 50000 as defined by the [AWS SDK default](https://docs.aws.amazon.com/AWSJavaSDK/latest/javadoc/com/amazonaws/ClientConfiguration.html#DEFAULT_SOCKET_TIMEOUT).\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": {
                      "type": "longFormat",
                      "longFormat": {}
                    },
                    "example": "",
                    "children": []
                  },
                  {
                    "name": "enableRequesterPays",
                    "description": "Defaults to false, unless set and overwritten.\nIf true, includes the [requester pays header](https://docs.aws.amazon.com/AmazonS3/latest/userguide/RequesterPaysBuckets.html)\nin requests, allowing reads from requester pays buckets.\n",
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
                    "name": "s3EndpointSigningRegion",
                    "description": "The region used when constructing the S3 client using a custom endpoint.\nThis is often not required and would only be needed if you are using the S3 connector with an S3-compliant third-party API,\nand are also setting a custom endpoint that requires a non-default region.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "us-west-1",
                    "children": []
                  },
                  {
                    "name": "region",
                    "description": "The region representing the location of the S3 bucket.\nWarning: Specifying a region and a custom endpoint containing a region can lead to unexpected behavior.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "us-west-1",
                    "children": []
                  },
                  {
                    "name": "authenticationMode",
                    "description": "The authentication mode to use to connect to the S3 external system. No authentication mode is required\nto connect to publicly accessible AWS S3 buckets.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "awsAccessKey": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "cloudIdentity": {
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
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "awsAccessKey",
                        "description": "[Access keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html) are long-term \ncredentials for an IAM user or the AWS account root user.\nAccess keys consist of two parts: an access key ID (for example, AKIAIOSFODNN7EXAMPLE) and a secret access \nkey (for example, wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY). You must use both the access key ID and \nsecret access key together to authenticate your requests.\n",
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
                            "name": "accessKeyId",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "AKIAIOSFODNN7EXAMPLE",
                            "children": []
                          },
                          {
                            "name": "secretAccessKey",
                            "description": "When reading an encrypted property, the secret name representing the encrypted value will be returned.\nWhen writing to an encrypted property:\n- If a plaintext value is passed as an input, the plaintext value will be encrypted and saved to the property.\n- If a secret name is passed as an input, the secret name must match the existing secret name of the property\n  and the property will retain its previously encrypted value.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "asSecretName": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "asPlaintextValue": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}",
                            "children": [
                              {
                                "name": "asSecretName",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "Password",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "asPlaintextValue",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "MySecretPassword",
                                    "children": []
                                  }
                                ]
                              }
                            ]
                          }
                        ]
                      },
                      {
                        "name": "cloudIdentity",
                        "description": "[Cloud identities](/docs/foundry/administration/configure-cloud-identities/) allow you to authenticate to \ncloud provider resources without the use of static credentials.\n",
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
                            "name": "cloudIdentityRid",
                            "description": "The Resource Identifier (RID) of a Cloud Identity.\n",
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
                            "example": "ri.resource-policy-manager.global.cloud-identity.9dfdc25e-c506-4757-96d5-d22be70d596d",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "oidc",
                        "description": "[OpenID Connect (OIDC)](/docs/foundry/data-connection/oidc/) is an open authentication protocol that allows \nyou to authenticate to external system resources without the use of static credentials.\n",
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
                            "name": "audience",
                            "description": "The configured audience that identifies the external system.",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "sts.amazonaws.com",
                            "children": []
                          },
                          {
                            "name": "issuerUrl",
                            "description": "The URL that identifies Foundry as an OIDC identity provider.",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "https://pltroidcpublicexample.blob.store.com/foundry",
                            "children": []
                          },
                          {
                            "name": "subject",
                            "description": "The RID of the Connection that is connecting to the external system.",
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
                            "example": "ri.magritte..source.c078b71b-92f9-41b6-b0df-3760f411120b",
                            "children": []
                          }
                        ]
                      }
                    ]
                  },
                  {
                    "name": "proxyConfiguration",
                    "description": "The configuration needed to connect to the S3 external system through a proxy.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "{\"protocol\":\"HTTP\",\"credentials\":{\"password\":{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}}}",
                    "children": [
                      {
                        "name": "host",
                        "description": "Domain name, IPv4, or IPv6 address. \n`protocol` and `port` must be specified separately.\n",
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
                        "name": "port",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "integerType",
                          "integerType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "nonProxyHosts",
                        "description": "A list of hosts that can bypass the proxy, such as those used for STS Role. You can also use \"*\" wildcards.",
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
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "protocol",
                        "description": "If defined, must be \"HTTP\" or \"HTTPS\". Defaults to \"HTTPS\".\n",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "HTTP",
                              "HTTPS"
                            ]
                          }
                        },
                        "required": false,
                        "format": null,
                        "example": "HTTP",
                        "children": []
                      },
                      {
                        "name": "credentials",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"password\":{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}}",
                        "children": [
                          {
                            "name": "username",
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
                            "name": "password",
                            "description": "When reading an encrypted property, the secret name representing the encrypted value will be returned.\nWhen writing to an encrypted property:\n- If a plaintext value is passed as an input, the plaintext value will be encrypted and saved to the property.\n- If a secret name is passed as an input, the secret name must match the existing secret name of the property\n  and the property will retain its previously encrypted value.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "asSecretName": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "asPlaintextValue": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}",
                            "children": [
                              {
                                "name": "asSecretName",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "Password",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "asPlaintextValue",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "MySecretPassword",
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
                    "name": "maxConnections",
                    "description": "The maximum number of HTTP connections to the S3 service per sync.\nIf not specified, defaults to 50 as defined by the [AWS SDK default](https://docs.aws.amazon.com/AWSJavaSDK/latest/javadoc/com/amazonaws/ClientConfiguration.html#DEFAULT_MAX_CONNECTIONS).\n",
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
              {
                "name": "rest",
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
                    "name": "additionalSecrets",
                    "description": "Additional secrets that can be referenced in code and webhook configurations.\nIf not provided, no additional secrets will be created.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "asSecretsWithPlaintextValues": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "asSecretsNames": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "asSecretsWithPlaintextValues",
                        "description": "A map representing secret name to plaintext secret value pairs.\nThis should be used when creating or updating additional secrets for a REST connection.\n",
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
                            "name": "secrets",
                            "description": "The additional secrets that can be referenced in code and webhook configurations.",
                            "generalDescription": null,
                            "type": {
                              "type": "mapType",
                              "mapType": {
                                "mapKeyAlias": "SecretName",
                                "mapKeyType": {
                                  "type": "stringType",
                                  "stringType": {}
                                },
                                "mapValueAlias": "PlaintextValue",
                                "mapValueType": {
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
                                "name": "SecretName",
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
                                "name": "PlaintextValue",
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
                      },
                      {
                        "name": "asSecretsNames",
                        "description": "A list of secret names that can be referenced in code and webhook configurations.\nThis will be provided to the client when fetching the RestConnectionConfiguration.\n",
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
                            "name": "secretNames",
                            "description": "The names of the additional secrets that can be referenced in code and webhook configurations.",
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "SecretName",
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
                                "name": "SecretName",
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
                  {
                    "name": "oauth2ClientRid",
                    "description": "The RID of the [Outbound application](/docs/foundry/administration/configure-outbound-applications) that is used to authenticate to the external system via OAuth2.\nCurrently, a connection may use only one outbound application for OAuth 2.0 authentication.\nSelecting a different outbound application will update the configuration for all domains with OAuth 2.0 as the selected authorization.\n",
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
                    "name": "domains",
                    "description": "The domains that the connection is allowed to access.\nAt least one domain must be specified.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "Domain",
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
                        "name": "Domain",
                        "description": "The domain that the connection is allowed to access.",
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
                            "name": "scheme",
                            "description": "The scheme of the domain that the connection is allowed to access.\nIf not specified, defaults to HTTPS.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "HTTP",
                                  "HTTPS"
                                ]
                              }
                            },
                            "required": false,
                            "format": null,
                            "example": "HTTP",
                            "children": []
                          },
                          {
                            "name": "host",
                            "description": "The domain name, IPv4, or IPv6 address.",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "my-rest-api.com",
                            "children": []
                          },
                          {
                            "name": "port",
                            "description": "The port number of the domain that the connection is allowed to access.",
                            "generalDescription": null,
                            "type": {
                              "type": "integerType",
                              "integerType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": "443",
                            "children": []
                          },
                          {
                            "name": "auth",
                            "description": "The URI scheme must be HTTPS if using any authentication.\nIf not specified, no authentication is required.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "bearerToken": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "apiKey": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "basic": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "oauth2": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": false,
                            "format": null,
                            "example": "",
                            "children": [
                              {
                                "name": "bearerToken",
                                "description": "The bearer token used to authenticate to the external system.",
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
                                    "name": "bearerToken",
                                    "description": "When reading an encrypted property, the secret name representing the encrypted value will be returned.\nWhen writing to an encrypted property:\n- If a plaintext value is passed as an input, the plaintext value will be encrypted and saved to the property.\n- If a secret name is passed as an input, the secret name must match the existing secret name of the property\n  and the property will retain its previously encrypted value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "asSecretName": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "asPlaintextValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          }
                                        }
                                      }
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}",
                                    "children": [
                                      {
                                        "name": "asSecretName",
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
                                            "name": "value",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "stringType",
                                              "stringType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "Password",
                                            "children": []
                                          }
                                        ]
                                      },
                                      {
                                        "name": "asPlaintextValue",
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
                                            "name": "value",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "stringType",
                                              "stringType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "MySecretPassword",
                                            "children": []
                                          }
                                        ]
                                      }
                                    ]
                                  }
                                ]
                              },
                              {
                                "name": "apiKey",
                                "description": "The API key used to authenticate to the external system.\nThis can be configured as a header or query parameter.\n",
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
                                    "name": "location",
                                    "description": "The location of the API key in the request.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "header": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "queryParameter": {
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
                                        "name": "header",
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
                                            "name": "headerName",
                                            "description": "The name of the header that the API key is passed in.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "stringType",
                                              "stringType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "X-API-KEY",
                                            "children": []
                                          }
                                        ]
                                      },
                                      {
                                        "name": "queryParameter",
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
                                            "name": "queryParameterName",
                                            "description": "The name of the query parameter that the API key is passed in.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "stringType",
                                              "stringType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "api_key",
                                            "children": []
                                          }
                                        ]
                                      }
                                    ]
                                  },
                                  {
                                    "name": "apiKey",
                                    "description": "The value of the API key.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "asSecretName": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "asPlaintextValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          }
                                        }
                                      }
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}",
                                    "children": [
                                      {
                                        "name": "asSecretName",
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
                                            "name": "value",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "stringType",
                                              "stringType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "Password",
                                            "children": []
                                          }
                                        ]
                                      },
                                      {
                                        "name": "asPlaintextValue",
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
                                            "name": "value",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "stringType",
                                              "stringType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "MySecretPassword",
                                            "children": []
                                          }
                                        ]
                                      }
                                    ]
                                  }
                                ]
                              },
                              {
                                "name": "basic",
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
                                    "name": "username",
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
                                    "name": "password",
                                    "description": "When reading an encrypted property, the secret name representing the encrypted value will be returned.\nWhen writing to an encrypted property:\n- If a plaintext value is passed as an input, the plaintext value will be encrypted and saved to the property.\n- If a secret name is passed as an input, the secret name must match the existing secret name of the property\n  and the property will retain its previously encrypted value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "asSecretName": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "asPlaintextValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          }
                                        }
                                      }
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}",
                                    "children": [
                                      {
                                        "name": "asSecretName",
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
                                            "name": "value",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "stringType",
                                              "stringType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "Password",
                                            "children": []
                                          }
                                        ]
                                      },
                                      {
                                        "name": "asPlaintextValue",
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
                                            "name": "value",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "stringType",
                                              "stringType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "MySecretPassword",
                                            "children": []
                                          }
                                        ]
                                      }
                                    ]
                                  }
                                ]
                              },
                              {
                                "name": "oauth2",
                                "description": "In order to use OAuth2 you must have an Outbound application configured in the [Foundry Control Panel Organization settings](/docs/foundry/administration/configure-outbound-applications#create-an-outbound-application).\nThe RID of the Outbound application must be configured in the RestConnectionConfiguration in the `oauth2ClientRid` field.\n",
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
              {
                "name": "snowflake",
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
                    "name": "schema",
                    "description": "Specifies the default schema to use for the specified database once connected. If unspecified, \ndefaults to the empty string.\nThe specified schema should be an existing schema for which the specified default role has privileges.\n\nSee https://docs.snowflake.com/developer-guide/jdbc/jdbc-parameters#schema\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "myschema",
                    "children": []
                  },
                  {
                    "name": "database",
                    "description": "Specifies the default database to use once connected. If unspecified, defaults to the empty string.\nThe specified database should be an existing database for which the specified default role has privileges.\n\nSee https://docs.snowflake.com/developer-guide/jdbc/jdbc-parameters#db\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "mydatabase",
                    "children": []
                  },
                  {
                    "name": "role",
                    "description": "Specifies the default access control role to use in the Snowflake session initiated by the driver. \nIf unspecified, no role will be used when the session is initiated by the driver.\n\nThe specified role should be an existing role that has already been assigned to the specified user for \nthe driver. If the specified role has not already been assigned to the user, the role is not used when \nthe session is initiated by the driver.\n\nSee https://docs.snowflake.com/developer-guide/jdbc/jdbc-parameters#role\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "myrole",
                    "children": []
                  },
                  {
                    "name": "accountIdentifier",
                    "description": "An [account identifier](https://docs.snowflake.com/en/user-guide/admin-account-identifier) uniquely \nidentifies a Snowflake account within your organization, as well as throughout the global network of \nSnowflake-supported cloud platforms and cloud regions.\n\nThe URL for an account uses the following format: <account_identifier>.snowflakecomputing.com.\nAn example URL is https://acme-test_aws_us_east_2.snowflakecomputing.com.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "acme-test_aws_us_east_2",
                    "children": []
                  },
                  {
                    "name": "jdbcProperties",
                    "description": "A map of [properties](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/util/Properties.html) passed \nto the JDBC driver to configure behavior. Refer to the documentation of your specific connection type for additional \navailable JDBC properties to add to your connection configuration.\nThis should only contain unencrypted properties, all values specified here are sent unencrypted to Foundry.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "mapType",
                      "mapType": {
                        "mapKeyAlias": "string",
                        "mapKeyType": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "mapValueAlias": "string",
                        "mapValueType": {
                          "type": "stringType",
                          "stringType": {}
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "{\"propertyName1\":\"propertyValue1\",\"propertyName2\":\"propertyValue2\"}",
                    "children": []
                  },
                  {
                    "name": "warehouse",
                    "description": "Specifies the virtual warehouse to use once connected. If unspecified, defaults to the empty string. \nThe specified warehouse should be an existing warehouse for which the specified default role has privileges.\n\nSee https://docs.snowflake.com/developer-guide/jdbc/jdbc-parameters#warehouse\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "mywarehouse",
                    "children": []
                  },
                  {
                    "name": "authenticationMode",
                    "description": "The authentication mode to use to connect to the Snowflake database.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "externalOauth": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "keyPair": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "basic": {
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
                        "name": "externalOauth",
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
                      },
                      {
                        "name": "keyPair",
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
                            "name": "privateKey",
                            "description": "When reading an encrypted property, the secret name representing the encrypted value will be returned.\nWhen writing to an encrypted property:\n- If a plaintext value is passed as an input, the plaintext value will be encrypted and saved to the property.\n- If a secret name is passed as an input, the secret name must match the existing secret name of the property\n  and the property will retain its previously encrypted value.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "asSecretName": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "asPlaintextValue": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}",
                            "children": [
                              {
                                "name": "asSecretName",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "Password",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "asPlaintextValue",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "MySecretPassword",
                                    "children": []
                                  }
                                ]
                              }
                            ]
                          },
                          {
                            "name": "user",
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
                          }
                        ]
                      },
                      {
                        "name": "basic",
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
                            "name": "password",
                            "description": "When reading an encrypted property, the secret name representing the encrypted value will be returned.\nWhen writing to an encrypted property:\n- If a plaintext value is passed as an input, the plaintext value will be encrypted and saved to the property.\n- If a secret name is passed as an input, the secret name must match the existing secret name of the property\n  and the property will retain its previously encrypted value.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "asSecretName": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "asPlaintextValue": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}",
                            "children": [
                              {
                                "name": "asSecretName",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "Password",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "asPlaintextValue",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "MySecretPassword",
                                    "children": []
                                  }
                                ]
                              }
                            ]
                          },
                          {
                            "name": "username",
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
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "databricks",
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
                    "name": "hostName",
                    "description": "The hostname of the Databricks workspace.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "west-us-2.azuredatabricks.net",
                    "children": []
                  },
                  {
                    "name": "httpPath",
                    "description": "The Databricks compute resource’s HTTP Path value.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "/sql/1.0/warehouses/1234",
                    "children": []
                  },
                  {
                    "name": "jdbcProperties",
                    "description": "A map of [properties](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/util/Properties.html) passed \nto the JDBC driver to configure behavior. Refer to the documentation of your specific connection type for additional \navailable JDBC properties to add to your connection configuration.\nThis should only contain unencrypted properties, all values specified here are sent unencrypted to Foundry.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "mapType",
                      "mapType": {
                        "mapKeyAlias": "string",
                        "mapKeyType": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "mapValueAlias": "string",
                        "mapValueType": {
                          "type": "stringType",
                          "stringType": {}
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "{\"propertyName1\":\"propertyValue1\",\"propertyName2\":\"propertyValue2\"}",
                    "children": []
                  },
                  {
                    "name": "authentication",
                    "description": "The method of authentication to use.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "workflowIdentityFederation": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "oauthM2M": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "personalAccessToken": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "basic": {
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
                        "name": "workflowIdentityFederation",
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
                            "name": "audience",
                            "description": "Identifies the recipients that the access token is intended for as a string URI. \nThis should be the primary host name where the Connection lives.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "https://example.palantirfoundry.com",
                            "children": []
                          },
                          {
                            "name": "servicePrincipalApplicationId",
                            "description": "The ID of the Databricks [service principal](https://docs.databricks.com/aws/en/admin/users-groups/service-principals). \nIf provided, a federated JWT token is exchanged using a\nservice principal federation policy. If not provided, a federated JWT token is exchanged using an account\nfederation policy.\n",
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
                      {
                        "name": "oauthM2M",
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
                            "name": "clientID",
                            "description": "The client ID for the service principal.",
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
                            "name": "clientSecret",
                            "description": "The value of the client secret.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "asSecretName": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "asPlaintextValue": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}",
                            "children": [
                              {
                                "name": "asSecretName",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "Password",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "asPlaintextValue",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "MySecretPassword",
                                    "children": []
                                  }
                                ]
                              }
                            ]
                          }
                        ]
                      },
                      {
                        "name": "personalAccessToken",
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
                            "name": "personalAccessToken",
                            "description": "When reading an encrypted property, the secret name representing the encrypted value will be returned.\nWhen writing to an encrypted property:\n- If a plaintext value is passed as an input, the plaintext value will be encrypted and saved to the property.\n- If a secret name is passed as an input, the secret name must match the existing secret name of the property\n  and the property will retain its previously encrypted value.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "asSecretName": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "asPlaintextValue": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}",
                            "children": [
                              {
                                "name": "asSecretName",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "Password",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "asPlaintextValue",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "MySecretPassword",
                                    "children": []
                                  }
                                ]
                              }
                            ]
                          }
                        ]
                      },
                      {
                        "name": "basic",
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
                            "name": "password",
                            "description": "When reading an encrypted property, the secret name representing the encrypted value will be returned.\nWhen writing to an encrypted property:\n- If a plaintext value is passed as an input, the plaintext value will be encrypted and saved to the property.\n- If a secret name is passed as an input, the secret name must match the existing secret name of the property\n  and the property will retain its previously encrypted value.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "asSecretName": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "asPlaintextValue": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}",
                            "children": [
                              {
                                "name": "asSecretName",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "Password",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "asPlaintextValue",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "MySecretPassword",
                                    "children": []
                                  }
                                ]
                              }
                            ]
                          },
                          {
                            "name": "username",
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
                          }
                        ]
                      }
                    ]
                  }
                ]
              },
              {
                "name": "smb",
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
                    "name": "proxy",
                    "description": "Egress proxy to pass all traffic through.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "{\"protocol\":\"HTTP\"}",
                    "children": [
                      {
                        "name": "hostname",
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
                        "name": "port",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "integerType",
                          "integerType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "protocol",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "HTTP",
                              "SOCKS"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "HTTP",
                        "children": []
                      }
                    ]
                  },
                  {
                    "name": "hostname",
                    "description": "Any identifier that can resolve to a server hosting an SMB share. This includes IP addresses, local \nnetwork names (e.g. FS-SERVER-01) or FQDNs. Should not include any protocol information like https://, smb://, etc\n",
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
                    "name": "port",
                    "description": "445 by default",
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
                    "name": "auth",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "usernamePassword": {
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
                        "name": "usernamePassword",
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
                            "name": "password",
                            "description": "When reading an encrypted property, the secret name representing the encrypted value will be returned.\nWhen writing to an encrypted property:\n- If a plaintext value is passed as an input, the plaintext value will be encrypted and saved to the property.\n- If a secret name is passed as an input, the secret name must match the existing secret name of the property\n  and the property will retain its previously encrypted value.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "asSecretName": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "asPlaintextValue": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}",
                            "children": [
                              {
                                "name": "asSecretName",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "Password",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "asPlaintextValue",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "MySecretPassword",
                                    "children": []
                                  }
                                ]
                              }
                            ]
                          },
                          {
                            "name": "domain",
                            "description": "Optionally specify a Windows domain to use when authenticating. Normal DNS domain restrictions apply\nbut the top-level domain might be something non-standard like .local. Defaults to WORKGROUP\n",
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
                            "name": "username",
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
                          }
                        ]
                      }
                    ]
                  },
                  {
                    "name": "share",
                    "description": "Must be a valid SMB share name.\nhttps://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-fscc/dc9978d7-6299-4c5a-a22d-a039cdc716ea\n",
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
                    "name": "baseDirectory",
                    "description": "All reads and writes in this source will happen in this subdirectory",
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
                    "name": "requireMessageSigning",
                    "description": "If true, the client will request that the server sign all messages. If the server does not support \nmessage signing, the connection will fail. Defaults to true.",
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
                ]
              },
              {
                "name": "jdbc",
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
                    "name": "credentials",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "{\"password\":{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}}",
                    "children": [
                      {
                        "name": "username",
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
                        "name": "password",
                        "description": "When reading an encrypted property, the secret name representing the encrypted value will be returned.\nWhen writing to an encrypted property:\n- If a plaintext value is passed as an input, the plaintext value will be encrypted and saved to the property.\n- If a secret name is passed as an input, the secret name must match the existing secret name of the property\n  and the property will retain its previously encrypted value.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "asSecretName": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "asPlaintextValue": {
                                "type": "objectType",
                                "objectType": {}
                              }
                            }
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}",
                        "children": [
                          {
                            "name": "asSecretName",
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
                                "name": "value",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "stringType",
                                  "stringType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "Password",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "asPlaintextValue",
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
                                "name": "value",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "stringType",
                                  "stringType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "MySecretPassword",
                                "children": []
                              }
                            ]
                          }
                        ]
                      }
                    ]
                  },
                  {
                    "name": "driverClass",
                    "description": "The fully-qualified driver class name that is used to connect to the database.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "org.postgresql.Driver",
                    "children": []
                  },
                  {
                    "name": "jdbcProperties",
                    "description": "A map of [properties](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/util/Properties.html) passed \nto the JDBC driver to configure behavior. Refer to the documentation of your specific connection type for additional \navailable JDBC properties to add to your connection configuration.\nThis should only contain unencrypted properties, all values specified here are sent unencrypted to Foundry.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "mapType",
                      "mapType": {
                        "mapKeyAlias": "string",
                        "mapKeyType": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "mapValueAlias": "string",
                        "mapValueType": {
                          "type": "stringType",
                          "stringType": {}
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "{\"propertyName1\":\"propertyValue1\",\"propertyName2\":\"propertyValue2\"}",
                    "children": []
                  },
                  {
                    "name": "url",
                    "description": "The URL that the JDBC driver uses to connect to a database.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "jdbc:postgresql://localhost:5432/test",
                    "children": []
                  }
                ]
              }
            ]
          },
          {
            "name": "displayName",
            "description": "The display name of the Connection. The display name must not be blank.",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "Connection to my external system",
            "children": []
          },
          {
            "name": "worker",
            "description": "[The worker of a Connection](/docs/foundry/data-connection/core-concepts/#workers), which defines where\ncompute for capabilities are run.\n",
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "unknownWorker": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "foundryWorker": {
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
                "name": "unknownWorker",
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
              },
              {
                "name": "foundryWorker",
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
                    "name": "networkEgressPolicyRids",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "NetworkEgressPolicyRid",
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
                        "name": "NetworkEgressPolicyRid",
                        "description": "The Resource Identifier (RID) of a Network Egress Policy.\n",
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
      },
      "example": "{\"parentFolderRid\":\"ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791\",\"configuration\":{\"type\":\"jdbc\",\"url\":\"jdbc:postgresql://localhost:5432/test\",\"driverClass\":\"org.postgresql.Driver\"},\"displayName\":\"Connection to my external system\"}"
    },
    "response": {
      "body": {
        "name": "Connection",
        "description": "The created Connection",
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"parentFolderRid\":\"ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791\",\"configuration\":{\"type\":\"jdbc\",\"url\":\"jdbc:postgresql://localhost:5432/test\",\"driverClass\":\"org.postgresql.Driver\"},\"displayName\":\"Connection to my external system\",\"exportSettings\":{\"exportsEnabled\":true,\"exportEnabledWithoutMarkingsValidation\":false},\"rid\":\"ri.magritte..source.c078b71b-92f9-41b6-b0df-3760f411120b\"}",
        "children": [
          {
            "name": "rid",
            "description": "The Resource Identifier (RID) of a Connection (also known as a source).\n",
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
            "example": "ri.magritte..source.c078b71b-92f9-41b6-b0df-3760f411120b",
            "children": []
          },
          {
            "name": "parentFolderRid",
            "description": "The unique resource identifier (RID) of a Folder.",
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
            "example": "ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791",
            "children": []
          },
          {
            "name": "displayName",
            "description": "The display name of the Connection. The display name must not be blank.",
            "generalDescription": null,
            "type": {
              "type": "stringType",
              "stringType": {}
            },
            "required": true,
            "format": null,
            "example": "Connection to my external system",
            "children": []
          },
          {
            "name": "exportSettings",
            "description": "The [export settings of a Connection](/docs/foundry/data-connection/export-overview/#enable-exports-for-source).\n",
            "generalDescription": null,
            "type": {
              "type": "objectType",
              "objectType": {}
            },
            "required": true,
            "format": null,
            "example": "{\"exportsEnabled\":true,\"exportEnabledWithoutMarkingsValidation\":false}",
            "children": [
              {
                "name": "exportsEnabled",
                "description": "Allow exporting datasets from Foundry to this Connection.\n",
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
                "name": "exportEnabledWithoutMarkingsValidation",
                "description": "In certain interactive workflows the Connection can be used in, it is not currently possible to validate the \nsecurity markings of the data being exported. \nBy enabling exports without markings validation, you acknowledge that you are responsible for ensuring \nthat the data being exported is compliant with your organization's policies.\n",
                "generalDescription": null,
                "type": {
                  "type": "booleanType",
                  "booleanType": {}
                },
                "required": true,
                "format": null,
                "example": "false",
                "children": []
              }
            ]
          },
          {
            "name": "worker",
            "description": "[The worker of a Connection](/docs/foundry/data-connection/core-concepts/#workers), which defines where\ncompute for capabilities are run.\n",
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "unknownWorker": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "foundryWorker": {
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
                "name": "unknownWorker",
                "description": "A ConnectionWorker that is not supported in the Platform APIs. This can happen because either the \nConnectionWorker configuration is malformed, or because the ConnectionWorker is a legacy one.\nThe ConnectionWorker should be updated to use the [Foundry worker](/docs/foundry/data-connection/core-concepts/#foundry-worker) \nwith either direct egress policies or agent proxy egress policies.\n",
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": false,
                "format": null,
                "example": null,
                "children": []
              },
              {
                "name": "foundryWorker",
                "description": "The [Foundry worker](/docs/foundry/data-connection/core-concepts/#foundry-worker) is used to run capabilities \nin Foundry.\nThis is the preferred method for connections, as these connections benefit from Foundry's containerized \nand scalable job execution, improved stability and do not incur the maintenance overhead associated with agents.\n",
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
                    "name": "networkEgressPolicyRids",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "NetworkEgressPolicyRid",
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
                        "name": "NetworkEgressPolicyRid",
                        "description": "The Resource Identifier (RID) of a Network Egress Policy.\n",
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
          {
            "name": "configuration",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "unionType",
              "unionType": {
                "subTypes": {
                  "s3": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "rest": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "snowflake": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "databricks": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "smb": {
                    "type": "objectType",
                    "objectType": {}
                  },
                  "jdbc": {
                    "type": "objectType",
                    "objectType": {}
                  }
                }
              }
            },
            "required": true,
            "format": null,
            "example": "{\"type\":\"jdbc\",\"url\":\"jdbc:postgresql://localhost:5432/test\",\"driverClass\":\"org.postgresql.Driver\"}",
            "children": [
              {
                "name": "s3",
                "description": "The configuration needed to connect to an [AWS S3 external system (or any other S3-like external systems that\nimplement the s3a protocol)](/docs/foundry/available-connectors/amazon-s3/#amazon-s3).\n",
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
                    "name": "bucketUrl",
                    "description": "The URL of the S3 bucket. The URL should contain a trailing slash.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "s3://my-test-bucket/",
                    "children": []
                  },
                  {
                    "name": "s3Endpoint",
                    "description": "The endpoint of the S3 service. This is used to connect to a custom S3 service that is not AWS S3.\nIf not specified, defaults to the [AWS S3 endpoint](https://docs.aws.amazon.com/general/latest/gr/s3.html).\nWarning: Specifying a region and a custom endpoint containing a region can lead to unexpected behavior.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "https://my-custom-s3-endpoint.com",
                    "children": []
                  },
                  {
                    "name": "region",
                    "description": "The region representing the location of the S3 bucket.\nWarning: Specifying a region and a custom endpoint containing a region can lead to unexpected behavior.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "us-west-1",
                    "children": []
                  },
                  {
                    "name": "authenticationMode",
                    "description": "The authentication mode to use to connect to the S3 external system. No authentication mode is required\nto connect to publicly accessible AWS S3 buckets.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "awsAccessKey": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "cloudIdentity": {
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
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "awsAccessKey",
                        "description": "[Access keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html) are long-term \ncredentials for an IAM user or the AWS account root user.\nAccess keys consist of two parts: an access key ID (for example, AKIAIOSFODNN7EXAMPLE) and a secret access \nkey (for example, wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY). You must use both the access key ID and \nsecret access key together to authenticate your requests.\n",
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
                            "name": "accessKeyId",
                            "description": null,
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "AKIAIOSFODNN7EXAMPLE",
                            "children": []
                          },
                          {
                            "name": "secretAccessKey",
                            "description": "When reading an encrypted property, the secret name representing the encrypted value will be returned.\nWhen writing to an encrypted property:\n- If a plaintext value is passed as an input, the plaintext value will be encrypted and saved to the property.\n- If a secret name is passed as an input, the secret name must match the existing secret name of the property\n  and the property will retain its previously encrypted value.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "asSecretName": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "asPlaintextValue": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}",
                            "children": [
                              {
                                "name": "asSecretName",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "Password",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "asPlaintextValue",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "MySecretPassword",
                                    "children": []
                                  }
                                ]
                              }
                            ]
                          }
                        ]
                      },
                      {
                        "name": "cloudIdentity",
                        "description": "[Cloud identities](/docs/foundry/administration/configure-cloud-identities/) allow you to authenticate to \ncloud provider resources without the use of static credentials.\n",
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
                            "name": "cloudIdentityRid",
                            "description": "The Resource Identifier (RID) of a Cloud Identity.\n",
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
                            "example": "ri.resource-policy-manager.global.cloud-identity.9dfdc25e-c506-4757-96d5-d22be70d596d",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "oidc",
                        "description": "[OpenID Connect (OIDC)](/docs/foundry/data-connection/oidc/) is an open authentication protocol that allows \nyou to authenticate to external system resources without the use of static credentials.\n",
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
                            "name": "audience",
                            "description": "The configured audience that identifies the external system.",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "sts.amazonaws.com",
                            "children": []
                          },
                          {
                            "name": "issuerUrl",
                            "description": "The URL that identifies Foundry as an OIDC identity provider.",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "https://pltroidcpublicexample.blob.store.com/foundry",
                            "children": []
                          },
                          {
                            "name": "subject",
                            "description": "The RID of the Connection that is connecting to the external system.",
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
                            "example": "ri.magritte..source.c078b71b-92f9-41b6-b0df-3760f411120b",
                            "children": []
                          }
                        ]
                      }
                    ]
                  },
                  {
                    "name": "s3EndpointSigningRegion",
                    "description": "The region used when constructing the S3 client using a custom endpoint.\nThis is often not required and would only be needed if you are using the S3 connector with an S3-compliant third-party API,\nand are also setting a custom endpoint that requires a non-default region.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "us-west-1",
                    "children": []
                  },
                  {
                    "name": "clientKmsConfiguration",
                    "description": "The client-side KMS key to use for encryption and decryption of data in the S3 bucket.\nIf not specified, the default KMS key for the bucket is used.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "{\"kmsRegion\":\"us-west-1\",\"kmsKey\":\"arn:aws:kms:us-west-1:123456789012:key/1234abcd-12ab-34cd-56ef-1234567890ab\"}",
                    "children": [
                      {
                        "name": "kmsKey",
                        "description": "The client-side KMS key to use for encryption and decryption of data in the S3 bucket.\nIf not specified, the default KMS key for the bucket is used.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "arn:aws:kms:us-west-1:123456789012:key/1234abcd-12ab-34cd-56ef-1234567890ab",
                        "children": []
                      },
                      {
                        "name": "kmsRegion",
                        "description": "The region of the client-side KMS key to use for encryption and decryption of data in the S3 bucket.\nIf not specified, the default KMS key region for the bucket is used.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "us-west-1",
                        "children": []
                      }
                    ]
                  },
                  {
                    "name": "stsRoleConfiguration",
                    "description": "The configuration needed to assume a role to connect to the S3 external system.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "{\"stsEndpoint\":\"https://sts.us-west-1.amazonaws.com\",\"roleArn\":\"arn:aws:iam::123456789012:role/my-role\",\"roleSessionDuration\":{\"unit\":\"SECONDS\",\"value\":30}}",
                    "children": [
                      {
                        "name": "roleArn",
                        "description": "The Amazon Resource Name (ARN) of the role to assume.\nFor more information, see the official [AWS documentation](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#principal-arn-format).\n",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "arn:aws:iam::123456789012:role/my-role",
                        "children": []
                      },
                      {
                        "name": "roleSessionName",
                        "description": "An identifier for the assumed role session.\nThe value can be any string that you assume will be unique within the AWS account.\nFor more information, see the official [AWS documentation](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html#API_AssumeRole_RequestParameters).\n",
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
                        "name": "roleSessionDuration",
                        "description": "The duration of the role session.\nThe value specified can range from 900 seconds (15 minutes) up to the maximum session duration set for the role.\nThe maximum session duration setting can have a value from 1 hour to 12 hours. For more details see the official [AWS documentation](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html#API_AssumeRole_RequestParameters).\n",
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"unit\":\"SECONDS\",\"value\":30}",
                        "children": [
                          {
                            "name": "value",
                            "description": "The duration value.",
                            "generalDescription": null,
                            "type": {
                              "type": "integerType",
                              "integerType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "30",
                            "children": []
                          },
                          {
                            "name": "unit",
                            "description": "The unit of duration.",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "MILLISECONDS",
                                  "SECONDS",
                                  "MINUTES",
                                  "HOURS",
                                  "DAYS",
                                  "WEEKS",
                                  "MONTHS",
                                  "YEARS"
                                ]
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "SECONDS",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "externalId",
                        "description": "A unique identifier that is used by third parties when assuming roles in their customers' accounts.\nFor more information, see the official [AWS documentation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-user_externalid.html).\n",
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
                        "name": "stsEndpoint",
                        "description": "By default, the AWS Security Token Service (AWS STS) is available as a global service, and all AWS STS requests go to a single endpoint at https://sts.amazonaws.com.\nAWS recommends using Regional AWS STS endpoints instead of the global endpoint to reduce latency, build in redundancy, and increase session token validity.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "https://sts.us-west-1.amazonaws.com",
                        "children": []
                      }
                    ]
                  },
                  {
                    "name": "proxyConfiguration",
                    "description": "The configuration needed to connect to the S3 external system through a proxy.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "{\"protocol\":\"HTTP\",\"credentials\":{\"password\":{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}}}",
                    "children": [
                      {
                        "name": "host",
                        "description": "Domain name, IPv4, or IPv6 address. \n`protocol` and `port` must be specified separately.\n",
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
                        "name": "port",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "integerType",
                          "integerType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "nonProxyHosts",
                        "description": "A list of hosts that can bypass the proxy, such as those used for STS Role. You can also use \"*\" wildcards.",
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
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "protocol",
                        "description": "If defined, must be \"HTTP\" or \"HTTPS\". Defaults to \"HTTPS\".\n",
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "HTTP",
                              "HTTPS"
                            ]
                          }
                        },
                        "required": false,
                        "format": null,
                        "example": "HTTP",
                        "children": []
                      },
                      {
                        "name": "credentials",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "objectType",
                          "objectType": {}
                        },
                        "required": false,
                        "format": null,
                        "example": "{\"password\":{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}}",
                        "children": [
                          {
                            "name": "username",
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
                            "name": "password",
                            "description": "When reading an encrypted property, the secret name representing the encrypted value will be returned.\nWhen writing to an encrypted property:\n- If a plaintext value is passed as an input, the plaintext value will be encrypted and saved to the property.\n- If a secret name is passed as an input, the secret name must match the existing secret name of the property\n  and the property will retain its previously encrypted value.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "asSecretName": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "asPlaintextValue": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}",
                            "children": [
                              {
                                "name": "asSecretName",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "Password",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "asPlaintextValue",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "MySecretPassword",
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
                    "name": "maxConnections",
                    "description": "The maximum number of HTTP connections to the S3 service per sync.\nIf not specified, defaults to 50 as defined by the [AWS SDK default](https://docs.aws.amazon.com/AWSJavaSDK/latest/javadoc/com/amazonaws/ClientConfiguration.html#DEFAULT_MAX_CONNECTIONS).\n",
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
                    "name": "connectionTimeoutMillis",
                    "description": "The amount of time (in milliseconds) to wait when initially establishing a connection before giving up and timing out.\nIf not specified, defaults to 10000 as defined by the [AWS SDK default](https://docs.aws.amazon.com/AWSJavaSDK/latest/javadoc/com/amazonaws/ClientConfiguration.html#DEFAULT_CONNECTION_TIMEOUT).\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": {
                      "type": "longFormat",
                      "longFormat": {}
                    },
                    "example": "",
                    "children": []
                  },
                  {
                    "name": "socketTimeoutMillis",
                    "description": "The amount of time (in milliseconds) to wait for data to be transferred over an established, open connection.\nIf not specified, defaults to 50000 as defined by the [AWS SDK default](https://docs.aws.amazon.com/AWSJavaSDK/latest/javadoc/com/amazonaws/ClientConfiguration.html#DEFAULT_SOCKET_TIMEOUT).\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": {
                      "type": "longFormat",
                      "longFormat": {}
                    },
                    "example": "",
                    "children": []
                  },
                  {
                    "name": "maxErrorRetry",
                    "description": "The maximum number of retry attempts for failed requests to the S3 service.\nIf not specified, defaults to 3 as defined by the [AWS SDK default](https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/retry-strategy.html#retry-strategies).\n",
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
                    "name": "matchSubfolderExactly",
                    "description": "If true, only files in the subfolder specified in the bucket URL will be synced.\nIf false, all files in the bucket will be synced.\nIf not specified, defaults to false.\n",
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
                    "name": "enableRequesterPays",
                    "description": "Defaults to false, unless set and overwritten.\nIf true, includes the [requester pays header](https://docs.aws.amazon.com/AmazonS3/latest/userguide/RequesterPaysBuckets.html)\nin requests, allowing reads from requester pays buckets.\n",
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
                ]
              },
              {
                "name": "rest",
                "description": "The configuration needed to connect to a [REST external system](/docs/foundry/available-connectors/rest-apis).",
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
                    "name": "domains",
                    "description": "The domains that the connection is allowed to access.\nAt least one domain must be specified.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "Domain",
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
                        "name": "Domain",
                        "description": "The domain that the connection is allowed to access.",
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
                            "name": "scheme",
                            "description": "The scheme of the domain that the connection is allowed to access.\nIf not specified, defaults to HTTPS.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "enumType",
                              "enumType": {
                                "items": [
                                  "HTTP",
                                  "HTTPS"
                                ]
                              }
                            },
                            "required": false,
                            "format": null,
                            "example": "HTTP",
                            "children": []
                          },
                          {
                            "name": "host",
                            "description": "The domain name, IPv4, or IPv6 address.",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "my-rest-api.com",
                            "children": []
                          },
                          {
                            "name": "port",
                            "description": "The port number of the domain that the connection is allowed to access.",
                            "generalDescription": null,
                            "type": {
                              "type": "integerType",
                              "integerType": {}
                            },
                            "required": false,
                            "format": null,
                            "example": "443",
                            "children": []
                          },
                          {
                            "name": "auth",
                            "description": "The URI scheme must be HTTPS if using any authentication.\nIf not specified, no authentication is required.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "bearerToken": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "apiKey": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "basic": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "oauth2": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": false,
                            "format": null,
                            "example": "",
                            "children": [
                              {
                                "name": "bearerToken",
                                "description": "The bearer token used to authenticate to the external system.",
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
                                    "name": "bearerToken",
                                    "description": "When reading an encrypted property, the secret name representing the encrypted value will be returned.\nWhen writing to an encrypted property:\n- If a plaintext value is passed as an input, the plaintext value will be encrypted and saved to the property.\n- If a secret name is passed as an input, the secret name must match the existing secret name of the property\n  and the property will retain its previously encrypted value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "asSecretName": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "asPlaintextValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          }
                                        }
                                      }
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}",
                                    "children": [
                                      {
                                        "name": "asSecretName",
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
                                            "name": "value",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "stringType",
                                              "stringType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "Password",
                                            "children": []
                                          }
                                        ]
                                      },
                                      {
                                        "name": "asPlaintextValue",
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
                                            "name": "value",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "stringType",
                                              "stringType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "MySecretPassword",
                                            "children": []
                                          }
                                        ]
                                      }
                                    ]
                                  }
                                ]
                              },
                              {
                                "name": "apiKey",
                                "description": "The API key used to authenticate to the external system.\nThis can be configured as a header or query parameter.\n",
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
                                    "name": "location",
                                    "description": "The location of the API key in the request.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "header": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "queryParameter": {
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
                                        "name": "header",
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
                                            "name": "headerName",
                                            "description": "The name of the header that the API key is passed in.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "stringType",
                                              "stringType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "X-API-KEY",
                                            "children": []
                                          }
                                        ]
                                      },
                                      {
                                        "name": "queryParameter",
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
                                            "name": "queryParameterName",
                                            "description": "The name of the query parameter that the API key is passed in.",
                                            "generalDescription": null,
                                            "type": {
                                              "type": "stringType",
                                              "stringType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "api_key",
                                            "children": []
                                          }
                                        ]
                                      }
                                    ]
                                  },
                                  {
                                    "name": "apiKey",
                                    "description": "The value of the API key.",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "asSecretName": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "asPlaintextValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          }
                                        }
                                      }
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}",
                                    "children": [
                                      {
                                        "name": "asSecretName",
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
                                            "name": "value",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "stringType",
                                              "stringType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "Password",
                                            "children": []
                                          }
                                        ]
                                      },
                                      {
                                        "name": "asPlaintextValue",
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
                                            "name": "value",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "stringType",
                                              "stringType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "MySecretPassword",
                                            "children": []
                                          }
                                        ]
                                      }
                                    ]
                                  }
                                ]
                              },
                              {
                                "name": "basic",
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
                                    "name": "username",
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
                                    "name": "password",
                                    "description": "When reading an encrypted property, the secret name representing the encrypted value will be returned.\nWhen writing to an encrypted property:\n- If a plaintext value is passed as an input, the plaintext value will be encrypted and saved to the property.\n- If a secret name is passed as an input, the secret name must match the existing secret name of the property\n  and the property will retain its previously encrypted value.\n",
                                    "generalDescription": null,
                                    "type": {
                                      "type": "unionType",
                                      "unionType": {
                                        "subTypes": {
                                          "asSecretName": {
                                            "type": "objectType",
                                            "objectType": {}
                                          },
                                          "asPlaintextValue": {
                                            "type": "objectType",
                                            "objectType": {}
                                          }
                                        }
                                      }
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}",
                                    "children": [
                                      {
                                        "name": "asSecretName",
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
                                            "name": "value",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "stringType",
                                              "stringType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "Password",
                                            "children": []
                                          }
                                        ]
                                      },
                                      {
                                        "name": "asPlaintextValue",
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
                                            "name": "value",
                                            "description": null,
                                            "generalDescription": null,
                                            "type": {
                                              "type": "stringType",
                                              "stringType": {}
                                            },
                                            "required": true,
                                            "format": null,
                                            "example": "MySecretPassword",
                                            "children": []
                                          }
                                        ]
                                      }
                                    ]
                                  }
                                ]
                              },
                              {
                                "name": "oauth2",
                                "description": "In order to use OAuth2 you must have an Outbound application configured in the [Foundry Control Panel Organization settings](/docs/foundry/administration/configure-outbound-applications#create-an-outbound-application).\nThe RID of the Outbound application must be configured in the RestConnectionConfiguration in the `oauth2ClientRid` field.\n",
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
                  },
                  {
                    "name": "additionalSecrets",
                    "description": "Additional secrets that can be referenced in code and webhook configurations.\nIf not provided, no additional secrets will be created.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "asSecretsWithPlaintextValues": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "asSecretsNames": {
                            "type": "objectType",
                            "objectType": {}
                          }
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "",
                    "children": [
                      {
                        "name": "asSecretsWithPlaintextValues",
                        "description": "A map representing secret name to plaintext secret value pairs.\nThis should be used when creating or updating additional secrets for a REST connection.\n",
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
                            "name": "secrets",
                            "description": "The additional secrets that can be referenced in code and webhook configurations.",
                            "generalDescription": null,
                            "type": {
                              "type": "mapType",
                              "mapType": {
                                "mapKeyAlias": "SecretName",
                                "mapKeyType": {
                                  "type": "stringType",
                                  "stringType": {}
                                },
                                "mapValueAlias": "PlaintextValue",
                                "mapValueType": {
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
                                "name": "SecretName",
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
                                "name": "PlaintextValue",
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
                      },
                      {
                        "name": "asSecretsNames",
                        "description": "A list of secret names that can be referenced in code and webhook configurations.\nThis will be provided to the client when fetching the RestConnectionConfiguration.\n",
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
                            "name": "secretNames",
                            "description": "The names of the additional secrets that can be referenced in code and webhook configurations.",
                            "generalDescription": null,
                            "type": {
                              "type": "listType",
                              "listType": {
                                "listItemAlias": "SecretName",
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
                                "name": "SecretName",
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
                  {
                    "name": "oauth2ClientRid",
                    "description": "The RID of the [Outbound application](/docs/foundry/administration/configure-outbound-applications) that is used to authenticate to the external system via OAuth2.\nCurrently, a connection may use only one outbound application for OAuth 2.0 authentication.\nSelecting a different outbound application will update the configuration for all domains with OAuth 2.0 as the selected authorization.\n",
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
                  }
                ]
              },
              {
                "name": "snowflake",
                "description": "The configuration needed to connect to a Snowflake database.\n",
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
                    "name": "accountIdentifier",
                    "description": "An [account identifier](https://docs.snowflake.com/en/user-guide/admin-account-identifier) uniquely \nidentifies a Snowflake account within your organization, as well as throughout the global network of \nSnowflake-supported cloud platforms and cloud regions.\n\nThe URL for an account uses the following format: <account_identifier>.snowflakecomputing.com.\nAn example URL is https://acme-test_aws_us_east_2.snowflakecomputing.com.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "acme-test_aws_us_east_2",
                    "children": []
                  },
                  {
                    "name": "database",
                    "description": "Specifies the default database to use once connected. If unspecified, defaults to the empty string.\nThe specified database should be an existing database for which the specified default role has privileges.\n\nSee https://docs.snowflake.com/developer-guide/jdbc/jdbc-parameters#db\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "mydatabase",
                    "children": []
                  },
                  {
                    "name": "role",
                    "description": "Specifies the default access control role to use in the Snowflake session initiated by the driver. \nIf unspecified, no role will be used when the session is initiated by the driver.\n\nThe specified role should be an existing role that has already been assigned to the specified user for \nthe driver. If the specified role has not already been assigned to the user, the role is not used when \nthe session is initiated by the driver.\n\nSee https://docs.snowflake.com/developer-guide/jdbc/jdbc-parameters#role\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "myrole",
                    "children": []
                  },
                  {
                    "name": "schema",
                    "description": "Specifies the default schema to use for the specified database once connected. If unspecified, \ndefaults to the empty string.\nThe specified schema should be an existing schema for which the specified default role has privileges.\n\nSee https://docs.snowflake.com/developer-guide/jdbc/jdbc-parameters#schema\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "myschema",
                    "children": []
                  },
                  {
                    "name": "warehouse",
                    "description": "Specifies the virtual warehouse to use once connected. If unspecified, defaults to the empty string. \nThe specified warehouse should be an existing warehouse for which the specified default role has privileges.\n\nSee https://docs.snowflake.com/developer-guide/jdbc/jdbc-parameters#warehouse\n",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "mywarehouse",
                    "children": []
                  },
                  {
                    "name": "authenticationMode",
                    "description": "The authentication mode to use to connect to the Snowflake database.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "externalOauth": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "keyPair": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "basic": {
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
                        "name": "externalOauth",
                        "description": "Use an External OAuth security integration to connect and authenticate to Snowflake.\n\nSee https://docs.snowflake.com/en/user-guide/oauth-ext-custom\n",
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
                            "name": "audience",
                            "description": "Identifies the recipients that the access token is intended for as a string URI.",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "https://example.east-us-1.azure.snowflakecomputing.com",
                            "children": []
                          },
                          {
                            "name": "issuerUrl",
                            "description": "Identifies the principal that issued the access token as a string URI.",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "https://pltroidcpublicexample.blob.store.com/foundry",
                            "children": []
                          },
                          {
                            "name": "subject",
                            "description": "The RID of the Connection that is connecting to the external system.",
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
                            "example": "ri.magritte..source.c078b71b-92f9-41b6-b0df-3760f411120b",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "keyPair",
                        "description": "Use a key-pair to connect and authenticate to Snowflake.\n\nSee https://docs.snowflake.com/en/user-guide/key-pair-auth\n",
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
                            "name": "user",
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
                            "name": "privateKey",
                            "description": "When reading an encrypted property, the secret name representing the encrypted value will be returned.\nWhen writing to an encrypted property:\n- If a plaintext value is passed as an input, the plaintext value will be encrypted and saved to the property.\n- If a secret name is passed as an input, the secret name must match the existing secret name of the property\n  and the property will retain its previously encrypted value.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "asSecretName": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "asPlaintextValue": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}",
                            "children": [
                              {
                                "name": "asSecretName",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "Password",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "asPlaintextValue",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "MySecretPassword",
                                    "children": []
                                  }
                                ]
                              }
                            ]
                          }
                        ]
                      },
                      {
                        "name": "basic",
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
                            "name": "username",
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
                            "name": "password",
                            "description": "When reading an encrypted property, the secret name representing the encrypted value will be returned.\nWhen writing to an encrypted property:\n- If a plaintext value is passed as an input, the plaintext value will be encrypted and saved to the property.\n- If a secret name is passed as an input, the secret name must match the existing secret name of the property\n  and the property will retain its previously encrypted value.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "asSecretName": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "asPlaintextValue": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}",
                            "children": [
                              {
                                "name": "asSecretName",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "Password",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "asPlaintextValue",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "MySecretPassword",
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
                    "name": "jdbcProperties",
                    "description": "A map of [properties](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/util/Properties.html) passed \nto the JDBC driver to configure behavior. Refer to the documentation of your specific connection type for additional \navailable JDBC properties to add to your connection configuration.\nThis should only contain unencrypted properties, all values specified here are sent unencrypted to Foundry.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "mapType",
                      "mapType": {
                        "mapKeyAlias": "string",
                        "mapKeyType": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "mapValueAlias": "string",
                        "mapValueType": {
                          "type": "stringType",
                          "stringType": {}
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "{\"propertyName1\":\"propertyValue1\",\"propertyName2\":\"propertyValue2\"}",
                    "children": []
                  }
                ]
              },
              {
                "name": "databricks",
                "description": "The configuration needed to connect to a [Databricks external system](/docs/foundry/available-connectors/databricks).\nRefer to the [official Databricks documentation](https://docs.databricks.com/aws/en/integrations/compute-details) \nfor more information on how to obtain connection details for your system.\n",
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
                    "name": "hostName",
                    "description": "The hostname of the Databricks workspace.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "west-us-2.azuredatabricks.net",
                    "children": []
                  },
                  {
                    "name": "httpPath",
                    "description": "The Databricks compute resource’s HTTP Path value.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "/sql/1.0/warehouses/1234",
                    "children": []
                  },
                  {
                    "name": "authentication",
                    "description": "The method of authentication to use.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "workflowIdentityFederation": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "oauthM2M": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "personalAccessToken": {
                            "type": "objectType",
                            "objectType": {}
                          },
                          "basic": {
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
                        "name": "workflowIdentityFederation",
                        "description": "Authenticate as a service principal using workload identity federation. This is the recommended way to connect to Databricks. \nWorkload identity federation allows workloads running in Foundry to access Databricks APIs without the need for Databricks secrets. \nRefer to our [OIDC documentation](/docs/foundry/data-connection/oidc) for an overview of how OpenID Connect is supported in Foundry.\nA service principal federation policy must exist in Databricks to allow Foundry to act as an identity provider. \nRefer to the [official documentation](https://docs.databricks.com/aws/en/dev-tools/auth/oauth-federation) for guidance.\n",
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
                            "name": "servicePrincipalApplicationId",
                            "description": "The ID of the Databricks [service principal](https://docs.databricks.com/aws/en/admin/users-groups/service-principals). \nIf provided, a federated JWT token is exchanged using a\nservice principal federation policy. If not provided, a federated JWT token is exchanged using an account\nfederation policy.\n",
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
                            "name": "issuerUrl",
                            "description": "Identifies the principal that issued the access token as a string URI.",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "https://pltroidcpublicexample.s3.us-east-1.amazonaws.com/foundry",
                            "children": []
                          },
                          {
                            "name": "audience",
                            "description": "Identifies the recipients that the access token is intended for as a string URI. \nThis should be the primary host name where the Connection lives.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "stringType",
                              "stringType": {}
                            },
                            "required": true,
                            "format": null,
                            "example": "https://example.palantirfoundry.com",
                            "children": []
                          },
                          {
                            "name": "subject",
                            "description": "The RID of the Connection that is connecting to the external system.",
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
                            "example": "ri.magritte..source.c078b71b-92f9-41b6-b0df-3760f411120b",
                            "children": []
                          }
                        ]
                      },
                      {
                        "name": "oauthM2M",
                        "description": "Authenticate as a service principal using OAuth. Create a service principal in Databricks and generate an OAuth secret to obtain a client ID and secret.\nRead the [official Databricks documentation](https://docs.databricks.com/aws/en/dev-tools/auth/oauth-m2m) for more information about OAuth machine-to-machine \nauthentication.\n",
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
                            "name": "clientID",
                            "description": "The client ID for the service principal.",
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
                            "name": "clientSecret",
                            "description": "The value of the client secret.",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "asSecretName": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "asPlaintextValue": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}",
                            "children": [
                              {
                                "name": "asSecretName",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "Password",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "asPlaintextValue",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "MySecretPassword",
                                    "children": []
                                  }
                                ]
                              }
                            ]
                          }
                        ]
                      },
                      {
                        "name": "personalAccessToken",
                        "description": "Authenticate as a user or service principal using a personal access token.\nRead the [official Databricks documentation](https://docs.databricks.com/aws/en/dev-tools/auth/pat) for information on generating a personal access token.\n",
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
                            "name": "personalAccessToken",
                            "description": "When reading an encrypted property, the secret name representing the encrypted value will be returned.\nWhen writing to an encrypted property:\n- If a plaintext value is passed as an input, the plaintext value will be encrypted and saved to the property.\n- If a secret name is passed as an input, the secret name must match the existing secret name of the property\n  and the property will retain its previously encrypted value.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "asSecretName": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "asPlaintextValue": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}",
                            "children": [
                              {
                                "name": "asSecretName",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "Password",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "asPlaintextValue",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "MySecretPassword",
                                    "children": []
                                  }
                                ]
                              }
                            ]
                          }
                        ]
                      },
                      {
                        "name": "basic",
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
                            "name": "username",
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
                            "name": "password",
                            "description": "When reading an encrypted property, the secret name representing the encrypted value will be returned.\nWhen writing to an encrypted property:\n- If a plaintext value is passed as an input, the plaintext value will be encrypted and saved to the property.\n- If a secret name is passed as an input, the secret name must match the existing secret name of the property\n  and the property will retain its previously encrypted value.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "asSecretName": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "asPlaintextValue": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}",
                            "children": [
                              {
                                "name": "asSecretName",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "Password",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "asPlaintextValue",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "MySecretPassword",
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
                    "name": "jdbcProperties",
                    "description": "A map of [properties](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/util/Properties.html) passed \nto the JDBC driver to configure behavior. Refer to the documentation of your specific connection type for additional \navailable JDBC properties to add to your connection configuration.\nThis should only contain unencrypted properties, all values specified here are sent unencrypted to Foundry.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "mapType",
                      "mapType": {
                        "mapKeyAlias": "string",
                        "mapKeyType": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "mapValueAlias": "string",
                        "mapValueType": {
                          "type": "stringType",
                          "stringType": {}
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "{\"propertyName1\":\"propertyValue1\",\"propertyName2\":\"propertyValue2\"}",
                    "children": []
                  }
                ]
              },
              {
                "name": "smb",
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
                    "name": "hostname",
                    "description": "Any identifier that can resolve to a server hosting an SMB share. This includes IP addresses, local \nnetwork names (e.g. FS-SERVER-01) or FQDNs. Should not include any protocol information like https://, smb://, etc\n",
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
                    "name": "port",
                    "description": "445 by default",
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
                    "name": "proxy",
                    "description": "Egress proxy to pass all traffic through.",
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "{\"protocol\":\"HTTP\"}",
                    "children": [
                      {
                        "name": "hostname",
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
                        "name": "port",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "integerType",
                          "integerType": {}
                        },
                        "required": true,
                        "format": null,
                        "example": "",
                        "children": []
                      },
                      {
                        "name": "protocol",
                        "description": null,
                        "generalDescription": null,
                        "type": {
                          "type": "enumType",
                          "enumType": {
                            "items": [
                              "HTTP",
                              "SOCKS"
                            ]
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "HTTP",
                        "children": []
                      }
                    ]
                  },
                  {
                    "name": "share",
                    "description": "Must be a valid SMB share name.\nhttps://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-fscc/dc9978d7-6299-4c5a-a22d-a039cdc716ea\n",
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
                    "name": "baseDirectory",
                    "description": "All reads and writes in this source will happen in this subdirectory",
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
                    "name": "auth",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "unionType",
                      "unionType": {
                        "subTypes": {
                          "usernamePassword": {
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
                        "name": "usernamePassword",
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
                            "name": "username",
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
                            "name": "password",
                            "description": "When reading an encrypted property, the secret name representing the encrypted value will be returned.\nWhen writing to an encrypted property:\n- If a plaintext value is passed as an input, the plaintext value will be encrypted and saved to the property.\n- If a secret name is passed as an input, the secret name must match the existing secret name of the property\n  and the property will retain its previously encrypted value.\n",
                            "generalDescription": null,
                            "type": {
                              "type": "unionType",
                              "unionType": {
                                "subTypes": {
                                  "asSecretName": {
                                    "type": "objectType",
                                    "objectType": {}
                                  },
                                  "asPlaintextValue": {
                                    "type": "objectType",
                                    "objectType": {}
                                  }
                                }
                              }
                            },
                            "required": true,
                            "format": null,
                            "example": "{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}",
                            "children": [
                              {
                                "name": "asSecretName",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "Password",
                                    "children": []
                                  }
                                ]
                              },
                              {
                                "name": "asPlaintextValue",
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
                                    "name": "value",
                                    "description": null,
                                    "generalDescription": null,
                                    "type": {
                                      "type": "stringType",
                                      "stringType": {}
                                    },
                                    "required": true,
                                    "format": null,
                                    "example": "MySecretPassword",
                                    "children": []
                                  }
                                ]
                              }
                            ]
                          },
                          {
                            "name": "domain",
                            "description": "Optionally specify a Windows domain to use when authenticating. Normal DNS domain restrictions apply\nbut the top-level domain might be something non-standard like .local. Defaults to WORKGROUP\n",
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
                      }
                    ]
                  },
                  {
                    "name": "requireMessageSigning",
                    "description": "If true, the client will request that the server sign all messages. If the server does not support \nmessage signing, the connection will fail. Defaults to true.",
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
                ]
              },
              {
                "name": "jdbc",
                "description": "The configuration needed to connect to an external system using the JDBC protocol.\n",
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
                    "name": "url",
                    "description": "The URL that the JDBC driver uses to connect to a database.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "jdbc:postgresql://localhost:5432/test",
                    "children": []
                  },
                  {
                    "name": "driverClass",
                    "description": "The fully-qualified driver class name that is used to connect to the database.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "org.postgresql.Driver",
                    "children": []
                  },
                  {
                    "name": "uploadedJdbcDrivers",
                    "description": "The list of uploaded JDBC driver names. \nTo upload drivers to a JDBC connection, use the uploadCustomJdbcDrivers endpoint\n",
                    "generalDescription": null,
                    "type": {
                      "type": "listType",
                      "listType": {
                        "listItemAlias": "JdbcDriverArtifactName",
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
                        "name": "JdbcDriverArtifactName",
                        "description": "The name of the uploaded JDBC artifact.\n",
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
                    "name": "jdbcProperties",
                    "description": "A map of [properties](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/util/Properties.html) passed \nto the JDBC driver to configure behavior. Refer to the documentation of your specific connection type for additional \navailable JDBC properties to add to your connection configuration.\nThis should only contain unencrypted properties, all values specified here are sent unencrypted to Foundry.\n",
                    "generalDescription": null,
                    "type": {
                      "type": "mapType",
                      "mapType": {
                        "mapKeyAlias": "string",
                        "mapKeyType": {
                          "type": "stringType",
                          "stringType": {}
                        },
                        "mapValueAlias": "string",
                        "mapValueType": {
                          "type": "stringType",
                          "stringType": {}
                        }
                      }
                    },
                    "required": false,
                    "format": null,
                    "example": "{\"propertyName1\":\"propertyValue1\",\"propertyName2\":\"propertyValue2\"}",
                    "children": []
                  },
                  {
                    "name": "credentials",
                    "description": null,
                    "generalDescription": null,
                    "type": {
                      "type": "objectType",
                      "objectType": {}
                    },
                    "required": false,
                    "format": null,
                    "example": "{\"password\":{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}}",
                    "children": [
                      {
                        "name": "username",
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
                        "name": "password",
                        "description": "When reading an encrypted property, the secret name representing the encrypted value will be returned.\nWhen writing to an encrypted property:\n- If a plaintext value is passed as an input, the plaintext value will be encrypted and saved to the property.\n- If a secret name is passed as an input, the secret name must match the existing secret name of the property\n  and the property will retain its previously encrypted value.\n",
                        "generalDescription": null,
                        "type": {
                          "type": "unionType",
                          "unionType": {
                            "subTypes": {
                              "asSecretName": {
                                "type": "objectType",
                                "objectType": {}
                              },
                              "asPlaintextValue": {
                                "type": "objectType",
                                "objectType": {}
                              }
                            }
                          }
                        },
                        "required": true,
                        "format": null,
                        "example": "{\"type\":\"asPlaintextValue\",\"value\":\"myPlaintextSecret\"}",
                        "children": [
                          {
                            "name": "asSecretName",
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
                                "name": "value",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "stringType",
                                  "stringType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "Password",
                                "children": []
                              }
                            ]
                          },
                          {
                            "name": "asPlaintextValue",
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
                                "name": "value",
                                "description": null,
                                "generalDescription": null,
                                "type": {
                                  "type": "stringType",
                                  "stringType": {}
                                },
                                "required": true,
                                "format": null,
                                "example": "MySecretPassword",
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
          }
        ]
      },
      "example": "{\"parentFolderRid\":\"ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791\",\"configuration\":{\"type\":\"jdbc\",\"url\":\"jdbc:postgresql://localhost:5432/test\",\"driverClass\":\"org.postgresql.Driver\"},\"displayName\":\"Connection to my external system\",\"exportSettings\":{\"exportsEnabled\":true,\"exportEnabledWithoutMarkingsValidation\":false},\"rid\":\"ri.magritte..source.c078b71b-92f9-41b6-b0df-3760f411120b\"}"
    },
    "errorResponses": [
      {
        "name": "ConnectionTypeNotSupported",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The specified connection is not yet supported in the Platform API.\n",
        "parameters": [
          "connectionType"
        ]
      },
      {
        "name": "PropertyCannotBeBlank",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The specified property cannot be blank.\n",
        "parameters": [
          "propertyName"
        ]
      },
      {
        "name": "ParentFolderNotFoundForConnection",
        "errorCode": "NOT_FOUND",
        "description": "The parent folder for the specified connection could not be found.\n",
        "parameters": [
          "connectionRid"
        ]
      },
      {
        "name": "UnknownWorkerCannotBeUsedForCreatingOrUpdatingConnections",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The UnknownWorker cannot be used for creating or updating connections. Please use the Foundry worker instead.\n",
        "parameters": []
      },
      {
        "name": "CreateConnectionPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not create the Connection.",
        "parameters": []
      },
      {
        "name": "FolderNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Folder could not be found.",
        "parameters": [
          "folderRid"
        ]
      },
      {
        "name": "ConnectionNotFound",
        "errorCode": "NOT_FOUND",
        "description": "The given Connection could not be found.",
        "parameters": [
          "connectionRid"
        ]
      }
    ]
  }
}
```
