---
title: "Speed up builder pipelines that use LLM nodes?"
source_url: "https://community.palantir.com/t/360"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a7774a4e2763bcf8117d6dcf3a4df17c5c8a0433993ffc5a5a89b05e59b5959d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (10 of 10 regular posts); usernames omitted."
---
# Speed up builder pipelines that use LLM nodes?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-05T13:20:41.514Z updated=2024-06-05T13:20:41.514Z -->

Are there any available levers to speed up pipeline builder pipelines that utilize LLM nodes?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-05T14:27:54.406Z updated=2024-06-05T14:27:54.406Z -->

Hey @user we’re currently working on a way to cache useLLM results so that subsequent LLM calls are only done on new rows which should speed things up in the future. I’ll make a note to reply back to this thread when that feature is available!

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-05T14:36:48.655Z updated=2024-06-05T14:36:48.655Z -->

Hey, you can try to use a model that has a higher rate limit and is faster such as GPT3.5

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-06-05T14:39:07.939Z updated=2024-06-05T14:39:07.939Z -->

My model options are unfortunately limited due to legal but thanks!

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-06-05T14:40:29.500Z updated=2024-06-05T14:40:29.500Z -->

Since the driver handles the LLM calls would increasing driver memory and/or cores have an impact?

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2024-06-05T14:52:18.456Z updated=2024-06-05T14:52:57.698Z -->

Requests are not made from the driver. The are made asynchronous from the executor. It is very very likely that you’re just hitting rate limits.

---

<!-- post 7 group=Palantirians admin=False moderator=False created=2024-06-05T14:56:02.339Z updated=2024-06-05T14:56:02.339Z -->

Ahh good to know, thank you!

---

<!-- post 8 group=Palantirians admin=False moderator=False created=2024-06-05T17:50:44.778Z updated=2024-06-05T17:50:44.778Z -->

And there’s no way to adjust rate limits, right?

---

<!-- post 9 group=Palantirians admin=False moderator=False created=2024-06-05T17:51:42.489Z updated=2024-06-05T17:51:42.489Z -->

Also I should clarify that I’m using a stack hosted model

---

<!-- post 10 group=Palantirians admin=False moderator=False created=2024-06-05T20:59:56.997Z updated=2024-06-05T20:59:56.997Z -->

Yes currently you cannot adjust rate limits in the Pipeline Builder UI
