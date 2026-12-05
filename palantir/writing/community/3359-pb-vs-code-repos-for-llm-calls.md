---
title: "PB vs Code Repos for LLM calls"
source_url: "https://community.palantir.com/t/3359"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "4170a74349bde1308a2d1b0d0e30c8eca8c746a0efddd7b632a3b4041d06b348"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# PB vs Code Repos for LLM calls

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-04-01T21:54:27.202Z updated=2025-04-01T21:54:27.202Z -->

We are moving our LLM pipeline to Pipeline Builder from Code Repository. In CR, there is a recommendation to use the NO_EXECUTORS profile for LLM transforms. Is there any such guidelines for PB when running with LLM Blocks? Or can we just run with an Extra Large profile and PB takes care of concurrency and rate limits across executors etc.?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-02T00:19:12.114Z updated=2025-04-02T00:19:12.114Z -->

How large is your input dataset? I would be careful about automatically choosing the XLarge profile because you might end up hitting more rate limits and retries (maybe better to start with medium + large depending on size of your data)

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2025-04-02T01:06:18.968Z updated=2025-04-02T01:06:18.968Z -->

Ack.

How would a XLarge profile cause rate limits but not a medium profile? More and bigger executors and cores == higher chance of hitting rate limits?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-04-02T15:21:43.337Z updated=2025-04-02T15:21:43.337Z -->

Yeah with smaller profiles (less executors) there’s not as many concurrent requests.
