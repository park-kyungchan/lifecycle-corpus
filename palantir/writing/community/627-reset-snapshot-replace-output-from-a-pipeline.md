---
title: "Reset snapshot-replace output from a pipeline"
source_url: "https://community.palantir.com/t/627"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "14c28f1defad0f3bde88e95cf61cda8beff3bcafd9e154fa686148781a19ff53"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Reset snapshot-replace output from a pipeline

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-03T17:29:39.259Z updated=2024-07-03T17:29:39.259Z -->

If I have a pipeline that outputs a dataset using the `Snapshot replace` write mode, how can I force a reset (i.e. so that the next build will do a regular snapshot)?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-07-05T12:36:34.125Z updated=2024-07-05T12:36:34.125Z -->

Hi [user],

Not sure I understand the question - do you have a quick code example? If you use replace as a mode in a pipeline with an incremental pipeline, it will trigger a snapshot of said output with whatever you write in this new transaction. This is often coupled with a “previous” mode before, so if you want to “start fresh” you can add logic in your pipeline to empty out this “previous” loaded dataset if you want this to happen automatically on certain conditions. You can also bump the semantic version if it’s a one-off and should be done manually.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-08T15:31:51.681Z updated=2024-07-08T15:31:51.681Z -->

To be clear, this is in pipeline builder, not a code transform.

The pipeline is essentially set up with a snapshot input, and a snapshot-replace output, so that we maintain records from the input that have been deleted, and update any records that have new values.

So I’m looking for something similar to a semantic version bump / pipeline replay, where the snapshot-replace output of the pipeline will start a fresh snapshot without any of the historical data.

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2024-07-08T15:46:44.624Z updated=2024-07-08T15:46:44.624Z -->

I see. The easiest way would probably then to temporarily change the write mode to default, deploy, then re-set it to snapshot replace.
