---
title: "Pull in input dataset name as column value"
source_url: "https://community.palantir.com/t/1753"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b6895e36e8bbe469a469e35d5feac7098df099af2353a6e0b7f27205438ff905"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# Pull in input dataset name as column value

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-05T14:55:00.566Z updated=2024-11-05T14:55:00.566Z -->

Is there a way I could pull in the input dataset name or path in a transform in Builder. I have a pipeline where I’m unioning a lot of datasets, and I want a column that indicates the source dataset name before I do the union.

Something similar is available in media set transforms where I can get the path. That would be helpful for normal datasets as well.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-11-05T17:34:37.933Z updated=2024-11-05T17:34:37.933Z -->

This does in fact work, but I’m not sure why either. Thank you.
