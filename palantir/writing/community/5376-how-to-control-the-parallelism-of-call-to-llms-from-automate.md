---
title: "How to control the parallelism of call to LLMs from Automate?"
source_url: "https://community.palantir.com/t/5376"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-11-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c60d1cd2f1e1c0b1964c86fc05a64fa23f5be71adc74b8ce507d957eaa0f52f8"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How to control the parallelism of call to LLMs from Automate?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-11-04T11:27:58.609Z updated=2025-11-04T11:27:58.609Z -->

After I setup an automation with some heavy Function/Action that perform calls to LLMs, it does hit the limit provided by the LLM providers and generate errors as a consequence.

How can I control the parallelism of calls from Automate ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-11-04T12:25:13.067Z updated=2025-11-04T12:25:13.067Z -->

In the effect settings you should be able to modify the parallelization settings to help limit rate limits for both logic functions

[![Screenshot 2025-11-04 at 7.22.07 AM](https://canada1.discourse-cdn.com/palantir/optimized/2X/e/e45f3723f978c5b3bde3794180f01718452bac28_2_690x265.png)Screenshot 2025-11-04 at 7.22.07 AM1340×516 50 KB](https://canada1.discourse-cdn.com/palantir/original/2X/e/e45f3723f978c5b3bde3794180f01718452bac28.png)

and actions

[![Screenshot 2025-11-04 at 7.21.12 AM](https://canada1.discourse-cdn.com/palantir/optimized/2X/4/43ecc080907453813fd7d01d584ccaa4915a28e9_2_690x285.png)Screenshot 2025-11-04 at 7.21.12 AM1302×538 47.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/4/43ecc080907453813fd7d01d584ccaa4915a28e9.png).

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2025-11-04T14:08:41.376Z updated=2025-11-04T14:08:41.376Z -->

A personal note is that `Batch` is “how many object will be my action executed with, as input” and `parallelism` is “how many actions will be executed in parallel at the same time”.
