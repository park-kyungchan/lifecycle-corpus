---
title: "Changing the output dataset write mode"
source_url: "https://community.palantir.com/t/2882"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e0d3172748feab3b3c6f7f7a01ca30a1c68257bc3f12af3fe95cc308ac830900"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Changing the output dataset write mode

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-02-13T18:09:27.145Z updated=2025-02-13T18:09:27.145Z -->

Is changing the `Output dataset write mode` to `append only new rows` considered a breaking change that requires replaying the entire input dataset?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-13T18:12:18.104Z updated=2025-02-13T18:12:18.104Z -->

Currently, changing the output’s write mode will cause a state break which will force a full replay of the input data.
