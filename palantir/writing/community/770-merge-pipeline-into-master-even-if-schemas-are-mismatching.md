---
title: "Merge pipeline into master even if schemas are mismatching"
source_url: "https://community.palantir.com/t/770"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0ee74d1ca18e4d7e7772d41388c2f71c0aa6264e825b3b469cb098dbc5de2e34"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Merge pipeline into master even if schemas are mismatching

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-19T10:17:00.920Z updated=2024-07-19T10:17:00.920Z -->

I made changes in Pipeline Builder that changed the schema of several of the datasets that I both import and produce in this pipeline. My pipeline runs well on the branch, given I fixed all the schema mismatches on this branch, however, when I try to merge it to master, I cannot and I get an error below:

[![Screenshot 2024-07-19 at 12.09.39](https://canada1.discourse-cdn.com/palantir/original/1X/0005e931c0d3053f04021024ec951cc4744504bb.png)Screenshot 2024-07-19 at 12.09.39757×59 7.35 KB](https://canada1.discourse-cdn.com/palantir/original/1X/0005e931c0d3053f04021024ec951cc4744504bb.png)

How can I force my changes on the master branch? I’m aware it won’t be deployable immediately, but I can fix the schema mismatches on the branch later.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-19T12:51:16.438Z updated=2024-07-19T12:51:16.438Z -->

Hey just to clarify are some of the inputs in your pipeline builder file also outputs in the same file? Right now we don’t have a way to force merge on a protected branch. What happens when you try to click Fix schemas on the above?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-22T14:22:49.188Z updated=2024-07-22T14:22:49.188Z -->

Yup, exactly. Since it’s a longer pipeline, we’re splitting it into stages, where we save into a dataset after each of this stage, but then right after, we import the dataset and continue the transformations on top of it. (ideally, the checkpoints would also save into a dataset, so we wouldn’t need to do this)

For this reason, it’s hard to fix the schema. Since on the branch our whole pipeline works well, but on master, the parts that are after one of the “checkpoints” depend on the new schema but are served an old dataset which doesn’t have it.

How I went around it was I copied each stage one by one from the branch to master, deployed it so it creates a new dataset with the correct schema, and then copied the next stage over.
