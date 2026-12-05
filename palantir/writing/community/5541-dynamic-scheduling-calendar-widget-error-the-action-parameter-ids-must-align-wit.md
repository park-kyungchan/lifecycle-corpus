---
title: "Dynamic Scheduling / Calendar widget error \"The action parameter ids must align with the ids of the selected properties\""
source_url: "https://community.palantir.com/t/5541"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-11-25"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9973f83751b446df28fb502f738930675f13c541eb63bba5562a18ce332753ca"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Dynamic Scheduling / Calendar widget error "The action parameter ids must align with the ids of the selected properties"

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-11-25T07:50:50.055Z updated=2025-11-25T07:50:50.055Z -->

I’m trying to setup the Dynamic Scheduling / Calendar widget in Workshop, but I hit the below error:

```
 Invalid Configuration
 The action parameter ids must align with the ids of the selected properties

```

What am I doing wrong ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-11-25T07:51:44.246Z updated=2025-11-25T07:51:44.246Z -->

The parameter ids in your action might not exactly match the property ids (names) of the start and end time properties you set up for the Calendar widget.In the action’s form - you should check the parameter details for your start and end timestamp parameters.

Can you check:

- if your property is `start_time`, the parameter id must also be `start_time`

- The type classes (e.g., schedules and schedules) are set on the properties and the action parameters (both !)

There might be ways to regenerate the action itself from the action too.
