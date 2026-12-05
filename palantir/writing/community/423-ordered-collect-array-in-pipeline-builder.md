---
title: "Ordered collect array in pipeline builder"
source_url: "https://community.palantir.com/t/423"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e0dd894233d1ab2b1308d63af2b4ad4929907f09e2cda378175689f488840e66"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Ordered collect array in pipeline builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-12T17:55:10.872Z updated=2024-06-12T17:55:10.872Z -->

When i use “collect array” within an aggregate, is the order of rows preserved? I have a sort block before my agggregate block but wanted to know if this is preserved (from a few examples I saw, it is preserved)

If not, what’s the best way to collect an array of values where the order is defined by a field called “sequence”

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-12T20:07:59.159Z updated=2024-06-12T20:07:59.159Z -->

Hey @user, order in a ‘collect array’ expression used in an aggregation is not deterministic so this isn’t guaranteed behaviour, because the order could be altered by a shuffle prior to aggregation.

You could try using an ordered (ie, Rows between, Sorted) window with ‘collect array’ sorting on ‘sequence’ instead, and then filter down to get the desired result.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-13T14:45:52.886Z updated=2024-06-13T14:45:52.886Z -->

Hi @user

Thanks for getting back. This seemed to work
