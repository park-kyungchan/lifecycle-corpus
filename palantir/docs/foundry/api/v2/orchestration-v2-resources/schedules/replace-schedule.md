---
title: "Replace Schedule"
source_url: "https://www.palantir.com/docs/foundry/api/v2/orchestration-v2-resources/schedules/replace-schedule/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Replace Schedule

`PUT /api/v2/orchestration/schedules/{scheduleRid}`

Operation: `v2.replaceSchedule`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Replaces the Schedule with the specified rid.

:::callout{theme=warning title=Warning}
If the schedule is configured in user-scoped mode, outputs to build will be discovered based on resources
that the user has access to. If the user's permissions change later, this could change the outputs that
will be built or cause builds to fail. Consider using a project-scoped schedule instead.
:::


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:orchestration-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/orchestration-v2-resources/schedules/replace-schedule.json
