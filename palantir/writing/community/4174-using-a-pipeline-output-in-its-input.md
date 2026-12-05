---
title: "Using a pipeline output in its input"
source_url: "https://community.palantir.com/t/4174"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b6c6082fede0e67dcdc36b638b653a8702537d955a18af3935d09bbd43d27194"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Using a pipeline output in its input

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-06-10T14:26:45.351Z updated=2025-06-10T14:26:45.351Z -->

Hey team,

When building pipelines, I often find the need to use a pipeline’s output as an input as well. Something like:

Inputs

Dataset B, Dataset A (Last outputted Version) → Some Transformation → Dataset A

Via code repos, you can do this by writing incremental transforms. I am wondering if there is a recommended way to do something similar in Pipeline Builder.

Thank you!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-06-10T14:51:26.418Z updated=2025-06-10T14:51:26.418Z -->

Hi @user we’re currently working on being able to output checkpoints as materialized outputs. This would only output the most recent transaction (so for an incremental output this would only show the latest rows that were appended, but for a snapshot this would be the entire dataset) Would this meet your needs here or could you tell us more about your usecase?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-06-10T14:54:36.188Z updated=2025-06-10T14:54:36.188Z -->

Thank you @user, this is exactly what I am looking for!
