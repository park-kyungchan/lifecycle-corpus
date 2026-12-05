---
title: "Can I be notified each time a dataset is building successfully?"
source_url: "https://community.palantir.com/t/1093"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "629478d144c451f6ec268c59151d5e5e9972d78d0005e608ab031bbd17165c56"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# Can I be notified each time a dataset is building successfully?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-08-21T11:12:21.198Z updated=2024-08-21T11:12:21.198Z -->

I have a dataset that is very important for me.

Can I get an email notification whenever this dataset builds successfully ?

---

<!-- post 5 group=Palantirians admin=False moderator=True created=2026-03-10T14:59:07.580Z updated=2026-03-10T14:59:07.580Z -->

So there is actually a solution with Monitoring view, yes.

You can setup a Monitoring view with one health-check that is “Time since job last succeeded” with a threshold of 30 sec.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/2/2678f6427ff8b1be0d3dcd1512912ba6c68904ad_2_690x360.png)image1501×785 65.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/2/2678f6427ff8b1be0d3dcd1512912ba6c68904ad.png)

You can then configure the monitoring you to notify you on this alert (and remove the “notify on resolution”)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/6/6044d320d936471db188d5ff5ba50abdbf2bb1cf_2_690x207.png)image1069×322 20 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/6044d320d936471db188d5ff5ba50abdbf2bb1cf.png)

The description of the checks is what you receive via email.

This essentially gets you a notification 30 sec after a dataset built successfully, which for datasets you want to be notified one (likely “irregular building”, so, far from 30 sec) should be fine.
