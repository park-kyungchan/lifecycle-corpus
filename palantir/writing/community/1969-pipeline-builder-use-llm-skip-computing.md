---
title: "Pipeline Builder Use LLM Skip Computing"
source_url: "https://community.palantir.com/t/1969"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "837e05b412156c6b73ce0bb08e507b53b951b5397472d2b993b6183f0e53a659"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Pipeline Builder Use LLM Skip Computing

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-11-22T04:37:10.290Z updated=2024-11-22T04:37:10.290Z -->

How does the [Skip Computing Already Processed Rows](https://www.palantir.com/docs/foundry/pipeline-builder/pipeline-builder-llm/#skip-computing-already-processed-rows) handle rows that were rate limited?

For example, take a case where I processed 10 rows, and 5 were rate limited. If I have this setting on and then rebuild, will it now attempt to process those 5 rows or will it skip them?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-22T05:55:46.119Z updated=2024-11-22T05:55:46.119Z -->

It will re-attempt to process those 5 rows! Our cache won’t keep track of any rows that error-ed or are null

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2024-11-22T15:08:46.753Z updated=2024-11-22T15:08:46.753Z -->

@user Is there a way to get insight into this re-run?

When I click build from the dataset view (force-build) the build runs for about two minutes (which seems very short) and the number of nulls does not change.

[![Screenshot 2024-11-22 at 10.07.24 AM](https://canada1.discourse-cdn.com/palantir/optimized/2X/2/223db36ad3461fa35eeb16b313fd7d7124a4d178_2_690x202.png)Screenshot 2024-11-22 at 10.07.24 AM2576×756 50.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/2/223db36ad3461fa35eeb16b313fd7d7124a4d178.png)

)

[![Screenshot 2024-11-22 at 10.06.23 AM](https://canada1.discourse-cdn.com/palantir/optimized/2X/b/bf8d6c0ae0f2119d85cf3b1d32b1203d1f86811e_2_690x141.png)Screenshot 2024-11-22 at 10.06.23 AM2246×462 37.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/bf8d6c0ae0f2119d85cf3b1d32b1203d1f86811e.png)

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-11-22T20:03:21.617Z updated=2024-11-22T20:03:21.617Z -->

Hey! We’re actually currently working on getting our build metrics to have more details re token usage and other things that may help with llm runs. Unfortunately it’s not quite ready yet so I think the best path here would be to see what the errors are (if you toggle the show errors option in your LLM node)
