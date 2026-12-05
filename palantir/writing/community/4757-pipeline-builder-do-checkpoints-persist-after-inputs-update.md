---
title: "Pipeline builder: Do checkpoints persist after inputs update?"
source_url: "https://community.palantir.com/t/4757"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-08-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "13f24051556b1f6eafda31c9db44484c3052771bb27c4496c629c3d7ff12f5a4"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Pipeline builder: Do checkpoints persist after inputs update?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-08-12T19:36:35.049Z updated=2025-08-12T19:36:35.049Z -->

I understand the performance benefits of a checkpoint when a pipeline has multiple outputs that share logic. However, I don’t want the checkpointed data to remain if the inputs update.

More concretely: In this example from the docs, if `requests` was an actual input dataset, could the checkpoint cause the outputs to be built off of an inaccurate older version of requests? Or just it just avoid reprocessing within a single build?

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/4/4c01fc62783502640fc0fe25f559056649ffe568_2_690x165.png)image1200×287 28 KB](https://canada1.discourse-cdn.com/palantir/original/2X/4/4c01fc62783502640fc0fe25f559056649ffe568.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-08-12T21:56:22.909Z updated=2025-08-12T21:56:22.909Z -->

@user thanks for the question! Currently, checkpoints *are not persisted beyond the time of build.*  So, if you have a schedule to rerun the build of your outputs, or you manually trigger a build, all input data updates will be respected (assuming you aren’t doing crazy things with your write mode).

They only exist to (1) only process the data up to the checkpointed transform once for multiple outputs in the same job group and (2) allow two outputs to share the same output of a non-deterministic transformation.
