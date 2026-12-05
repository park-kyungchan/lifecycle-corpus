---
title: "How to obtain a \"trace\" of an AIP Logic, to display in Workshop?"
source_url: "https://community.palantir.com/t/7284"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-09-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c52d33aabedbb3b018bfa2c6f69ed71f90f47d22e11a032c0e02dbf386db2385"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to obtain a "trace" of an AIP Logic, to display in Workshop?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2026-09-28T08:26:58.180Z updated=2026-09-28T08:26:58.180Z -->

I want to see a “chain of thought” of an AIP Logic in Workshop. I want to see the steps some LLMs blocks took, which was the exact steps of the execution of the function, what was decided and why.

How can I capture the execution steps of an AIP Logic ?

How can I display this in Workshop ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2026-09-28T08:27:02.592Z updated=2026-09-28T08:29:40.166Z -->

In AIP Logic, you need to use the “Get Logic execution ID”

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/b/b1f44d1b6dc73c12c08d90bb42ca3fbab9012cf2_2_690x256.png)image2080×772 55.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/b1f44d1b6dc73c12c08d90bb42ca3fbab9012cf2.png)

You can directly return it (likely not very useful in production, given this will be the only output of your AIP Logic) or use it as a string to write-back/edit an object via Actions (this is the most typical use in production).

You can then load and consume this execution ID in Workshop via the “Chain of thought” widget and to select “show a previous run”.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/a7a60754ccffce3afa98cef9acc8b3708a0ad783_2_690x323.png)image1884×884 126 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/a7a60754ccffce3afa98cef9acc8b3708a0ad783.png)

See [https://www.palantir.com/docs/foundry/logic/execution-mode-settings#run-history-dataset](https://www.palantir.com/docs/foundry/logic/execution-mode-settings#run-history-dataset) for more details on history retention, etc.
