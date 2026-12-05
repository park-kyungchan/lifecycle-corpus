---
title: "Combining stream and batch datasets to filter"
source_url: "https://community.palantir.com/t/170"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "4ffe365350baf3decc4f0026ce13c4ac068faeaea7be7bce4ffa55b3dcefb1ba"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Combining stream and batch datasets to filter

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-04-29T19:21:46.523Z updated=2024-04-29T19:21:46.523Z -->

i want to keep all the rows in stream A if stream A’s timestamp is later than batch B’s  last_updated_timetamp field (1 row 1 column dataset) How do i do this in a streaming pipeline builder

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-04-29T20:13:46.348Z updated=2024-04-29T20:14:37.448Z -->

I would make a constant column with the same value on A and B (the caveat being that for B you need to make sure the constant column is on the dataset by the time you use it as an input in your pipeline because there’s currently a limitation that the right side of your join can’t have additional transforms on it).

Then join the A and B based on this column, and filter out the timestamps in stream A
