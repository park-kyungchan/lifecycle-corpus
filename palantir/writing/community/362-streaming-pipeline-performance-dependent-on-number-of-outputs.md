---
title: "Streaming Pipeline Performance Dependent on Number of Outputs?"
source_url: "https://community.palantir.com/t/362"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "5305fa427a46319c1462a208b4ab6583b33b2df95698d8ca9a173da13ce79b77"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Streaming Pipeline Performance Dependent on Number of Outputs?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-05T13:57:26.717Z updated=2024-06-05T13:57:26.717Z -->

Hi Folks,

I’m trying to understand the influence the number of streaming outputs I have in a single streaming pipeline has on overall streaming performance/latency for each output.

For example, let’s say I have three different streaming outputs in the same pipeline builder which do not share any logic (i.e the individual pipelines for each individual output do not share any builder boards). If one of the outputs gets updated at a much higher frequency than the other two, is it possible that it’s updates “crowd out” the new events for the two slower updating outputs since they all share the same streaming queue (from my incomplete understanding)?

My current build resource profile is small and I would like to keep it to that.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-05T16:57:22.108Z updated=2024-06-05T16:57:22.108Z -->

When setting your build resource profile, that applies to the entire pipeline. Thus, if you have multiple different streaming outputs, they will all be sharing the same resources specified by your profile, and if you have a very “active” stream that has a higher throughput, it may consume more resources than the less active streams. Notably, this resource contention is not because the outputs all share the same streaming queue, but rather because the amount of resources configured is fixed across the pipeline. The only way to truly isolate a higher-throughput pipeline from other pipelines is to create it separately as a new resource, this way you can more finely tune the resources necessary for each pipeline.
