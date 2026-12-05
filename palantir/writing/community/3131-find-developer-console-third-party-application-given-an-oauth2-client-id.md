---
title: "Find Developer Console (third party) application given an OAuth2 client id"
source_url: "https://community.palantir.com/t/3131"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "81ddb45a4d45f6bb20e06e7cfc2319dc7cd5a240f72c114cc26bdc2be2acd900"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Find Developer Console (third party) application given an OAuth2 client id

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-03-11T15:54:38.353Z updated=2025-03-11T15:54:38.353Z -->

Given an OAuth2 client id, is there a way to quickly find the corresponding Developer console (third party) applications? When you have several products you’re building in Foundry, this can be useful during troubleshooting.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-03-11T15:58:27.917Z updated=2025-03-11T15:58:27.917Z -->

If you navigate to this URL, it will redirect you to the third party application in Developer Console in Foundry:

- https://$HOSTNAME/workspace/developer-console/client/ <APPLICATION’S_CLIENT_ID>/overview
