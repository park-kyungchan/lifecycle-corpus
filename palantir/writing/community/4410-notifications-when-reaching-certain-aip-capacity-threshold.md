---
title: "Notifications when reaching certain AIP capacity threshold"
source_url: "https://community.palantir.com/t/4410"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ad0eea09e1e778b3cea253b16878c1c7fd247377bff933eed0a7fa1c2cfad1f0"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Notifications when reaching certain AIP capacity threshold

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-07-07T16:31:31.902Z updated=2025-07-07T16:31:45.783Z -->

What’s the recommended way to get notified when my enrollment’s AIP capacity is reaching a certain threshold e.g. 80%? While I’ve configured default max rate limits to where I want it for my projects, it would be great to still get notified if we get to a point where we are reaching a certain threshold for usage so we can investigate what’s causing that amount of usage.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-07-08T09:56:11.999Z updated=2025-07-08T09:56:11.999Z -->

There is no rate limits alerting feature at the moment in AIP. The closest option is to use the AIP usage and limits tool in Resource Management App (`(https://www.palantir.io/docs/foundry/resource-management/llm-capacity-management/#view-usage)`) and apply the rate limits toggle (top right) to see when you’ve hit limits, and then zoom in on that time frame and look into the specific projects and resources.

Once you’ve diagnosed the problem, you have several levers to pull to address the problem: schedule pipelines to different times of day; diversify which models you use; request an enrollment tier upgrade or Reserved Capacity; adjust Project Rate Limits.

If the existing set of tools is insufficient, please let us know with any additional details that you’re able to share, we’re always happy to hear from our users!
