---
title: "What is the max size limit of a row/column of a dataset?"
source_url: "https://community.palantir.com/t/2993"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-25"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "250ca6495956c5e68b21b989151bd5da96e92d7b03f022670acdd0900f6f92cc"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# What is the max size limit of a row/column of a dataset?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-25T20:20:23.836Z updated=2025-02-25T20:20:23.836Z -->

Hey, we have a transform writing very large json objects into some dataset columns and we are encountering the following build failure:

`java.lang.IllegalArgumentException: Cannot grow BufferHolder by size 1074387552 because the size after growing exceeds size limitation 2147483632`

Can someone confirm if 2GB is the current size limitation of a row/column? or is the 2GB size limit referring to another limit?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-26T09:30:36.589Z updated=2025-02-26T09:30:36.589Z -->

The 2GB is per column value and is a Spark limitation - https://kb.databricks.com/sql/cannot-grow-bufferholder-exceeds-size
