---
title: "Workaround for template not supporting transform semantic version"
source_url: "https://community.palantir.com/t/2074"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "4d9d82a6d043ba38712e287f42227f1de02fb64eac4a67632f32fe274767dc96"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Workaround for template not supporting transform semantic version

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-12-02T22:56:49.736Z updated=2024-12-03T10:10:24.593Z -->

Hey team!

Semantic versioning is not supported by templates, meaning that transforms are forced into snapshot modes after a template deployment if a transform has a semantic version > 1. I have been trying to read from the output in snapshot mode and try to union that with the input and replace the output dataset by the result of the union but it looks like reading from the output in snapshot mode is not supported, I have been trying

```
previous_output_df = output_df.dataframe('current', schema=schema_test)
previous_output_df = output_df.dataframe('previous', schema=schema_test) 

```

but previous_output_df.isEmpty() is always True. Does anyone using templates and semantic versioning in your transforms have a good way around this? It seems that reading from the output in a Java transform is allowed but not in a Python transform

Thanks!!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-03T10:26:42.054Z updated=2024-12-03T10:26:42.054Z -->

It’s generally preferred to use marketplace if possible, but I assume it’s not compatible with your usecase.

It is generally better to avoid using semantic version for handling snapshots in a templated pipeline. Instead, try using an empty snapshot trigger dataset as an input, which you can build to force a snapshot downstream. This allows you to avoid the limitation in templates and not have to encode complex logic into the pipeline. It also lets you independently snapshot installations instead of having to cut a new version. You should restrict permissions on this dataset so that it doesn’t get accidentally built regularly.
