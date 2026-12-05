---
title: "Monitoring Views + Automate?"
source_url: "https://community.palantir.com/t/365"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "082df8822c81de97bc5d38c1842d6d9d93e978dd80faa6742a4a1e76687c381f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Monitoring Views + Automate?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-05T15:13:53.413Z updated=2024-06-05T15:13:53.413Z -->

Is there support right now to add health checks to automates/watch their behavior with a monitoring view?

We have several automates in production that we need to be alerted of if they fail, but I can’t seem to find a way to do that with Monitoring Views.

Lmk!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-13T11:01:02.583Z updated=2024-06-13T11:01:02.583Z -->

At the moment automations cannot be monitored for failures via Monitoring Views.

However, by default automations do send emails to the relevant owners when they fail. The set of users who get these emails are intentionally limited to prevent leaking data about the object types being automated
