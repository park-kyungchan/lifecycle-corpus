---
title: "How to enforce the property id for a Geotime Observation output in pipeline builder?"
source_url: "https://community.palantir.com/t/1100"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9f40f01ef8e0c0ffe8504e993ae19c3abae8d4d800c85d4568c2797c778ad744"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to enforce the property id for a Geotime Observation output in pipeline builder?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-21T15:34:33.806Z updated=2024-08-21T15:34:33.806Z -->

How to enforce the property id for a Geotime Observation output in pipeline builder?

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/1/1b37e199b661bcab6d06f05f49e0ecb1321dc886_2_690x74.png)image2194×236 20.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/1b37e199b661bcab6d06f05f49e0ecb1321dc886.png)

Pipeline Builder ^

Observation spec field created

```
ellipse_is_convolved: optional<boolean>

```

Desired field

```
ellipseIsConvolved:
    type: optional<boolean>
    displayName: Ellipse is Convolved

```

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-21T18:06:43.210Z updated=2024-08-21T18:06:43.210Z -->

There’s no way to manually configure this id in the UI today, but that feature request has been filed and is being tracked.
