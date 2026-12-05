---
title: "Bulk enable branch protection and code approval for Code Repos and Pipeline Builder"
source_url: "https://community.palantir.com/t/3757"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "88ac48f5bc5233bbc971922249b5e09494d31a5d45ab352ca08437c5f1010be2"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 5 regular posts); usernames omitted."
---
# Bulk enable branch protection and code approval for Code Repos and Pipeline Builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-05-01T23:56:21.937Z updated=2025-05-01T23:56:21.937Z -->

Is it possible to bulk enable branch protection and code review approval strategies for a set of resources (or all Pipeline Builders and Code Repos) on the stack?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-05-02T16:17:25.354Z updated=2025-05-02T16:17:25.354Z -->

Chiming in from the Pipeline Builder side, there’s an option in Control Panel to automatically enable branch protection under Pipeline Builder:

[![Screenshot 2025-05-02 at 12.17.01 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/1/1033fe12b6cbe1b1afcff0abc4774c59d77d6b47_2_690x138.png)Screenshot 2025-05-02 at 12.17.01 PM3446×690 182 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/1033fe12b6cbe1b1afcff0abc4774c59d77d6b47.png)

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-05-12T10:57:22.500Z updated=2025-05-12T10:57:22.500Z -->

From the Foundry Branching side: we are looking into project-level approval policies, coupled with the ability to opt into project-level protection. In practice this means that you can define an approval policy at the level of a project, and you can pick the code repos/builder pipelines within that project that will follow this approval policy.

The first resources we are going to support are Workshop and Ontology resources (work is ongoing - expected sometime in the second half of the year).  We’ll be moving towards code repos and builder pipelines at a later stage.
