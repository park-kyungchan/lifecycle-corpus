---
title: "Pipeline Builder with LLM for 1K+ rows"
source_url: "https://community.palantir.com/t/410"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a49b4c8b2c22801a437ce0d8637e55918fddfafd198e27b35df0bfbc67c2c2b9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 4 regular posts); usernames omitted."
---
# Pipeline Builder with LLM for 1K+ rows

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-11T10:04:34.797Z updated=2024-06-11T10:26:54.312Z -->

I am trying to use an LLM (Large Language Model) to find categories/keywords/embeddings for over 100K items in a pipeline, but running it all at once is too large. What is the most resource-efficient and risk-free way to run this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-11T10:11:49.496Z updated=2024-06-11T10:11:49.496Z -->

Hey, can you say more about why it’s “too large”, we’ve seen usage far greater than 1,000 rows before.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-12-04T01:32:03.778Z updated=2024-12-04T01:32:03.778Z -->

Hey @user if this is a still a problem you can select the “skip recomputing rows” option and run your pipeline in increments on your input data.

[![Screenshot 2024-12-03 at 8.28.38 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/a1e670d0e431bb00f5395791bd8adafa24a4ae81_2_690x231.png)Screenshot 2024-12-03 at 8.28.38 PM1186×398 24.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/a1e670d0e431bb00f5395791bd8adafa24a4ae81.png)

You can read more about it here: https://www.palantir.com/docs/foundry/pipeline-builder/pipeline-builder-llm/#skip-computing-already-processed-rows
