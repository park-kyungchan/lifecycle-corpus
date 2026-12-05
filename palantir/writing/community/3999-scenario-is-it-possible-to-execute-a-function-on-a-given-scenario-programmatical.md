---
title: "Scenario - Is it possible to execute a function on a given scenario programmatically?"
source_url: "https://community.palantir.com/t/3999"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-27"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "de524a9207cdd68bff309be8817d242686f5d546086b1784474886f68893c090"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Scenario - Is it possible to execute a function on a given scenario programmatically?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-05-27T07:26:58.403Z updated=2025-05-27T07:26:58.403Z -->

I have a function which should compare 2 scenario on a tricky to compute metric.

I would be able to execute `function(scenario_1)` and `function(scenario_2)` and then combine those in a third function: `function(function(scenario_1) and function(scenario_2))`.

My main question is: from an orchestration perspective, should this be triggered from Workshop or can it be triggered programmatically from within function ?

aka do I need to make 3 functions calls from Workshop or 1 would work ?

Generalizing: Is there a way to execute a function on N scenarios, to have a single output ?
