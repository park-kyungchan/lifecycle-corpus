---
title: "Inconsistent Answers from LLM Blocks"
source_url: "https://community.palantir.com/t/1210"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2fc2be0cb923e8d2e14346e0bd6b2a6aba9a6e6c7c602a6e025fa04ac7d87ae0"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Inconsistent Answers from LLM Blocks

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-09-03T18:42:20.857Z updated=2024-09-03T18:42:20.857Z -->

hello! just had a couple questions about the LLM Block’s Entity Extraction functionality. I noticed that about 1/3 of the responses error out with `Cannot coerce to provided type` was just wondering:

1. Whether this is due to how the response from the LLM is being parsed in the back end to provide the desired struct?

2. Whether there’s anything we can do on our end to sort of mitigate this/give us a higher percentage of extractions/valid responses from the LLM?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-09-03T19:59:48.647Z updated=2024-09-03T19:59:48.647Z -->

Hi!

1. Yep, this is due to the response from the LLM being non-conforming to the provided output type.

2. Will have to look at some sample input-output data there, but the general advice is to break the LLM node into multiple nodes if the output type is too wide or deep. Adding a few examples in the system prompt should help too.
