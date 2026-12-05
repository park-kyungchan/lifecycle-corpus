---
title: "How to bulk apply an action/function to all existing objects"
source_url: "https://community.palantir.com/t/963"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "415d0aff5fa315515c72b1a00e8c121ec9fff1c57cfc79d3f1aecc0db5e22eeb"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 5 regular posts); usernames omitted."
---
# How to bulk apply an action/function to all existing objects

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-08T09:37:46.263Z updated=2024-08-08T09:37:46.263Z -->

Just wanted to check whether there’s any good way to apply a function/action to a large (~500k) amount of objects?

We have quite a few cases where we want to add a new property to an ontology object, and be able to backfill that property on all marketplace installations of that property easily.

We’ve avoided this for the most part but can we do something like object table select all → apply action or retroactively apply an automate?
