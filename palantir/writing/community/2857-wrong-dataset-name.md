---
title: "Wrong Dataset Name"
source_url: "https://community.palantir.com/t/2857"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3a9616b62ea0de419bb400bf536984194e99ec87c5d21cea6fccbc681641f019"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Wrong Dataset Name

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-11T16:02:47.589Z updated=2025-02-11T16:34:20.207Z -->

Hi Team,

I came across a small bug in Pipeline Builder that I wanted to flag.

I have a pipeline where some of the outputs datasets are used as inputs in the same pipeline. When I add one of these outputs dataset as an input in my pipeline, it shuffles the names of all the outputs datasets that are present. When I click on one of the dataset block with the wrong name in Pipeline Builder, The view on the right panel of the screen shows the right dataset.

Once I refresh the page, the right names are back on the dataset block.

Let me know if you need me to add more context!

Best,

Matthieu

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-14T16:48:26.771Z updated=2025-02-14T16:48:26.771Z -->

Thanks for reporting this issue! Our team has put up a fix for this that should reach your environment within a week.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-02-14T17:01:59.084Z updated=2025-02-14T17:01:59.084Z -->

Awesome Drew, thank you very much!
