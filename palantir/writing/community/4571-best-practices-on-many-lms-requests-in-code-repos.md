---
title: "Best practices on many LMS requests in code repos"
source_url: "https://community.palantir.com/t/4571"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9f233b1c2fe44a547da3e974e23e4053d7585da010b2366129e6d1ef4a367fea"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Best practices on many LMS requests in code repos

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-07-23T21:45:28.451Z updated=2025-07-23T21:45:28.451Z -->

Hey all, I’m working on using LMS in a Code repo python transform to classify rows into predetermined, static categories based on a given description. Right now I’m running into issues with build time and rate limiting since I’m doing one request per row (Doing one request since LLM tends to give more/less than the desired # of categories when batching descriptions). Since AIP orchestration is now deprecated, what are the current best practices on using LMS in code repos over a large # of rows? Thanks in advance
