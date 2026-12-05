---
title: "List Runs Of Schedule"
source_url: "https://www.palantir.com/docs/foundry/api/v2/orchestration-v2-resources/schedules/list-runs-of-schedule/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Runs Of Schedule

`GET /api/v2/orchestration/schedules/{scheduleRid}/runs`

Operation: `v2.listRunsOfSchedule`

Get the most recent runs of a Schedule. If no page size is provided, a page size of 100 will be used.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:orchestration-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/orchestration-v2-resources/schedules/list-runs-of-schedule.json
