---
title: "How many Object instances can an Object Type have?"
source_url: "https://community.palantir.com/t/545"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-27"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e94ae4e86c6481017dee1eba8679ea9145f487d8f7576769f19c376b2f83f26c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How many Object instances can an Object Type have?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-27T14:17:23.998Z updated=2024-06-28T11:35:34.071Z -->

Hello,

I have a large dataset on which I want to carry out simple aggregations. Ideally, these would be  ~real time, so I wanted to sync the data to the Ontology. What is the maximal size of dataset that I should sync? Is there a good rule of thumb?

Best,

Aron

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-12T01:15:11.001Z updated=2024-07-12T01:15:11.001Z -->

There is no hard limit, and the number of object instances that can be reasonably supported depends on multiple factors like the number of property types, the size/cardinality of property values, the usage pattern, and the desired performance of indexing/search,  etc.

A general rule of thumb is that it is OK to sync ~10 billion object instances in a single object type, with a backing dataset on the scale of a few TB in parquet. This is a very rough guideline, and the actual acceptable scale can be higher or lower depending on your use case, so it is recommended to test large object types in representative use cases before using them in production.
