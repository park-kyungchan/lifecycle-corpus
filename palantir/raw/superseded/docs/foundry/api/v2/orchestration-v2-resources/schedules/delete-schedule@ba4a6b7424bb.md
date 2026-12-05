---
title: "Delete Schedule"
source_url: "https://www.palantir.com/docs/foundry/api/v2/orchestration-v2-resources/schedules/delete-schedule/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Delete Schedule

`DELETE /api/v2/orchestration/schedules/{scheduleRid}`

Operation: `v2.deleteSchedule`

Delete the Schedule with the specified rid.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:orchestration-write`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.deleteSchedule",
    "path": "/api/v2/orchestration/schedules/{scheduleRid}",
    "operationType": {
      "type": "delete",
      "delete": {}
    },
    "description": "Delete the Schedule with the specified rid.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:orchestration-write`.\n",
    "scopes": [
      {
        "name": "api:orchestration-write"
      }
    ],
    "pathParameters": [
      {
        "name": "scheduleRid",
        "description": "The RID of a Schedule.",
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
        "example": "ri.scheduler.main.schedule.5ad5c340-59f3-4a60-9fc6-161bb984f871",
        "children": []
      }
    ],
    "queryParameters": [],
    "request": null,
    "response": null,
    "errorResponses": [
      {
        "name": "DeleteSchedulePermissionDenied",
        "errorCode": "PERMISSION_DENIED",
        "description": "Could not delete the Schedule.",
        "parameters": [
          "scheduleRid"
        ]
      }
    ]
  }
}
```
