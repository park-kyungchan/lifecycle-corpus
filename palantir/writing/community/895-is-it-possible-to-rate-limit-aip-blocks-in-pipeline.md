---
title: "Is it possible to rate limit AIP blocks in pipeline"
source_url: "https://community.palantir.com/t/895"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-31"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "79f1d02bf56a12123c8868a540c9f450b1d7865f3e336a1c2ee56975991b222f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Is it possible to rate limit AIP blocks in pipeline

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-31T14:58:32.567Z updated=2024-07-31T14:58:32.567Z -->

Hello,

We have a pipeline that has multiple AIP blocks making multiple AIP calls. Some of the calls don’t return anything due to the rate limits. Is there a way to configure that in pipeline builder so that it doesn’t hit the limits.

Thanks

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-31T17:33:48.798Z updated=2024-07-31T17:33:48.798Z -->

Hey @user, there is built-in retry logic to try to get around this issue but nothing directly configurable from the UI. Generally the suggestions (from the Pipeline Builder side, without bumping enrollment limits) would be to try a smaller profile or split the non-dependent parts of your pipeline into a separate pipeline so there’s not as many concurrent requests. Note that the smaller profile might be less helpful / can make builds take longer.
