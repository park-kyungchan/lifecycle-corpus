---
title: "Can UDFs in pipeline builder return null?"
source_url: "https://community.palantir.com/t/1116"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "00a2bf95d8cf552a2aa26626b3e45072f19d6e81469d9843f8cd8f6868c08c7f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Can UDFs in pipeline builder return null?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-22T10:15:09.599Z updated=2024-08-22T10:15:09.599Z -->

I am trying to create a UDF which outputs a string and I want to make it so that if the input is None, the return can also be None. How do I do this in a UDF?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-22T22:15:16.742Z updated=2024-08-22T22:15:33.550Z -->

In Java UDFs you can define a field in your output schema as nulalble:

https://www.palantir.com/docs/foundry/transforms-java/user-defined-functions/#schema-definition-yaml

I also believe Python functions in Pipeline Builder (which I assume you are using) should be able to take nullable inputs and output None.

[functions](/tag/functions) and [python-functions](/tag/python-functions) are likely useful tags for this post as well!
