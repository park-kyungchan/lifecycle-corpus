---
title: "Union Between datasets, but prefer left dataset for overlapping PK's"
source_url: "https://community.palantir.com/t/4533"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-18"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "93af965a8436e9ae28eeba022fa4d6a315cb9f6e13770b7ee76d90ad2888fb28"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Union Between datasets, but prefer left dataset for overlapping PK's

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-07-18T17:38:29.749Z updated=2025-07-18T17:41:38.565Z -->

I want to do a union between datasets A and B. They have the exact same columns and I’d like to keep every single row in dataset A which is my “truest” dataset. I only want to add rows from B to A that don’t have a pk that is already in A. What’s this join / union called or is it a chaining of operations?

I see an “anti join” but no “left anti join” join which would be useful for getting all of the rows in B that are not in A.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-07-18T18:05:32.855Z updated=2025-07-18T18:05:32.855Z -->

Hey! You should be able to use the anti join. You would do an anti join to only get the rows in B that don’t exist on A and then union that result with dataset A using B as the left side of the anti join and A as the right side.

Another way you could do this is  union both datasets first and then deduplicate using a window + filter so that you always take the row from dataset A before the row from dataset B

Let me know if you’re running into specific problems and we can iterate here

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-07-18T18:31:45.170Z updated=2025-07-18T18:31:45.170Z -->

I see! So the “Anti Join” Join operation acts as a “Left Anti Join”. Makes sense.
