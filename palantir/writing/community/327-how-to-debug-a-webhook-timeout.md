---
title: "How to debug a webhook timeout?"
source_url: "https://community.palantir.com/t/327"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "1bc28abdde2ab334a03eac5e8a9aaa6d4b0af27e442291ec86345d3fd42fc36f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How to debug a webhook timeout?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-03T22:50:50.043Z updated=2024-06-04T17:24:39.496Z -->

I have a webhook going through an agent that sometimes succeeds after a few seconds and sometimes will timeout after the time limit. I’ve set the time limit as high as 60 seconds and still have the webhook timeout. How can I debug what is going on behind the scenes when the webhook is executed? In my situation, the webhook uses OAuth2 authentication.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-06T15:55:47.402Z updated=2024-06-06T15:55:47.402Z -->

Solved this issue. We were actually using two agents and the webhook was seemingly getting sent through one or the other at random. By checking each agent’s individual connectivity to the host (we did this by removing one agent at a time from the Foundry data source), we determined that one of the the agents lacked the ability to create a connection to the host (likely due to some network security policies).

---

<!-- post 3 group=Palantirians admin=True moderator=False created=2024-06-06T16:57:19.815Z updated=2024-06-06T16:57:19.815Z -->

This makes sense. Foundry round-robins through the agents (in general we recommend having two agents for each source so your pipelines can continue running even with one agent down).
