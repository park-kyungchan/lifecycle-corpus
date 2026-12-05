---
title: "Store Pipeline Builder dataset into different project"
source_url: "https://community.palantir.com/t/157"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-25"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "55bdaa1c2206147660bbe52c5ae71cf188e0ee261f93957a6dc20805e1d61b72"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Store Pipeline Builder dataset into different project

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-04-25T12:35:36.946Z updated=2024-04-25T12:35:36.946Z -->

Can I store a pipeline builder output dataset into project B if the pipeline lives in project A?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-04-25T13:18:25.330Z updated=2024-04-25T13:18:25.330Z -->

No, a pipeline’s outputs must be in the same project as the pipeline itself. However, you can use datasets from one project in another project using a project import. If you add a dataset from a different project to a pipeline, when you go to deploy, you will be prompted to do the project import.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-04-25T13:29:45.661Z updated=2024-04-25T13:29:45.661Z -->

Thanks for confirming this. The “add reference” idea you’re suggesting works if I want to use the dataset in a pipeline in project B but doesn’t work if e.g. I want to provide a folder with a bunch of datasets to an end user (who are not supposed to see the logic behind it from project A).

I guess there’s a way to e.g. lock away the logic in project A via markings or use a Foundry View that I store in project B of project A’s dataset.

---

<!-- post 4 group=Palantirians admin=True moderator=False created=2024-04-25T16:20:51.615Z updated=2024-04-25T16:20:51.615Z -->

Foundry Views are almost certainly the right solution to that problem!
