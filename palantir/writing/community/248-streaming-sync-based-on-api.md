---
title: "Streaming Sync Based on API"
source_url: "https://community.palantir.com/t/248"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f8c16fab9884b5a94552533b0879e79003ea9d062c6e12d53392627a605eebd4"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# Streaming Sync Based on API

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-20T14:43:53.533Z updated=2024-05-20T14:43:53.533Z -->

Hey folks,

I have an external endpoint that produces data at the sub-5 second scale. The only way to interact with the endpoint is through an API call. I currently do this through an external transform that builds every minute. I would like to convert this into a streaming sync. Any ideas on how I could achieve this?

---

<!-- post 2 group=Palantirians admin=True moderator=True created=2024-05-24T11:18:46.721Z updated=2024-05-24T11:18:46.721Z -->

Unfortunately, this is not currently possible.
