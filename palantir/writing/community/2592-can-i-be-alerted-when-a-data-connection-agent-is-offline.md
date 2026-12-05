---
title: "Can I be alerted when a Data Connection Agent is offline?"
source_url: "https://community.palantir.com/t/2592"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d29990972099906a5bb6a2affd236806e0b551ca78eae116ea965d290f509461"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Can I be alerted when a Data Connection Agent is offline?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-01-21T15:05:36.544Z updated=2025-01-21T15:05:36.544Z -->

I have an agent that went offline because the host on which it was running was shut down by mistake.

How can I be alerted when Agent are going offline ? Can I create health-check or do something else ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-01-21T15:14:19.921Z updated=2025-01-21T15:14:19.921Z -->

There isn’t a first-class way to do this, but you could just add a directory-based sync to pull in an empty text file or something similar. You could then schedule this to run every few minutes and add a build status check on top of this. The issue with this is that this sync may queue or cause other syncs to queue due to the max number of concurrent syncs setting on the agent. This shouldn’t be a huge problem given this ‘heartbeat’ ingest should only take a few seconds.

However in my experience, having build status checks on all normal syncs can often suffice.

NB: it’s normal for agents restart during maintenance periods to install the latest versions of drivers and the agent software.
