---
title: "Batching and Grouped Execution Limits"
source_url: "https://community.palantir.com/t/1176"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "266daa827e8ed6c9acf13a0ecf7078a4e3462829d06fb4b9264c1c8dd2bd37f5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Batching and Grouped Execution Limits

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-08-29T18:25:10.130Z updated=2024-08-29T18:25:10.130Z -->

First, how is batching defined within the group execution context?

Secondly, if we had an incremental ingestion transaction of 3000 items, where we might see grouping of 1x 1000 items, 2 x 500 items, 1000 x 1 items, what are the limits for a function backed action.  My understanding is that there would be 1003 groups created that would trigger 1003 automations.  For the function-backed action within the automation, can it support the input of an object set of size 1000?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-30T13:30:13.802Z updated=2024-08-30T13:30:13.802Z -->

Inputs will be batched according to any batching settings first, then grouped by any grouping keys.

With an object set input (i.e. batched or grouped execution), the object set size limit is generally unbounded (and will support a set of size 1000); however, in the example you give, all 1003 groups would execute in parallel, so it’s possible you may run into rate limiting depending on the effects you choose to execute.
