---
title: "Agent Version Stale Time Alerts"
source_url: "https://community.palantir.com/t/887"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-31"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0fb96fb6ba19b8877e75059618e087c1ff40a00d2ecc29c38322b8fefed760fc"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Agent Version Stale Time Alerts

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-31T04:27:27.972Z updated=2024-08-20T22:50:26.896Z -->

I’ve set up an agent version stale time montior, which by default is set to alert when the agent version hasn’t been upgraded for more than 10 days. My understanding is that this monitor will flag regardless of whether or not there is a new version to upgrade to. Our agents are currently set up with one maintenance window per week.

I’ve noticed the alert will flag semi-regularly, then self resolve eventually. I just wanted to sanity check, is this expected? Is it purely because new agent versions don’t necessarily come out every week? Or should I have a higher than default threshold for my agent version monitor, or potentially more maintenance windows configured?

Thanks!
