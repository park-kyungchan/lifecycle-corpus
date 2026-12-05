---
title: "How do I use Pipeline Builder Aggregate Multiple Columns extra items"
source_url: "https://community.palantir.com/t/207"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "13445cda51d1eedeee42a73a4e20f9397f0b2685067a3b821cc39befa32099a5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How do I use Pipeline Builder Aggregate Multiple Columns extra items

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-07T19:22:09.001Z updated=2024-05-07T19:22:09.001Z -->

after using the initial group of columns detected in the case statement up top (e.g. any numerical columns), i want to add a couple other different column aggregates. it seems like adding another item re-runs aggregation on **all** current board columns or something similar because i get duplicates of all the first aggregated numerical columns.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-07T19:23:27.142Z updated=2024-05-07T19:23:27.142Z -->

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/98480aa1e8a32e70c035eb33f151928f9556f926_2_631x500.png)image1308×1035 83.8 KB](https://canada1.discourse-cdn.com/palantir/original/1X/98480aa1e8a32e70c035eb33f151928f9556f926.png)

example above, when trying to run a “first” or “collect” operation on the string column it doubles my total number of output columns adding the shown prefix to all of the aggregates from first operation

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-07T19:53:38.984Z updated=2024-05-07T19:53:38.984Z -->

for posterity, the desired behavior isn’t supported with `aggregate multiple columns`, need to manually do it using regular aggregate function.
