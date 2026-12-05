---
title: "Easiest/efficient way to add monotonically increasing row number in Pipeline Builder?"
source_url: "https://community.palantir.com/t/451"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-18"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "61caf1bcec6fdc7deba945ee0f72e4f314166e7925f440dbcf80e9838c4bc2be"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Easiest/efficient way to add monotonically increasing row number in Pipeline Builder?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-18T11:27:25.267Z updated=2024-06-18T11:30:14.723Z -->

hello community! I am posting a common need in pipelining regarding adding a rownum column that contains monotonically increasing integers (presumably based off a sorted window or otherwise).

The sequence function almost works here if you pass it dataset_row_count, but sadly that makes an array of al the numbers that need to be applied individually per row (the array needs to be unpacked or mapped to our target rownum column). I also tried Window and lag but dont have a way to grab a non constant number larger by 1 each time with that approach (so the column ends up being all e.g. 1’s or 2’s).

Please let me know if there is an easy way to do this without custom functions ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=12)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-18T12:31:30.802Z updated=2024-06-18T12:31:30.802Z -->

Hey @user you should be able to do with with a sorted window (partitioned by any column) and using the Row number expression
