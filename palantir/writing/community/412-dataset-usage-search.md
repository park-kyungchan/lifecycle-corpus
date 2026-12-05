---
title: "Dataset Usage Search"
source_url: "https://community.palantir.com/t/412"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8dee2646f25b50b3cacfcc5dfe60dec408c1583b698efd3c42adb1c06a7f89a5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 5 regular posts); usernames omitted."
---
# Dataset Usage Search

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-11T10:15:15.802Z updated=2024-06-11T10:15:15.802Z -->

I’d like to know where a certain dataset is being employed and get insights into its users and connected applications. Can you guide me on how and where to find this information? I want to see which repository, builder, applications are using the dataset.

---

<!-- post 2 group=Palantirians admin=True moderator=False created=2024-06-11T12:33:11.885Z updated=2024-06-11T12:33:11.885Z -->

Hey @user  - isn’t this just the Lineage view for you? What’s missing from that? You can just expand to the right and you’ll see any downstream transforms and any applications using the Ontology?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-11T23:58:02.605Z updated=2024-06-11T23:58:02.605Z -->

I’m aware of and using data lineage to understand the relationships and connections of the specific dataset in question.

I’m curious if there is a way to check the history of the last usage of a specific dataset, such as the date when it was last used, excluding the scheduled update dates.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-06-27T15:40:00.845Z updated=2024-06-27T15:40:00.845Z -->

You could try to do a pipeline on top of [audit-2 export](https://www.palantir.com/docs/foundry/security/audit-logs-overview/#audit-export-to-foundry) dataset.
