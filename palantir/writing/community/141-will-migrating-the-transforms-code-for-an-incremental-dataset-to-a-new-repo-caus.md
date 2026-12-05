---
title: "Will migrating the transforms code for an incremental dataset to a new repo cause it to snapshot?"
source_url: "https://community.palantir.com/t/141"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6d761ee130d001d317ba72924ab85185024f88ab604ce696bcb497b2a06f538f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Will migrating the transforms code for an incremental dataset to a new repo cause it to snapshot?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-04-23T08:56:03.144Z updated=2024-04-23T13:56:38.870Z -->

I am looking to migrate the the transforms code that backs an incremental dataset from an old repo to another. As part of this change I will need to delete the jobspec and re-run the build from the new repo. Will this trigger a snapshot of the dataset? If yes is there any way to avoid that?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-04-23T18:24:25.871Z updated=2024-04-23T18:24:25.871Z -->

This shouldn’t trigger a snapshot, provided the semantic version hasn’t changed and the inputs continue to update incrementally.  The logic used to determine whether or not the job can run incrementally isn’t concerned with where the output’s job spec was produced.
