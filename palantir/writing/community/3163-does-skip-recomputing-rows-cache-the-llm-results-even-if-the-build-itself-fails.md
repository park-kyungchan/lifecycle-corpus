---
title: "Does \"Skip recomputing rows\" cache the LLM results even if the build itself fails?"
source_url: "https://community.palantir.com/t/3163"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-14"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "fc8d88d6863ec2cea77dcb612ce366100fe6331b6c153bcaf5673888d6e8e4d7"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Does "Skip recomputing rows" cache the LLM results even if the build itself fails?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-03-14T14:43:29.810Z updated=2025-03-14T14:43:29.810Z -->

Hello!

My question is about the Skip recomputing rows feature in a Use LLM block. If the build itself fails, are the LLM results cached or no?

Our use case is we have 11M rows that we want to run entity extraction on. with our GPU this would take around 7 days to complete, i.e. the build will time out. we’re thinking if we could simply keep retrying the build until all the LLM queries get cached or if we should find a smarter approach.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-03-14T15:38:56.390Z updated=2025-03-14T15:38:56.390Z -->

Hey @user, if the build fails, the use LLM node won’t cache anything. What has worked for people in the past is they feed a subset of their rows, have the build succeed, and feed another subset of rows (all with the cache turned on). Then, over time the cache will fill up and you’ll be able to populate all your 11mil rows. Let me know if that makes sense!
