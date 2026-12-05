---
title: "Resolve User RIDs in a dataset"
source_url: "https://community.palantir.com/t/4501"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c0cf14d17f160f6d0590b7ab8e84bc8e70bfe3c6621eaa817659b1e2bfccae42"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Resolve User RIDs in a dataset

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-07-15T18:41:10.392Z updated=2025-07-15T18:45:01.817Z -->

I have a dataset with Foundry user RIDs. I want to resolve to their username/email.

How can I translate those user RIDs to username/emails as part of a transform ?

Those user rid are populated via an Action, that creates objects, and that is then materialized as a dataset.

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-07-15T20:01:39.785Z updated=2025-07-15T20:01:39.785Z -->

Sharing two possible approaches

1. You can just pass the username / user info into the action as well. This will just enrich the dataset with it from the start.

2. You can use the [foundry api](https://www.palantir.com/docs/foundry/api/v2/) in an external transform to [list all users](https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/users/list-users/), you can then join on user rid to pull in the other attributes. If you take this approach and are using python transforms, I’d recommend checking out the [foundry sdk](https://github.com/palantir/foundry-platform-python) which should be helpful to fetch the usernames.
