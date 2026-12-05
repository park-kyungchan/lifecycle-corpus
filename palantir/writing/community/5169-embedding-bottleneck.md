---
title: "Embedding Bottleneck"
source_url: "https://community.palantir.com/t/5169"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-10-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "74145aea5dc74b1e249e376b48ee14eebd94bbb4882a703b489668daae45e7ca"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 6 regular posts); usernames omitted."
---
# Embedding Bottleneck

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-10-03T16:40:03.901Z updated=2025-10-03T16:40:03.901Z -->

I’m working on an entity resolution pipeline to resolve parts across a business. I have ~5 million parts and their descriptions. My plan is to use embeddings + cosine similarity to group parts, but I’m concerned about the compute/time cost of embedding all 5 million descriptions. I’m already planning to use ANN search to minimize pairwise comparisons after embedding, but the initial embedding step itself seems quite computationally expensive.

Does anyone have ideas for making this  embedding process more efficient/less computationally expensive? Much appreciated!

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-10-06T15:41:09.640Z updated=2025-10-06T15:41:09.640Z -->

Thank you everyone for the advice!

For now, I am trying to run the embedding process once in pipeline builder, and then I wrote a transform that uses ANN (Spark LSH) to generate what materials should be considered as identical. Since there shouldn’t be too many new entries to the dataset, the one time embeddings cost should hopefully be reasonable.

If I run into any bottlenecks or issues with this, I will definitely explore these other options further!

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2025-10-06T15:42:53.622Z updated=2025-10-06T15:42:53.622Z -->

This definitely seems really promising as well. I am trying to stay within Foundry for now but will definitely explore this route if necessary.

Thank you
