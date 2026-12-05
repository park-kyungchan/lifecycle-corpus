---
title: "Incremental output explanation missing in build details"
source_url: "https://community.palantir.com/t/138"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "955282f0e2215ae3d99215d29f4fc0e19ef024accd838ed4f44eab59c4c0ade9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (5 of 5 regular posts); usernames omitted."
---
# Incremental output explanation missing in build details

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-04-22T13:51:47.961Z updated=2024-04-22T13:51:47.961Z -->

When using snapshot replace output mode on a dataset, the snapshot/incremental explanation of a build is incomplete - -basically has no indicator on why it’s a snapshot.

Follow-up – how do I set the output mode to incremental? Can’t figure out which one corresponds to it, you have quite a few

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/712cb35984f98832cc13990c1e31e3282df568de_2_690x357.png)image2222×1152 158 KB](https://canada1.discourse-cdn.com/palantir/original/1X/712cb35984f98832cc13990c1e31e3282df568de.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-04-22T13:55:21.595Z updated=2024-04-22T13:55:21.595Z -->

The UI is a bit unclear here - we don’t have enough information to determine why it can’t run incrementally.

Does your transform perhaps have a media set input?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-04-22T14:06:30.621Z updated=2024-04-22T14:06:30.621Z -->

Nope, the pipeline just takes a single input (snapshot tabular dataset,) and should produce a single output – the incremental dataset of only new and/or modified rows based on a column.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-04-22T15:25:37.376Z updated=2024-04-22T15:34:44.320Z -->

Hi there! If your input is just a tabular dataset, than you can update your output to be incremental by hovering over your input, and clicking `incremental` in the selector that shows up underneath the input dataset node.

You can find some more information on what this means by opening the help dialog and clicking `Example`. If you are still seeing errors regarding how the job cannot be run incrementally, please send some more details on your pipeline (i.e. any transforms you’re using).

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/210317ae7a3f1648bc7850b020b03d1d2f61bd39_2_451x500.png)image574×636 25.3 KB](https://canada1.discourse-cdn.com/palantir/original/1X/210317ae7a3f1648bc7850b020b03d1d2f61bd39.png)

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-04-25T08:48:06.531Z updated=2024-04-25T13:06:47.392Z -->

I believe we do have an issue with reporting of why this specific build didn’t run incrementally - we have filed a support ticket and will get back to you when we have a resolution.

Thanks!
