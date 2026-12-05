---
title: "Pipeline Builder unexpected row count behavior"
source_url: "https://community.palantir.com/t/2627"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0801814b918f06c5c3adcc603ec1ad113ac7fb9bdc3eca2f593819a5939c666b"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (8 of 8 regular posts); usernames omitted."
---
# Pipeline Builder unexpected row count behavior

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-23T21:53:14.032Z updated=2025-01-24T14:56:11.723Z -->

Hey!

I’m seeing strange behavior in one of my pipelines. I have a fork in my transform path where I separate “valid” and “invalid” rows based on a bool column. Before the fork, there are 1K rows. After the fork, “valid” has 952 rows and “invalid” has 56 rows (952 + 56 = **not 1000** )

Additional notes:

- I first noticed this because the final output of the pipeline, the union of these forks, has more rows than expected. The numbers above are checked from the intermediate output datasets

- the is_valid column is produced by a python UDF in the *parse response struct* transform

Attaching screenshots showing the forked path and the filter block

[![Screenshot 2025-01-23 at 3.17.47 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/e/e67c547241a5bf3b44f93f55f968fd78667f45e9_2_690x368.png)Screenshot 2025-01-23 at 3.17.47 PM1660×886 46.2 KB](https://canada1.discourse-cdn.com/palantir/original/2X/e/e67c547241a5bf3b44f93f55f968fd78667f45e9.png)

[![Screenshot 2025-01-23 at 3.25.59 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/5/551566e3cbf14b7bd1541579e057315108abdfe2_2_690x220.png)Screenshot 2025-01-23 at 3.25.59 PM1478×472 32.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/5/551566e3cbf14b7bd1541579e057315108abdfe2.png).

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-01-23T22:03:13.932Z updated=2025-01-23T22:03:13.932Z -->

Hey @user , thanks for your post!

Have you tried checkpointing the LLM node or the “parse response struct” transform node? Uncheckpointed, there’s no guarantee that each of your outputs is getting the same LLM results because each may run its own upstream. By checkpointing, you guarantee everything downstream (in the same job group) will get the same set of computed results.

Checkpointing is especially important when dealing with nondeterminism. In your case, any part of the LLM result is being used to partition your rows could explain the unexpected row count.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-01-23T22:16:24.092Z updated=2025-01-23T22:16:24.092Z -->

Hi @user, thanks for the quick response. I will try the checkpointing and update here. I would like to know if checkpointing is relevant in the case where I first observed the issue - where there is only one output? I ran the pipeline which unions together the forked logic paths (to the right in the screenshot) and the output produced >1K rows, with duplicate pks appearing. The added outputs are solely for my debugging.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-01-24T17:18:29.534Z updated=2025-01-24T17:20:39.439Z -->

@user My pipeline is incremental, so I can’t use checkpoints it seems. Understanding that the individual outputs might rerun the nondeterministic parts of the pipeline, this still wouldn’t explain why I am seeing duplicate and

missing PKs in the final output?

Is it correct that the final output would not recompute intermediate nodes? For example below, LLM block would only be computed once.

[![Screenshot 2025-01-24 at 10.20.09 AM](https://canada1.discourse-cdn.com/palantir/original/2X/5/55a1984fe74ab4929c969bb97acf8636f7421eeb.png)Screenshot 2025-01-24 at 10.20.09 AM800×158 5.38 KB](https://canada1.discourse-cdn.com/palantir/original/2X/5/55a1984fe74ab4929c969bb97acf8636f7421eeb.png)

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2025-01-24T18:24:55.459Z updated=2025-01-24T18:26:37.188Z -->

Hi @user, despite the LLM node being a single parent to multiple children on the graph, it may be recomputed for each output “child”. This is because each output dataset may be built independently of each other.

However, if you only have (or care about) *one output*, this shouldn’t matter. You may just see discrepancies between other output datasets.

In your case, it seems the number of rows before and after the filter block should be equal. However, if you’re judging that the number of rows before and after the filter block are not equal because of intermediate output datasets… your analysis may be influenced by non-determinism.

I hope that makes sense! Let me know which (if any) of the above options apply.

---

<!-- post 7 group=Palantirians admin=False moderator=False created=2025-01-24T18:34:27.462Z updated=2025-01-24T18:34:27.462Z -->

Hey @user

The discrepancy was noticed based on the output as shown in my diagram. the convergence of the forks is a union (not included in diagram). In that output, I am seeing strange behavior including duplicate pks and missing pks. I’m thinking this could be a result of the partitioning possibly? Let me know what you think about this theory. I’m re-running a test now with enforced partitions on the filter column to see if that helps.

---

<!-- post 8 group=Palantirians admin=False moderator=False created=2025-01-24T19:03:50.810Z updated=2025-01-24T19:03:50.810Z -->

Hey. To be honest, I’m not quite certain how partitioning could affect this.

One other thing just to check off. Do you have any null values in your boolean column? If you’re filtering for “true” or “false”, you may be inadvertently filtering out null rows.

---

<!-- post 9 group=Palantirians admin=False moderator=False created=2025-01-24T20:27:21.922Z updated=2025-01-24T20:27:21.922Z -->

All values are either true or false in the filter column
