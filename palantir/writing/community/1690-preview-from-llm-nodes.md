---
title: "Preview from LLM nodes"
source_url: "https://community.palantir.com/t/1690"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8f0f511183faf6969db61796d9e6b870e727f1a066bb357c5946816deb1f00c5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Preview from LLM nodes

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-30T14:43:46.615Z updated=2024-10-30T14:43:46.615Z -->

Hi team,

When using an LLM node, my input is 100 rows but the output is only 10 rows (preview mode inside PB).

Why is it that when we click on ‘calculate row count’ after the LLM node, it still only says 10 rows? Does ‘calculate row count’ work on preview mode?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-30T15:25:54.320Z updated=2024-10-30T15:26:21.759Z -->

The use LLM node is a special case because it can be computationally expensive so we limit the preview calculations to only 10 rows (including all downstream nodes)

For other cases (non use LLM or media set cases) the calculate row count works as expected in preview mode
