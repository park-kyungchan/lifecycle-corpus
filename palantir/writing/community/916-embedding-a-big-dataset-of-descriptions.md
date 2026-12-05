---
title: "Embedding a big dataset of descriptions"
source_url: "https://community.palantir.com/t/916"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7a56b52e8e85550638f82007a50f1b114a31fdb97d79652290ecaa63ddc88c13"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Embedding a big dataset of descriptions

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-02T15:35:55.334Z updated=2024-08-02T15:35:55.334Z -->

Hey!

We have a 800k rows of item descriptions which we want to embed with ada2 - any idea how to do this not to recalculate it on each deployment (incremental?)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-02T15:55:05.261Z updated=2024-08-02T15:55:05.261Z -->

Yes, incremental builds should help you here.
