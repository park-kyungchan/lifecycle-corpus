---
title: "Filter to specific logs"
source_url: "https://community.palantir.com/t/266"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d106ff8e7b9a608a18710c951725fa839a1b415f1efc77abbd5a6e39f506b96e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Filter to specific logs

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-05-23T18:37:15.212Z updated=2024-05-24T11:21:40.234Z -->

I’m looking into specific categories of logs (authentication logs, create/change/revoke perms, group membership changes, privileged access logs) in order to monitor those specifics behaviors.

Is there any guidance available about the fields to filter the logs for, to obtain the above set/categories ?

Audit log’s categories are present in audit.3 logs but not all audit.2 logs are tagged with those categories, while (as of today) audit.2 is still the recommended logs to analyze.

https://www.palantir.com/docs/foundry/security/audit-log-categories/

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-05-27T12:26:54.789Z updated=2024-05-27T12:26:54.789Z -->

Hi Vincent. According to the docs (https://www.palantir.com/docs/foundry/security/audit-logs-overview/#audit2-logs) even Audit V2 logs may present an audit category in them.

If the category is missing for some of those operations, you could do a histogram on your audit dataset on the column “name” and see all the events that are present in the logs. Most of the events should have suggestive names that you could use to detect if they are relevant for the operations you are interested in.
