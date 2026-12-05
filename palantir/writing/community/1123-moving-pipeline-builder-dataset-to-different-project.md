---
title: "Moving Pipeline Builder Dataset to Different Project"
source_url: "https://community.palantir.com/t/1123"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "86f72fcdecc25c276aa49431e2371d92875a35cc797dbbedc55c32c9e8b8a12e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Moving Pipeline Builder Dataset to Different Project

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-23T12:23:45.843Z updated=2024-08-23T12:23:45.843Z -->

is there a way in builder to output a transform to an existing dataset? I basically want to mimic what you can do in code repos where you can delete the job spec of a dataset and move it to a different repository in a different project? I found [this](https://community.palantir.com/t/move-output-dataset-from-one-builder-pipeline-to-another/252) which seems to work if they’re in the same project, but I need to do this across projects

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-23T15:25:15.155Z updated=2024-08-23T17:05:33.870Z -->

This is not supported currently – builds submitted by Pipeline Builder are project-scoped, which provides greater control over permissioning within your build. A necessary constraint of this is that all outputs must be in the same project as your pipeline.
