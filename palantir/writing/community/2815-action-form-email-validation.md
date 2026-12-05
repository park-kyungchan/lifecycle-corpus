---
title: "Action form Email validation"
source_url: "https://community.palantir.com/t/2815"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3fd9b4912a6a83943b797f62f9944d47eae9ef5c830f2a98af93179ea56b54c1"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Action form Email validation

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-07T13:48:28.294Z updated=2025-02-07T13:48:28.294Z -->

I have an action that triggers a webhook. The webhook expects an email address as input, but we have users who inevitably populate the email address form with something other than an email, which causes the webhook to fail. Is there a way to do validation on an action form (or some other input form) to ensure an email is provided before pressing send
