---
title: "Is there a way to convert transform table back to an object set?"
source_url: "https://community.palantir.com/t/2004"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-25"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3ae43aaac9f9a2847f1b0b387cb3265bae38891546eecb03f7077e2dc775769d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Is there a way to convert transform table back to an object set?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-11-25T15:33:38.987Z updated=2024-11-25T15:33:38.987Z -->

I would like to convert a transform table in my quiver analysis to an object set, so I can then apply an action in bulk to those objects in Quiver.

Is there a way to do that?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-03T19:25:58.692Z updated=2024-12-03T19:25:58.692Z -->

It’s not strictly possible to go “back to an object set”, but you could instead construct a filter on the object set that will have the same resulting rows as the Transform table.

Steps:

1. Find the transform table column which represents the object set’s primary key

2. Pop out that column as an array (in the column header, click the ‘down’ caret, and click the “Pop out column as array” button)

3. Add a “Filter Object Set” card, using the base object set as input. Add an “is” / “exact match” filter on the primary key property type, and parameterize the filter’s value with the array from step 2.
