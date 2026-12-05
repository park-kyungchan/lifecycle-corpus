---
title: "Prepare geometry in code repos"
source_url: "https://community.palantir.com/t/1469"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6bb227a9f1f5fd599dab60dcd40cc49262e1c79ae6838d3bc24be271cda56b0d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Prepare geometry in code repos

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-07T14:50:25.545Z updated=2024-10-07T14:50:25.545Z -->

I have a use case where I need to use External Transforms and also want to prepare the returned geometry for proper object storage. Pipeline builder has [an expression](https://www.palantir.com/docs/foundry/pipeline-builder/functions-index/#prepare-geometry) that will work, but since I’m using External transforms I’d love to keep it in the same transform. is there any exposed api that can assist with this normalization?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-07T15:37:12.004Z updated=2024-10-07T15:37:12.004Z -->

You could look into `shapely` (https://shapely.readthedocs.io/en/stable/manual.html) or Foundry’s [`geospatial-tools`](https://www.palantir.com/docs/foundry/geospatial/vector_data_in_transforms/#cleaning-geospatial-data) library, but I think it would be simpler to go with Pipeline Builder and only use your External transform for data ingestion.
