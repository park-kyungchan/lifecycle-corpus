---
title: "How can I get the column names in Pipeline Builder?"
source_url: "https://community.palantir.com/t/517"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-25"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "17ba629e511edfccee07d29f48011ff022be77b1cc062ab5d2832016bcb6d7ec"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How can I get the column names in Pipeline Builder?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-25T16:09:43.294Z updated=2024-06-25T16:09:43.294Z -->

I want to drop all the values in my dataset, and show only only column `column_names` with the value set to the column headers in the dataset.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-25T16:15:04.079Z updated=2024-06-25T16:15:04.079Z -->

Is column_names an array of columns and does this array keep changing? If it’s static can you use select or drop

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-06-25T17:15:09.618Z updated=2024-06-25T17:15:09.618Z -->

Try the unpivot board where the Output unpivoted column name is “column_name”
