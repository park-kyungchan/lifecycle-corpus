---
title: "Handling shared resources in an ecosystem"
source_url: "https://community.palantir.com/t/1149"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e0992ce175356b618f4cf23072ae3f2efed5630e8ec7d66a67dc18508d45e9fc"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Handling shared resources in an ecosystem

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-26T21:25:50.888Z updated=2024-08-26T21:25:50.888Z -->

For “ecosystem” enrollments where multiple organizations are collaborating in one space, what is the preferred method for having public shared resources? For example, a dataset that contains common shared product codes and descriptions.

I’ve considered a few options:

1. Add all organizations to one shared project

2. Have a single shared organization that all users are guest members of and use that for shared projects

3. Create separate projects for each organization and copy the shared data to each project

My concern with option (1) is importing any data from that project to a more private project would pull along all of the other org markings.

My concern with option (3) is that creates O(N*M) work for number of shared resources and number of organizations in the ecosystem.
