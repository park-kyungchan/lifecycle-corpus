---
title: "How can I make a webhook successful even if I hit a HTTP error code?"
source_url: "https://community.palantir.com/t/1750"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "40fb3280d6bca80f50732241d300bdde657bf25b78b4e6c2eef71a9bdfc176e2"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# How can I make a webhook successful even if I hit a HTTP error code?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-11-05T07:28:15.927Z updated=2024-11-05T07:28:15.927Z -->

I’m trying to setup a webhook to some system, but I would like to log the errors I received, as those are actually something I want to process in Foundry.

How can I allow-list, for example, the HTTP Code 503, so that even if the response to the webhook is a 503 it will still consider it as a “success” and continue its execution ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-05T14:21:37.332Z updated=2024-11-05T14:21:37.332Z -->

What you’re describing is not fully supported currently, though one pattern we’ve seen people use to achieve similar functionality is to wrap the webhook in a typescript function, and create error result ontology objects that can be actioned on later.
