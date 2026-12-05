---
title: "How to convert stream-backed object to dataset-backed object?"
source_url: "https://community.palantir.com/t/3353"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "86ef856e3a4c6d22b59c61dcad8afe11fa3e3914d5682265d2454c061c395285"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to convert stream-backed object to dataset-backed object?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-04-01T12:21:57.651Z updated=2025-04-01T12:21:57.651Z -->

I have an Object currently backed by a stream. I want to change it for a dataset.

Is it possible ? Is there any gotchas with stream/archive datasets/normal dataset ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-01T12:32:57.230Z updated=2025-04-01T12:32:57.230Z -->

> I have an Object currently backed by a stream. I want to change it for a dataset.

If you want to retain the same datasource, but start treating it as a regular dataset instead of a stream, you can navigate to the Datasources tab for your object type, press “…” and then “Configure”. Then in the dialog you just need to select “Treat as regular datasource”.

[![Screenshot 2025-04-01 at 1.29.43 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/c/cf3dccfefc286286cbfeee60d5081835cbf01741_2_690x240.png)Screenshot 2025-04-01 at 1.29.43 PM1840×640 59.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/c/cf3dccfefc286286cbfeee60d5081835cbf01741.png)

[![Screenshot 2025-04-01 at 1.30.02 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/b/b947260ed6f1b4c01e3ac12b99d05183c1957704_2_690x471.png)Screenshot 2025-04-01 at 1.30.02 PM1538×1050 82.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/b947260ed6f1b4c01e3ac12b99d05183c1957704.png)

If you want to select a completely different dataset, you can just press the “Replace” button.
