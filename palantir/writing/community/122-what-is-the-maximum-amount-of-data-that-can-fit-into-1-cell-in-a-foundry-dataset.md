---
title: "What is the maximum amount of data that can fit into 1 cell in a Foundry dataset?"
source_url: "https://community.palantir.com/t/122"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-18"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "08a628847f8fd4f2d2ed99ca2f5e886a7d40a23d4f95c61ed4b40809f7f6b766"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (7 of 7 regular posts); usernames omitted."
---
# What is the maximum amount of data that can fit into 1 cell in a Foundry dataset?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-04-18T13:41:25.566Z updated=2024-06-12T16:34:18.581Z -->

I have a dataset that is a response from an api call with all the data dropped into 1 cell in a Foundry dataset. I see the frontend will truncate the data, but it is still there. I’m wondering is data ever just dropped when the scale gets too big? And if so, what is the limit where it’ll start dropping data in a cell?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-04-22T20:49:15.868Z updated=2024-04-22T20:50:51.943Z -->

I’m not sure there is a limit. However, if you’re going to process the results with spark, you might see poor performance or OOM an executor.

I doubt you’ll be joining the raw data to anything, but if you did, shuffling such large rows across executors will take longer than expected. If the rows are large enough, even reading the dataset as a spark dataframe could cause your build to fail with an OOM’d executor.

A better way to store the raw JSON responses might be to [write them to unstructured files](https://www.palantir.com/docs/foundry/transforms-python/unstructured-files/) instead of creating and saving a dataframe, which will generate tabular parquet files.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-04-22T21:56:45.028Z updated=2024-04-22T21:56:45.028Z -->

Thanks. So in theory, would the limit be some Spark limit then? Like a limit on the size an executor could be?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-04-22T22:39:24.290Z updated=2024-04-22T22:39:24.290Z -->

Effectively, yes. But that limit would be up there with the limit on the total size of the dataset anyway. And you could in that case get around the limit by adding executor memory.

But in most situations if your response is very large it’s going to be easier to save it to a regular file instead of through a spark dataframe.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-04-22T22:59:48.829Z updated=2024-04-22T23:01:08.690Z -->

Got it. Thanks. How would we know if/when we’re reaching the limit? Would our executors start to fail? Like what would be the first sign we need to change things (i.e. flip to saving things as a regular file)?

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2024-04-23T19:43:07.946Z updated=2024-04-23T19:43:07.946Z -->

Should see your builds start to fail with executor not reachable due to OOMs once you hit that limit. Before that you’ll likely see performance degradation, especially in joins since network shuffles will be expensive.

---

<!-- post 7 group=Palantirians admin=False moderator=False created=2024-04-24T01:36:58.465Z updated=2024-04-24T01:36:58.465Z -->

Ok thanks. That all makes sense.
