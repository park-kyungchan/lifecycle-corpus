---
title: "Combining Organization Markings"
source_url: "https://community.palantir.com/t/648"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "20a13a75495800ae7b64a25de9508ba7747b5e93047762a8dae316b6b147cae7"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Combining Organization Markings

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-08T16:01:34.163Z updated=2024-07-08T16:01:34.163Z -->

Let’s say in my Foundry enrollment I have two organizations - A and B. I also have 3 projects:

- Project A - Only organization A is added to it

- Project B - Only organization B is added to it

- Project C - Both organizations A and B are added to it

Now let’s say in Project C I join datasets from Project A and Project B into a single output dataset. Would a user looking at the output dataset need **either** or **both** organizations A and B to be able to see the data?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-08T17:58:10.491Z updated=2024-07-08T17:58:51.866Z -->

You will need **both** organizations A and B to be able to see the data. Otherwise, you will need to `stop_requiring` the markings of both inputs to the transformation that joins the datasets into Project C. This will allow the output dataset to inherit the disjunctive markings of Project C, which allows access from Organization A *or* B. Organization markings, despite being disjunctive within an individual project, propagate along data lineages just like markings, and you need access to **all** input datasets to view an output dataset, regardless of which project the output dataset resides within.

See [this example](https://www.palantir.com/docs/foundry/security/cross-organization-collaboration/#creating-a-shared-project) on creating a shared project across 2 organizations. Note [this section related to removing inherited organizations](https://www.palantir.com/docs/foundry/security/cross-organization-collaboration/#removing-inherited-organizations):

> After the empty shared Project is set up, developers from both organizations can start referencing data from their private Projects. The organization security primitive protects an organization’s data and propagates along data lineages, similar to Markings. Therefore, any data [referenced](https://www.palantir.com/docs/foundry/security/projects-and-roles/#references) from one organization won’t be accessible to the other organization. To resolve this, a Sky Industries developer who references a private Sky Industries dataset will have to stop inheriting the upstream Sky Industries organization. The same process applies to datasets private to Sunrise Airline that Sunrise Airline developers reference in the shared Project.
