---
title: "Impacts of complex transform nodes on performance"
source_url: "https://community.palantir.com/t/155"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "230b1d3f28270adfd849bca46c4f4b64af43c669f7be2dab34d054e5d094a9c2"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Impacts of complex transform nodes on performance

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-04-24T19:09:10.853Z updated=2024-04-24T19:09:10.853Z -->

In Pipeline Builder, are there any performance implications to having a few very complex nodes versus a large number of simple nodes in a pipeline?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-04-24T19:13:54.495Z updated=2024-04-24T19:13:54.495Z -->

No, they have identical performance. Nodes are only used for display and pipeline organization. When running builds or previews we do not take nodes into account at all.
