---
title: "Generate an Auto-Incrementing ID Column"
source_url: "https://community.palantir.com/t/1895"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a97c47a06afbb2e4b17840092135aee80dba4165b33e45a07b4d70ff7e6eca55"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Generate an Auto-Incrementing ID Column

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-15T22:24:57.329Z updated=2024-11-15T22:24:57.329Z -->

My data does not come with an intrinsic primary-key. Is there a way to generate an auto-incrementing id column, like that of classic databases?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-15T22:25:55.981Z updated=2024-11-15T22:25:55.981Z -->

BLUF: No.

Found the answer here,

https://www.palantir.com/docs/foundry/pipeline-builder/unique-id-creation

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-11-15T22:27:16.743Z updated=2024-11-15T22:27:28.693Z -->

Does a unique hash work or does it need to be an increasing int? If you have timestamps (or some other ordering) on your dataset you could try the row number expression

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-11-15T22:42:39.220Z updated=2024-11-15T22:42:39.220Z -->

A unique hash is what I ended up going with. Thank you!
