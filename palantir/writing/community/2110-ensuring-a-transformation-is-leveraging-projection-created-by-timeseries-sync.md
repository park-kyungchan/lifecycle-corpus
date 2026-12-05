---
title: "Ensuring a transformation is leveraging projection created by timeseries sync"
source_url: "https://community.palantir.com/t/2110"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d99865943a16a4cc06d673178740c645c48dea6cc21967c660b94736ff39e1f0"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Ensuring a transformation is leveraging projection created by timeseries sync

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-12-05T19:40:36.681Z updated=2024-12-05T19:40:36.681Z -->

Hey, I am creating a pipeline on top of a 30TB time series dataset. This consists on performing some filtering on the timeseries_id and then some aggregations. Since the time series dataset also has a time series sync projection, it should be able to leverage the projection for much faster aggregations. How can I ensure that this is actually happening?
