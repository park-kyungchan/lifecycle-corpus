---
title: "Get current tagged version at runtime"
source_url: "https://community.palantir.com/t/5252"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-10-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "17420237f31598c3b0372565ad578affcc0ef3446ac02cb583fe3a4f26de63f9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Get current tagged version at runtime

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-10-15T13:42:25.383Z updated=2025-10-15T13:42:25.383Z -->

I have a Python Compute Module, which is authored via Foundry repository. How can I at runtime pull the current tag in my Python code?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-10-15T14:40:57.083Z updated=2025-10-15T14:40:57.083Z -->

Just to confirm, you want to get the tag of the running CM from within the CM?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-10-15T14:42:05.915Z updated=2025-10-15T14:42:05.915Z -->

Yes, exactly. This is what I want to do.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-10-15T14:42:55.034Z updated=2025-10-15T14:42:55.034Z -->

The best way to do this would be via an environment variable. Currently adding custom env variable to images built by the repository template is not supported, so you would need to build your own docker image in order to do that.

A manual workaround would be to add the image version as an env var to the container on the Compute Module configuration page.
