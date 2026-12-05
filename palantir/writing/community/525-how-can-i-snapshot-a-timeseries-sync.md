---
title: "How can I snapshot a timeseries sync?"
source_url: "https://community.palantir.com/t/525"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "00d82097049bd4b0b4722187913339e03738255dd2ff3ce7bdd3d3237e690917"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I snapshot a timeseries sync?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-06-26T06:58:13.305Z updated=2024-06-26T06:58:13.305Z -->

In Pipeline builder, I process data and then write the output to a timeseries Sync. I made a mistake and so I need to change my processing, to replace the data contained in this timeseries sync.

With a normal dataset, I would do a “snapshot” to fully replace the content of this dataset. How can I achieve something similar with a timeseries sync ?

I saw a “clear” option on the advanced settings of the Timeseries Sync, is that what I need to use ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-26T14:47:51.568Z updated=2024-06-26T14:47:51.568Z -->

If you snapshot the input dataset of your time series sync, the time series sync will update accordingly!
