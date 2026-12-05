---
title: "Selecting Order of Partition Columns in Pipeline Builder"
source_url: "https://community.palantir.com/t/1865"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b42ab7b937f999d5a205408ab3669c1f5c2114bf0991c9cc559d4b94edf47bfd"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Selecting Order of Partition Columns in Pipeline Builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-13T16:01:05.086Z updated=2024-11-13T16:01:05.086Z -->

In pipeline builder I am trying to perform a window function and when selecting the partition columns I need them to be in a very specific order for spark to optimize its plan correctly, however I am noticing that no matter the order in which I click the columns, they always appear in the same order in the selection box as shown below.

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/1/13f70f20107f42290690c477736ce33f908447ff.png)image480×132 13.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/13f70f20107f42290690c477736ce33f908447ff.png)

Is there a way to ensure the partitioning is done according to a specific order?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-13T16:45:46.932Z updated=2024-11-13T16:45:46.932Z -->

Hi @user. I did some digging. It looks like the ordering you input *is* actually persisted. However, we incorrectly sort the columns when displaying them.

You can see the saved ordering in the minified view here:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/ae0a9ac01496f1f2b5b6f0f8da5e9460d7316422_2_690x258.png)image768×288 23.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/ae0a9ac01496f1f2b5b6f0f8da5e9460d7316422.png)

Thank you for catching this bug! We can work to roll out a fix. Let me know if you’re seeing other issues with the partitioning.
