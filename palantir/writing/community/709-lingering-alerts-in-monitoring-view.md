---
title: "Lingering Alerts in Monitoring View"
source_url: "https://community.palantir.com/t/709"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "588ddf5213de8768b03fc03141b85da03c9b4d4ad4c8d069a336ed9fac76eb7a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 5 regular posts); usernames omitted."
---
# Lingering Alerts in Monitoring View

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-12T15:17:04.618Z updated=2024-07-12T15:17:04.618Z -->

I have a monitoring view set up that has a number of lingering alerts in it. When I check the resources directly they are showing as both up to date & healthy. Is there a way to purge these? If not what is the fix?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-15T11:45:33.389Z updated=2024-07-15T11:45:33.389Z -->

Hey @user, what sort of alerts are you seeing in the monitoring view? Note that not all alerts (especially those stemming from monitor rules) would show up in the health tab of a resource.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-15T19:37:13.040Z updated=2024-07-16T19:24:35.385Z -->

Hey @user All three are data expectations - with one noting that the expectation failed on May 6th. But when I look at the dataset itself it says that It built correctly with all checks passing yesterday?

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2025-05-07T17:20:53.672Z updated=2025-05-07T17:20:53.672Z -->

Also on data expectations?

Is it possible that you have them failing on some branch other than master?
