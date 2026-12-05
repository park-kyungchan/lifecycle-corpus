---
title: "How do I back my time series property with data from multiple syncs?"
source_url: "https://community.palantir.com/t/2761"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a6020735aa35b888412f8a9b9aeca60b466571ac15592bb0a0aac9eb80686b3c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How do I back my time series property with data from multiple syncs?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-03T18:38:56.590Z updated=2025-02-03T18:38:56.590Z -->

I have time series data distributed across several syncs, which all represent the same measurement. Is there any way to back the property with all of the syncs?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-03T18:56:41.330Z updated=2025-02-03T18:56:41.330Z -->

Yes, time series properties (TSPs) support being backed by multiple syncs, including syncs of mixed numerical and categorical type! A multi-sync backed TSP requires the sync to contain [Qualified Series IDs](https://www.palantir.com/docs/foundry/time-series/time-series-concepts-glossary#qualified-series-id).  More info on setting up QSIDs can be found [here](https://www.palantir.com/docs/foundry/time-series/create-or-select-ts-ot#multiple-datasets-for-a-single-measurement-type).

When your syncs are set up you can simply add multiple syncs through the same UI you use to set up or edit a single sync backed TSP in ontology manager → object type → capabilities tab:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/c/c221e5682466bafacc1de2ad069ef68cd1b3e1b4_2_690x156.png)image1480×336 29 KB](https://canada1.discourse-cdn.com/palantir/original/2X/c/c221e5682466bafacc1de2ad069ef68cd1b3e1b4.png)
