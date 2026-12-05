---
title: "Can I restrict an edits-only object based on a UserID properties?"
source_url: "https://community.palantir.com/t/921"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9adfd245a5d0eaccce683007f7cff36deca15ba4e2c0eabfba3d3b0b12036ff9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Can I restrict an edits-only object based on a UserID properties?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-03T08:46:52.483Z updated=2024-08-03T08:46:52.483Z -->

If I have an edits only object type, and am setting one of the properties to be the UserID on object creation within an Action can I use a restricted view to lock down read access to the author of that Object?

How would I set that up?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-04T22:28:54.985Z updated=2024-08-04T22:28:54.985Z -->

Yes, in this case you would need to make sure that the backing datasource is the restricted view. When setting up the restricted view’s granular policy, include  “*The User’s **User ID** is equal to column **userID***.” as one of the rules in the policy.

With this in place, the objects of this Object Type will now be restricted to just users whose ID matches the object property.

[![Restricted View Granular Policy](https://canada1.discourse-cdn.com/palantir/optimized/2X/0/0ae5af3bbc884552a5ce412cbe7bb7ad3caf56be_2_475x499.png)Restricted View Granular Policy1772×1864 329 KB](https://canada1.discourse-cdn.com/palantir/original/2X/0/0ae5af3bbc884552a5ce412cbe7bb7ad3caf56be.png)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-08-20T21:25:31.817Z updated=2024-08-20T21:25:31.817Z -->

To clarify on this one - I have a backing datasource with values coming from a pipeline. I have a column in that backing datasource that *used* to be backing a property, but I’ve now changed that property to be edit-only. If I set up a policy in the backing RV based on this property, will the policy be evaluated based on the user edits (which wouldn’t exist in the backing dataset) or will it be evaluated based on data from the pipeline (which is not reflected in the object, given that property is now edit-only). Thanks!

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-01-29T07:42:18.745Z updated=2025-01-29T07:42:18.932Z -->

The policy will also evaluate on any user edits that does not exist in the actual backing restricted view, so permissions are equally applied across backing data and user edits applied through actions
