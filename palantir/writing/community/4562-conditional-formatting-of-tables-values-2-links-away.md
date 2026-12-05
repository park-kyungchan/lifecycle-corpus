---
title: "Conditional formatting of tables values 2 links away"
source_url: "https://community.palantir.com/t/4562"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3051d411f513dc90331774a814c1c813e7d801667f7a1a4286bd4bc31d2f2e38"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Conditional formatting of tables values 2 links away

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-07-22T16:02:42.117Z updated=2025-07-22T16:02:42.117Z -->

We have an “Car rental” object linked via a car_id property to an “Car” object that is linked via a color_id property to a “Color” object.

In a Workshop table showing Car rentals, we want to show the linked Car information including the car color name and its conditional formatting (defined on the Color object).   We can create a function to go 2 links out from Car Rental and to return the Color name, but how do we return and show the conditional formatting defined on the Color object?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-07-29T15:17:50.776Z updated=2025-07-29T15:17:50.776Z -->

My first thought is to show the conditional formatting from the Color object in your Car Rental table, display the linked Color object itself as a column (by traversing car_id to Car, then color_id to Color), not just its name or property. This is because, from my understanding, that Workshop only applies conditional formatting when the full object is shown, not when you use a function to return a property like the color name. So, set up your table column to reference the Color object directly to get the formatting.

If permissions allow, being able do a join of some type over your PK to simplify the process should also be considered.

Hope that helps !!
