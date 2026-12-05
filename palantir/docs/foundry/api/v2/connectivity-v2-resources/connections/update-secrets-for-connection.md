---
title: "Update Secrets For Connection"
source_url: "https://www.palantir.com/docs/foundry/api/v2/connectivity-v2-resources/connections/update-secrets-for-connection/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Update Secrets For Connection

`POST /api/v2/connectivity/connections/{connectionRid}/updateSecrets`

Operation: `v2.updateSecretsForConnection`

Updates the secrets on the connection to the specified secret values.
Secrets that are currently configured on the connection but are omitted in the request will remain unchanged.

Secrets are transmitted over the network encrypted using TLS. Once the secrets reach Foundry's servers, 
they will be temporarily decrypted and remain in plaintext in memory to be processed as needed. 
They will stay in plaintext in memory until the garbage collection process cleans up the memory. 
The secrets are always stored encrypted on our servers.

By using this endpoint, you acknowledge and accept any potential risks associated with the temporary 
in-memory handling of secrets. If you do not want your secrets to be temporarily decrypted, you should 
use the Foundry UI instead.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-connection-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.updateSecretsForConnection",
    "path": "/api/v2/connectivity/connections/{connectionRid}/updateSecrets",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Updates the secrets on the connection to the specified secret values.\nSecrets that are currently configured on the connection but are omitted in the request will remain unchanged.\n\nSecrets are transmitted over the network encrypted using TLS. Once the secrets reach Foundry's servers, \nthey will be temporarily decrypted and remain in plaintext in memory to be processed as needed. \nThey will stay in plaintext in memory until the garbage collection process cleans up the memory. \nThe secrets are always stored encrypted on our servers.\n\nBy using this endpoint, you acknowledge and accept any potential risks associated with the temporary \nin-memory handling of secrets. If you do not want your secrets to be temporarily decrypted, you should \nuse the Foundry UI instead.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-connection-write`.\n",
    "scopes": [
      {
        "name": "api:connectivity-connection-write"
      }
    ],
    "pathParameters": [
      {
        "name": "connectionRid",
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
      }
    ],
    "queryParameters": [],
    "request": {
      "body": {
        "name": "UpdateSecretsForConnectionRequest",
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
            "name": "secrets",
            "description": "The secrets to be updated. The specified secret names must already be configured on the connection.\n",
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
      "example": "{\"secrets\":{\"Password\":\"MySecretPassword\"}}"
    },
    "response": null,
    "errorResponses": [
      {
        "name": "SecretNamesDoNotExist",
        "errorCode": "INVALID_ARGUMENT",
        "description": "The secret names provided do not exist on the connection.\n",
        "parameters": [
          "connectionRid",
          "secretNames"
        ]
      },
      {
        "name": "UpdateSecretsForConnectionPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not updateSecrets the Connection.",
        "parameters": [
          "connectionRid"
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
