---
title: "Can I prevent my users to build a dataset on master but let them build on a branch?"
source_url: "https://community.palantir.com/t/1094"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "553916a1e88feec90380a568b07d69f104317302c89f7bfd3baa4dc3d452b8e5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 6 regular posts); usernames omitted."
---
# Can I prevent my users to build a dataset on master but let them build on a branch?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-08-21T11:20:06.272Z updated=2024-08-21T11:20:06.272Z -->

We are working with many devs on a pipeline.

The master branch requires multiple datasets upstream to update, to do incremental joins, so I don’t want devs to be able to build on master, as this could lead to missing data during the joins.

However, I want devs to be able to still iterate on the code on branches and test alternative implementations.

How can I allows those devs to run builds on branches but not on protected branches like master ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-31T03:20:39.775Z updated=2024-08-31T03:25:45.030Z -->

You could set a build policy that never allows a job spec to be built on a specific branch

https://xxx.palantirfoundry.com/workspace/documentation/developer/api/build2/objects/com.palantir.foundry.build2.manager.api.BuildPolicy

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-09-05T13:27:19.179Z updated=2024-09-05T13:27:19.179Z -->

Hi @user thanks for the follow up question.

Unfortunately, as far as I know there isn’t a UI for configuring build policy and  it will have to go through an API call.
