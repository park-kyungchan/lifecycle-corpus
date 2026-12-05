---
title: "Cached LLM results aren't getting reset after moving a pipeline"
source_url: "https://community.palantir.com/t/5498"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-11-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "1b9d52ca848b1c4088137bfb0c27d7d89e65c8d11e92effd683cbae03222cf8d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Cached LLM results aren't getting reset after moving a pipeline

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-11-21T05:03:14.564Z updated=2025-11-21T05:07:15.737Z -->

I’ve split out a transform from a large pipeline into a smaller one. The transform had 3 cached LLM blocks that I’m trying to “sever” from the existing cache. Whatever I do, I can’t seem to fix these deployment errors!

I’ve tried a few things to no avail:

- Run the new pipeline once without caching (to see if that’d reset things);

- Deployed the old pipeline after deleting a board’s cached results;

- Recreated the LLM nodes in the new pipeline (i.e., not just copying and pasting);

- Changed the names of the output columns (in the transforms);

- Adjusted the LLM prompt and settings and saving the pipeline.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/7/7dca43c2ce72bb1b9b1fd50282f0f9e9a5d978e0_2_250x250.png)image656×656 30.2 KB](https://canada1.discourse-cdn.com/palantir/original/2X/7/7dca43c2ce72bb1b9b1fd50282f0f9e9a5d978e0.png)

How does the LLM cache actually link to a transform board? And how do I sever/reset it so I can build my new pipeline?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-11-21T05:28:09.021Z updated=2025-11-21T05:28:09.021Z -->

Interesting… even though the two outputs of my new transform appeared to be in the same group, checking them off together + applying a profile to them (the same as the default profile) eliminated the errors. So it seems like it was an issue with the grouping, not with a conflicting/preexisting cache.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-11-21T19:53:03.093Z updated=2025-11-21T19:53:03.093Z -->

Was the first group a custom group or was it the default grouping? The default grouping is actually having every output in it’s own individual group

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-11-21T20:21:02.137Z updated=2025-11-21T20:21:02.137Z -->

Correct! Everything was in the default group to start out, and moving them to a group fixed the problem. (But this was also a bit confusing, since if the 3 cached results are hidden datasets behind the 1 visible dataset, it seems like those 4 should be in a single group by default.)
