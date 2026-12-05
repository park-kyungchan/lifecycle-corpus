---
title: "Trigger automate based on different object types"
source_url: "https://community.palantir.com/t/5866"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-01-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "bf931baca0e3f609788059756c5fb21ec6cf839214734466676e16e5dfeee2a6"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Trigger automate based on different object types

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2026-01-17T03:41:04.878Z updated=2026-01-17T03:47:27.985Z -->

Is it possible to execute an action / logic by monitoring different object types? (ie) if any of the x object types gets a new object, then it should execute an action / logic.

The final action is creating and updating an object per category id. So, if i setup different automates for different object types, they will all run the action at the same time if multiple OTs get data at the same time and the final action risks running into conflicts.

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2026-01-18T19:52:12.450Z updated=2026-01-18T19:52:12.450Z -->

A workaround I came up with: Move my trigger object types to be created via actions (function backed) and whenever those object types get created / updated, I will create a common “tracker” object type. My automate will monitor this tracker object type and trigger the final action whenever a new object is created in the tracker object type.
