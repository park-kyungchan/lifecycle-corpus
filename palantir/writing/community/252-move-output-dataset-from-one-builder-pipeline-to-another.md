---
title: "Move Output Dataset From One Builder Pipeline To Another"
source_url: "https://community.palantir.com/t/252"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "80bddfa76eb0da44235c653ff18e2590b1a62c86d2088c5e918d0a99b4baaf35"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Move Output Dataset From One Builder Pipeline To Another

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-21T19:52:18.562Z updated=2024-05-21T19:52:18.562Z -->

Is there an easy way to migrate an output dataset from one builder pipeline to another. basically i have a pipeline that produces a dataset, and i want to instead move that transformation to a different pipeline without creating a new output dataset

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-21T19:55:51.934Z updated=2024-05-21T19:55:51.934Z -->

There is! In your new Builder file, if you navigate to your “Pipeline Outputs” tab, then create a new dataset, in the output definition there is an ellipses in the top right - in this menu is the “Overwrite dataset” button that will allow you to take your existing pipeline logic and write it to an existing dataset. If the other dataset is backed by another Pipeline Builder file like in your case, then Builder will automagically handle all of the plumbing for you. If the other dataset is backed by another Foundry dataset generation tool, like Code Repositories or Code Workbook, you’ll need to first delete the Job Spec in the details tab of that dataset before you overwrite it from Builder
