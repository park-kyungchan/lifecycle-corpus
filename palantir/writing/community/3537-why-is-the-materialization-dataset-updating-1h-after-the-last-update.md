---
title: "Why is the materialization dataset updating 1h after the last update?"
source_url: "https://community.palantir.com/t/3537"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b11fda726d46feb855ed261ff27ce8b6403c26fd00d96ef6a61db504dbefb8b3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Why is the materialization dataset updating 1h after the last update?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-04-15T13:58:34.981Z updated=2025-04-15T13:58:34.981Z -->

In short: I have an Object Type, where some object instances are updated by the users.

When the object updates, the materialization dataset of this Object Type updates, as expected, as it propagated it in the pipeline.

However, I see that 1h later, there is another build triggering on the materialization dataset, even if no further updates were made by end users.

Is that expected ? Is there a way to avoid further builds in the pipeline to propagate because of this “ghost” build ?
