---
title: "Update Export Settings For Connection"
source_url: "https://www.palantir.com/docs/foundry/api/v2/connectivity-v2-resources/connections/update-export-settings-for-connection/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Update Export Settings For Connection

`POST /api/v2/connectivity/connections/{connectionRid}/updateExportSettings`

Operation: `v2.updateExportSettingsForConnection`

Updates the [export settings on the Connection.](/docs/foundry/data-connection/export-overview/#enable-exports-for-source)
Only users with Information Security Officer role can modify the export settings.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-connection-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.updateExportSettingsForConnection",
    "path": "/api/v2/connectivity/connections/{connectionRid}/updateExportSettings",
    "operationType": {
      "type": "post",
      "post": {}
    },
    "description": "Updates the [export settings on the Connection.](/docs/foundry/data-connection/export-overview/#enable-exports-for-source)\nOnly users with Information Security Officer role can modify the export settings.\n\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:connectivity-connection-write`.\n",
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
        "name": "UpdateExportSettingsForConnectionRequest",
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
          }
        ]
      },
      "example": "{\"exportSettings\":{\"exportsEnabled\":true,\"exportEnabledWithoutMarkingsValidation\":false}}"
    },
    "response": null,
    "errorResponses": [
      {
        "name": "UpdateExportSettingsForConnectionPermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not updateExportSettings the Connection.",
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
