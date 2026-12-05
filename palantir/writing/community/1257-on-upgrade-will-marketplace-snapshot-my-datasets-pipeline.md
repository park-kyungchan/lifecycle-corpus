---
title: "On upgrade, will Marketplace snapshot my datasets/pipeline?"
source_url: "https://community.palantir.com/t/1257"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6b42a29218edf4f71f449a1408e3ae56900c7df8365ae62236c216c14e0fb849"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# On upgrade, will Marketplace snapshot my datasets/pipeline?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-09-11T07:12:49.872Z updated=2024-09-12T15:08:42.207Z -->

I have a pipeline, which is split across multiple products in Marketplace.

The product 1 includes the cleaning transforms.

The product 2 includes the pre-ontology transforms.

The product 3 includes the ontology itself and the applications.

When I upgrade product 1 and deploy the newer version of product 1 on an existing installation, I saw a case where a snapshot was propagated through my pipeline.

Is it possible to control this behavior ? Is it possible to deploy while keeping it incremental ? Is this behavior expected ? Under which conditions does the pipeline snapshots on deploy ?
