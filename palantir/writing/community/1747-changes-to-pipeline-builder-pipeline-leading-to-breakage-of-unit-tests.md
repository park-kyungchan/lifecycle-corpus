---
title: "Changes to Pipeline Builder pipeline leading to breakage of unit tests"
source_url: "https://community.palantir.com/t/1747"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "67d3f2b0cb22047f207ac6687f0d7a4085ff944cea204616ee1d472c5206b130"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Changes to Pipeline Builder pipeline leading to breakage of unit tests

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-04T17:40:54.020Z updated=2024-11-04T17:40:54.020Z -->

Hello!

When we are making a change to our Pipeline, such as removing an upstream input node, the node shows a Schema error.

We are not able to recover the broken node (cannot adjust input on the node and cannot drag the node), so the solution is currently to create a new unit test and manually copy the data from the original (broken) one.

Is there a more efficient way to recover the node in this scenario?

Thanks,

Tom

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-04T18:37:07.712Z updated=2024-11-04T18:37:07.712Z -->

Hey, thanks for posting! Could you share more details as to whether the issue is that the pipeline is broken due to the schema error, or that the unit test is unable to be adjusted/dragged? This would be helpful to make sure I understand the exact issue here.

If the issue is with the unit test being broken specifically, would duplicating the unit test (in a unit test, the three dots next to the “Run Test” button) and updating the data to match the new schema work?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-11-05T09:40:56.121Z updated=2024-11-05T09:40:56.121Z -->

It is more related to the unit test being unadjustable/having to re-create it from scratch. I just mentioned the Schema error in case it was relevant.

Thank you for the suggestion, I will pass that onto the team and keep you posted if it is a suitable alternative!
