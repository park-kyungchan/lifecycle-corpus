---
title: "How can I monitor a raw input stream for liveliness?"
source_url: "https://community.palantir.com/t/171"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "119006cdf98bd8a21430bd937289acd70fda79081356cf5d0934e64c46f5a478"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (5 of 5 regular posts); usernames omitted."
---
# How can I monitor a raw input stream for liveliness?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-04-29T20:41:38.115Z updated=2024-04-29T20:41:38.115Z -->

We can monitor derived streams with some of the monitoring view options for checkpoints, but raw streams from a data ingest do not have checkpoints. How can I ensure that records are flowing through my raw stream?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-02T14:28:45.850Z updated=2024-05-02T14:28:45.850Z -->

Hi! Monitoring for raw stream ingests is in active development. We will reach back out once this is generally available.

Out of curiosity – when would you want an alert to fire? For example, “alert when 0 records have been ingested in the last 30 minutes”.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-05-02T16:37:36.501Z updated=2024-05-02T16:37:36.501Z -->

Hi @user there would be a few scenarios I would want to alert on

- The one you mentioned about number of records

- Looking at the timestamps in incoming records to see if they are more than X minutes in the past

- Whether the stream is actually running or not right now. The schedule monitoring is not good enough for this because streaming schedules always end in failure.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-05-02T17:01:43.735Z updated=2024-05-03T12:03:48.191Z -->

@user Thanks for the context.

> Looking at the timestamps in incoming records to see if they are more than X minutes in the past

Would you alert on `now - time record is created in source system` or `now - time record enters Foundry`?

> Whether the stream is actually running or not right now.

Gotcha, we’re thinking of this as a “Liveness” monitor. We will decomp this and and look into adding it to our roadmap.

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2024-05-02T17:27:22.411Z updated=2024-05-02T17:27:22.411Z -->

For raw streams, definitely `now - source system`. For later derived streams, `now - time record enters foundry` would be a good indicator of total e2e processing time
