---
title: "Expected behaviour of a schedule with a trashed dataset"
source_url: "https://community.palantir.com/t/1039"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7f2b1130acea585e523cc2ea267db9a4c61fed6753c78ff4c694273bf7383020"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Expected behaviour of a schedule with a trashed dataset

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-15T09:21:01.128Z updated=2024-08-15T09:21:01.128Z -->

Hi!

I am aware that schedules now stop running if they contain a dataset which is trashed. Does this mean, that if a dataset is trashed at any point, there is a risk the schedule silently stops running with no failures / alerts?

If so: we should ideally have a monitoring view health check which allows me to check for a “Time Since Last Updated”, at the schedule level (rather than the individual dataset level).

Thanks for your help!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-15T10:57:46.366Z updated=2024-08-15T10:57:46.366Z -->

It’s correct that a schedule will fail to run if any of the datasets that it’s building or using as input is trashed. The failure will be visible in the history tab of the schedule metrics page [1].

These failures shouldn’t be silent given that you have a health check or monitor rule:

- If you have an existing **Schedule status** health check configured on the schedule, then this check should fire and alert the subscribed users [2].

- Similarly, if you have a **Consecutive schedule failures** monitor rule (with the configured failure threshold being 1), that rule is also expected to fire [3].

[1] [https://www.palantir.com/docs/foundry/building-pipelines/view-modify-schedules/#view-metrics](https://www.palantir.com/docs/foundry/building-pipelines/view-modify-schedules/#view-metrics)

[2] [https://www.palantir.com/docs/foundry/learning-data-dataeng-06/10/](https://www.palantir.com/docs/foundry/learning-data-dataeng-06/10/)

[3] [https://www.palantir.com/docs/foundry/maintaining-pipelines/monitoring-views-intro/#create-monitoring-rules](https://www.palantir.com/docs/foundry/maintaining-pipelines/monitoring-views-intro/#create-monitoring-rules)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-08-15T12:31:14.448Z updated=2024-08-15T12:31:14.448Z -->

Thanks @user ! This clears things up.
