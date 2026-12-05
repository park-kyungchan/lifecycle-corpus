---
title: "Why isn't skip recompute rows the default in pipeline builder?"
source_url: "https://community.palantir.com/t/3477"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9b6e7a0895a08595d7f3644ad305717d81c6d9fdbc69444179ae255966b4258f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Why isn't skip recompute rows the default in pipeline builder?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-10T20:04:09.501Z updated=2025-04-10T20:04:29.735Z -->

I’m very curious if there is a reason why skip recompute rows in pipeline builder isn’t the default for things like LLM blocks, pdf text extraction, audio transcription, etc.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-10T20:26:34.488Z updated=2025-04-10T20:30:57.897Z -->

It should now be the default for the use LLM node in foundry-frontend version 6.406+ ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=14)

When we first shipped this we didn’t make it the default since it was a new feature, but now that it has been thoroughly used/tested we feel confident about making it the default.
