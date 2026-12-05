---
title: "Enabling Action Log causes Action downtime"
source_url: "https://community.palantir.com/t/3744"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "efee82a5af0098e1b249d1a32ff6a79b16fc735b2e09dbe884469e46cadae75c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Enabling Action Log causes Action downtime

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-05-01T03:00:22.400Z updated=2025-05-01T08:33:09.870Z -->

We recently enabled Action Logs on a Prod Action, but this apparently caused the action button in Workshop to become disabled for a period of time while the Log Object Type synced, resulting in many users not being able to submit the action. Is this the expected behaviour for Actions?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-05-01T13:06:25.995Z updated=2025-05-01T13:06:55.507Z -->

Hi @user unfortunately this is the expected behaviour as of now, also when using OSv2 Object edits history feature.

We will update the documentation to warn the users about short-timeframe downtime. TBD whether we will invest in making this no-downtime in the future.
