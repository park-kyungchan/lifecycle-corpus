---
title: "Per-function ontology query compute usage attribution"
source_url: "https://community.palantir.com/t/4430"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c967a8e491f0b3b7a31ee087ef124f6f0e953b1b6cc91cc47e5b8c1a290715f7"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Per-function ontology query compute usage attribution

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-07-08T22:55:31.895Z updated=2025-07-08T22:55:31.895Z -->

When a function interacts with the Ontology, it can incur [Ontology query compute](https://www.palantir.com/docs/foundry/ontologies/query-compute-usage) usage, which is displayed in the [Resource Management](https://www.palantir.com/docs/foundry/resource-management/overview) application.

I have observed that the usage as shown in Resource Management isn’t attributed to individual function RIDs and versions, but rather to the code repository from which the function was published. This makes it difficult to determine which function is driving usage costs for repositories that contain multiple functions.

Is there any way to obtain this information at the granularity of the individual function? I also checked the contents of the [Granular Usage](https://www.palantir.com/docs/foundry/administration/internal-dataset-export#resource-management-granular-usage-data) dataset, but there as well, the finest level of granularity available was the repository RID.
