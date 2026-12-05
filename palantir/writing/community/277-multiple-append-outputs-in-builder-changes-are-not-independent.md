---
title: "Multiple append outputs in Builder changes are not independent"
source_url: "https://community.palantir.com/t/277"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "5d4e8c4a1470675f5a107437dd11a920a711b7ae4dc4dcb8db2819e32bf7aa86"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Multiple append outputs in Builder changes are not independent

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-28T18:19:28.993Z updated=2024-05-28T18:19:28.993Z -->

Seeing some interesting behavior with output datasets that have append mode. We have a pipeline with 4 dataset outputs that are all append type. On May 13, I made a schema change to 1 of the outputs and only deployed that output, which ran as a Snapshot because of the schema change. All 4 of these are included in the same schedule that builds once a day. The next time all 4 of of them were built, the changed dataset ran as an Append as expected, but the other 3 ran as a Snapshot (erasing all the history that had been built up). And then the following day when it ran again they all ran as Appends. Seems like this isn’t correct behavior here to affect the other datasets in the pipeline.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-28T18:20:34.650Z updated=2024-05-28T18:20:34.650Z -->

This is currently expected behavior. There’s no way to independently replay outputs. Even deploying only a single output in a pipeline will still create snapshots for the rest.

My guess is the best practice here is to only have one append transaction output per builder
