---
title: "Transforms for pipeline builder"
source_url: "https://community.palantir.com/t/4755"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-08-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "67dbfbdf45f2e4ce2debdf12e603c173a246c9be673edab08bc7a8382b336eef"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# Transforms for pipeline builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-08-12T16:42:32.315Z updated=2025-08-12T16:43:08.357Z -->

Is it possible to build a pyspark transform with an empty input/output so that it can be used with any dataset nodes in pipeline builder?

for reference, I’m using [this code](https://www.palantir.com/docs/foundry/building-pipelines/infer-schema) to infer schema on an unstructured dataset (from file upload) but if I don’t specify a hardcoded dataset for input/output, the transform doesn’t build. I tried writing it as a Python function instead, but don’t think the infer schema functionality is supported. Having trouble finding documentation on if using an UDF is even possible with the type of transform I’m using.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-08-12T19:43:07.731Z updated=2025-08-12T19:43:07.731Z -->

I have a unstructured dataset from a file upload that will have new files pushed each day. I want to be able to automatically apply schema, preferably as the first step of a pipeline builder.
