---
title: "Question about how UDF Batch Size"
source_url: "https://community.palantir.com/t/4871"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-08-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a8e7be80dc259db5fe5b6cbad7c79da81d4b633280972d619e97a89ffdad4948"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Question about how UDF Batch Size

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-08-26T19:35:48.051Z updated=2025-08-26T19:35:48.051Z -->

I have a question about the the “UDF batch size” input in the Advanced configuration. Is this number independent of # of executors? Or is it on a per executor basis? I’m hitting a Compute module in my UDF and want to get a better idea of the load being placed on the Compute Module by the pipeline.

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/1/10bea85249fdfdc41418b87a2ba59205482f716e.png)image298×167 6.96 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/10bea85249fdfdc41418b87a2ba59205482f716e.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-08-26T20:06:37.955Z updated=2025-08-26T20:07:09.194Z -->

The UDF batch size is independent of the number of executors. When a UDF is running in a pipeline, each executor has its own copy of a container which can run the UDF, so throughput (and therefore load on your compute module) should scale roughly linearly with the number of executors assuming your data is partitioned evenly.

The UDF batch size controls how many rows at a time each container will be sent when it is executing the UDF, and there is some performance overhead associated with each batch regardless of the number of rows. From that perspective, a larger batch size will increase both throughput and the load on your compute module, but it doesn’t scale linearly as it does with the number of executors.

In general, you will get significant performance and throughput improvements with a batch size larger than 1 (assuming your compute module can handle the load), but batch sizes larger than the current default of 64 tend to not produce significant improvements. Within that range, it can take some experimentation to find the setting that is optimal for your specific use case.
