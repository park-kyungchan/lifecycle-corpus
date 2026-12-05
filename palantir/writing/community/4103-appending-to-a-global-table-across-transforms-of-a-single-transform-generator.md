---
title: "Appending to a global table across transforms of a single transform generator"
source_url: "https://community.palantir.com/t/4103"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "79eecb13775deb66c303114db069692283b0e4510ca191370c926737a4063c32"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Appending to a global table across transforms of a single transform generator

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-06-04T20:21:03.615Z updated=2025-06-04T20:21:03.615Z -->

Hi I’m trying to combine incremental functionality with non-incremental in a code repo, and unsure how to approach this task. I’d like advice on implementing a series of transforms within a transform generator that outputs a new transformed output dataset for each input dataset, yet also have a single lookup dataset that gets appended to in each transform and is output in an incremental fashion (starting with a new dataset at the beginning of the loop of transforms yet is appended to with each transform)

caveats:

- you can’t have multiple transforms writing to the same dataset (and thus even attempting to use incremental decorators won’t work here)

- using **inputs to bring in multiple input to a single transform and process all the files would be difficult to avoid OOMs as the datasets are billions of rows
