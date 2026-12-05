---
title: "Function Backed Actions in Python"
source_url: "https://community.palantir.com/t/448"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9511aace8938e6b9be68e4e239ba2eca24ebd0b93917b53daabd76fa9b7416fc"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (5 of 6 regular posts); usernames omitted."
---
# Function Backed Actions in Python

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-17T16:41:00.572Z updated=2024-06-17T16:41:00.572Z -->

Hi, I’m sort of new-ish to Palantir/Foundry…learning about function backed actions. The documentation mentions writing type script functions in code repository, publishing it and tying it to an action.Because there is no mention of writing this function in python in the doc, I’m wondering if this is not advised? What is the advantage of using type script vs python in this case?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-17T17:14:06.812Z updated=2024-06-17T20:45:50.404Z -->

Hi,

Ontology Edit Functions are currently only supported for typescript functions. See https://www.palantir.com/docs/foundry/functions/edits-overview/

Python functions do not support function backed actions yet and we will update the release notes when this functionality exists!

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-06-17T23:56:19.821Z updated=2024-06-17T23:56:19.821Z -->

Oh gotcha… I didn’t know. Thanks!

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-06-18T00:01:26.885Z updated=2024-06-18T00:01:26.885Z -->

Good to know! Thank you!

---

<!-- post 7 group=Palantirians admin=False moderator=False created=2024-12-09T16:20:20.708Z updated=2024-12-09T16:21:10.271Z -->

Function-backed actions are now supported in Python! See the [documentation](https://www.palantir.com/docs/foundry/functions/python-ontology-edits/) for how to configure them.
