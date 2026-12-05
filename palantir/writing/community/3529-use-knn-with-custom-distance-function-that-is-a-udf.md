---
title: "Use KNN with custom distance function that is a UDF"
source_url: "https://community.palantir.com/t/3529"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-14"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "829372487a1ffa4f49024f2a125d6e20019bdf5c9020837f6009bd93ec483776"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Use KNN with custom distance function that is a UDF

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-14T22:48:28.255Z updated=2025-04-14T23:14:51.861Z -->

I’m trying to use the KNN join, but want to use a custom function for my distance (takes in two strings, returns a float). I wrote a python function and imported is as a udf. Is there a way for me to use this udf as a custom expression to be used for the KNN join? I seem to be able to make the udf into a custom transform, but not a custom expression

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-14T23:50:47.519Z updated=2025-04-14T23:58:50.978Z -->

Hey this currently isn’t supported as a UDF is not an expression… If your scale isn’t too large then you could try a cross join, run the udf on every row, and then take top K rows
