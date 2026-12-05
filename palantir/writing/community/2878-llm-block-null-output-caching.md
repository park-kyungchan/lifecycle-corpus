---
title: "LLM Block Null Output Caching"
source_url: "https://community.palantir.com/t/2878"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e6f179c31d5aeba8055975f9d03a90b6f96dad423245f2c7a009b60ece169bb9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (7 of 7 regular posts); usernames omitted."
---
# LLM Block Null Output Caching

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-13T11:31:59.706Z updated=2025-02-13T11:31:59.706Z -->

Hi!

We have caching enabled on LLM block and the output was null (the request was rate limited and failed), will it cache the null output?

We do not have errors enabled on this LLM block (since that would erase our cache), but we are very confident that the failure was rate limiting.

Will the null output will not be cached only if the error option in the LLM block is enabled?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-13T11:42:13.931Z updated=2025-02-13T11:42:13.931Z -->

We do not cache nulls or any errors!

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-02-13T11:43:10.573Z updated=2025-02-13T11:43:10.573Z -->

Great! Regardless if errors are enabled or not?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-02-13T11:46:00.377Z updated=2025-02-13T11:46:00.377Z -->

Yup regardless if errors are enabled

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-02-19T13:38:26.774Z updated=2025-02-19T13:38:26.774Z -->

Following on this thread, since the null outputs are not cached, we were hoping to rerun the pipeline until all the rows are computed - however, we notice that rerunning actually does not change the number of null outputs from the LLM blocks.

We suspect that this is because the input dataset did not change and the pipeline is just not running, therefore tried the Force Build, that did not change anything as well.

We have checked and the input from those rows does not exceed

What would be the recommended way to iteratively compute the rows that failed?

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2025-02-19T15:57:31.644Z updated=2025-02-19T15:57:31.644Z -->

Normally that should work – if you run one of the rows that failed on an llm separately (just to test) does it succeed or still give you null? My first thought is that the rows are still getting rate limited or error-ed by themselves. If the former works though, you could pass in a subset of the null rows to the llm to see if that succeeds and that way it’ll get stored in the cache

---

<!-- post 7 group=Palantirians admin=False moderator=False created=2025-02-19T16:01:14.601Z updated=2025-02-19T16:01:14.601Z -->

The individual rows succeed in execution, so it looks like the problem is not in the content of those rows.
