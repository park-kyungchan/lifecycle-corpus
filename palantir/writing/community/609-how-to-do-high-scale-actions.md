---
title: "How to do high-scale actions"
source_url: "https://community.palantir.com/t/609"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "04157877b1904c7ef29ff6392a1e10324638ce539f021abf72dc9f83ee7bdd74"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# How to do high-scale actions

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-02T19:31:41.648Z updated=2024-07-02T19:31:41.648Z -->

What’s the best way of getting around the 100k object set load limit? I have a function that is called from a workshop with many thousands of objects (often more than 100k). Ive attached the part of the function that is failing due to the limit (line 99). Since the logic ultimately edits each and every one of the objects in the input object set, i dont believe aggregations would be a relevant solution here. Would appreciate any guidance or thoughts!

[![Screenshot 2024-07-02 at 3.15.19 PM](https://canada1.discourse-cdn.com/palantir/optimized/1X/3a4d617072ce1084e02d98fabfdf606d5cd1d764_2_690x123.png)Screenshot 2024-07-02 at 3.15.19 PM986×176 25.4 KB](https://canada1.discourse-cdn.com/palantir/original/1X/3a4d617072ce1084e02d98fabfdf606d5cd1d764.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-11T22:55:43.334Z updated=2024-07-11T22:55:43.334Z -->

Actions currently allow editing up to [10,000 objects at a time](https://www.palantir.com/docs/foundry/action-types/scale-property-limits/#edit-limits).

Workflows where more objects have to be edited at a time are best supported by setting up a hybrid mechanism using both actions (to record an intent) and then running transforms to execute the intent at scale. Product teams are working on new features to make interactions between transforms and ontology edits smoother (for example being able to run a transforms job which is guaranteed to run only after the prior ontology edit has reached a materialization dataset)
