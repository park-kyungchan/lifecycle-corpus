---
title: "GPU resource allocation on sidecar transforms"
source_url: "https://community.palantir.com/t/6748"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-06-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8733cccb924c191a063944f537900e6c55f82b9a2165f94f023c4caceb466f01"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# GPU resource allocation on sidecar transforms

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2026-06-09T16:50:05.987Z updated=2026-06-09T16:50:05.987Z -->

I have a sidecar transform that needs to use a GPU. How should I configure the resources?

1. 

`@sidecar(image="my-compute-module", tag="0.0.1", volumes=[Volume("shared")], resource_profile="LARGE_CPU_LARGE_MEMORY_GPU_ENABLED")`

2. 

`@configure(["NUM_EXECUTORS_1", "EXECUTOR_GPU_ENABLED", "EXECUTOR_GPUS_1"])`

3. 

both?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2026-06-16T16:54:55.625Z updated=2026-06-16T16:54:55.625Z -->

1. @sidecar(image=“my-compute-module”, tag=“0.0.1”, volumes=[Volume(“shared”)], resource_profile=“LARGE_CPU_LARGE_MEMORY_GPU_ENABLED”)

Found the answer - in my case I only needed option 1

`@sidecar(image="my-compute-module", tag="0.0.1", volumes=[Volume("shared")], resource_profile="LARGE_CPU_LARGE_MEMORY_GPU_ENABLED")`

The executor itself doesn’t need a GPU, only the sidecar does
