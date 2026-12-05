---
title: "Undestanding why incremental transformation ran as a snapshot"
source_url: "https://community.palantir.com/t/1056"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-16"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3ca9a13f9ef5e2b8fc7a4c7a6080333a5a9c4b5f749595288e82bae4da4f73ed"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Undestanding why incremental transformation ran as a snapshot

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-16T16:23:12.926Z updated=2024-08-16T16:23:12.926Z -->

I have datasets A → B that both incrementally get built. The last transaction of A was UPDATE, despite that, B now ran as a snapshot, and I’m not sure I understand why. I see the message below, but this doesn’t tell me much:

[![Screenshot 2024-08-16 at 18.16.16](https://canada1.discourse-cdn.com/palantir/optimized/2X/9/94d9ade3625d6a6d48095a249ad1019a820feeab_2_690x308.png)Screenshot 2024-08-16 at 18.16.161642×734 48.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/9/94d9ade3625d6a6d48095a249ad1019a820feeab.png)

It just says that it’s caused by dataset A, but I don’t see any more details why. I do see that the input is “Range of previous view”, however, my dataset B already built after the second to last transaction of A, so technically it should only take this latest UPDATE transaction in consideration, if I’m not mistaken.

Any guidance on how I can debug and understand this would be appreciated.

If it’s of any importance, dataset A is built within Code Repositories and dataset B in Pipeline Builder.

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-08-16T19:53:24.744Z updated=2024-08-16T19:53:24.744Z -->

Hey @user ,

Recommend checking the following:

- Build logs for dataset A. Search for “snapshot” / “incremental” in the message column and there should be a row stating whether the build ran in incremental or snapshot fashion and the reason for it. This might contain more info.

- In the history page of dataset A, select the transaction that triggered the snapshot of dataset B. On the right, check the Transaction details, Job spec and Files section. This could give more insight on whether the build ran in snapshot or not.

- I suspect the code for dataset A might not handle a case where ctx.is_incremental is false and that could have caused this. Worth checking that.
