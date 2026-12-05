---
title: "What are the default limits to respect when using AIP Orchestrator in Code Repository?"
source_url: "https://community.palantir.com/t/614"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "cdd6644d2584981cc702d0b71fe425a21adf8db65007fba979613d6d29a99ee1"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# What are the default limits to respect when using AIP Orchestrator in Code Repository?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-07-03T06:37:31.338Z updated=2024-07-03T06:37:31.338Z -->

I’m following the docs to produce embeddings in a pro-code way (as an alternative to use Pipeline builder, which supports creating embeddings with in a no-code transform).

When I follow [the docs](https://www.palantir.com/docs/foundry/transforms-python/aip-orchestrators/#embeddings-example), the limit that are present in the examples are:

```
RATE_LIMIT_PER_MIN = 100 
TOKEN_LIMIT_PER_MIN = 50000

```

Can those limit be raised ? Be changed ? If I were to reimplement the logic without using an orchestrator, do I need to comply with those limits ?
