---
title: "How does 'automatic' variable value recomputation work?"
source_url: "https://community.palantir.com/t/1795"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6576ef3c4d8473b2baf96cbdae45e82ce0ff7a5f34ce66a2682a4bdf90467485"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# How does 'automatic' variable value recomputation work?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-07T18:34:02.519Z updated=2024-11-07T18:34:02.519Z -->

Hi team - how does the ‘Automatic’ option work for variable value recomputation behind the scenes in Workshop?

We’re in the midst of some performance improvement efforts, and wondering if shifting away from ‘Automatically’ to ‘Only when triggered by an event’ would help us improve performance where certain UI sections or downstream variables are computed based on automatically computed upstream variables.

If ‘Automatic’ means that it only changes when variable inputs explicitly change then this is probably fine, but if not then perhaps we could look into explicitly recomputing them via events. Thanks!
