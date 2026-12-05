---
title: "Object design optimization"
source_url: "https://community.palantir.com/t/3881"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ee6d708ab80ddae850eeb9bd11d578706c97e2417cb6b2c13f4e2ab24fb1b734"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Object design optimization

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-05-15T20:26:52.958Z updated=2025-05-15T20:26:52.958Z -->

1. 

What are the tradeoffs between performance, storage space, compute cost, etc in having 1 object with 250M rows and 250 columns that multiple use cases pull from VS tens of objects with 5M rows and tens of columns consisting of some subset of the 100s^ and additional other columns?

2. 

If performing double aggregates on columns (ex: summing col X grouped by Y and then taking the max of the summed X), what are top design options? Storing summed X in a col for Workshop/FE to compute last aggregate step or using repo functions for both aggs or computing fully in pipeline builder/BE transforms into an Object? Gut instinct is that if the frontend interactions don’t change the computations then they should be computed in the backend and stored in an Obj?

3. 

How do the answers to these questions change based on how often the backing dataset of the object is updated?
