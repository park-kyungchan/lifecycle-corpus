---
title: "Workshop Profiler - Attribution of compute seconds (cs)"
source_url: "https://community.palantir.com/t/5881"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-01-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "1316a0e2826504effab2ed87c161bc642f2aa3b4afe4c0364baa67166a0cc6f1"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Workshop Profiler - Attribution of compute seconds (cs)

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2026-01-19T11:27:41.728Z updated=2026-01-19T11:27:41.728Z -->

How the Profiler attributes query cost to widgets in Workshop?

Specifically, if a single query is used by multiple widgets, does the Profiler:

- Sum the full cost of the query for each widget that consumes it

- Or, does it split/ventilate the cost across all widgets where the query is used?
