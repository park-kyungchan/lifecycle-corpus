---
title: "Can you turn an RV back into a dataset?"
source_url: "https://community.palantir.com/t/2056"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6be37cd465bf3733018a185dc9baf945f124fcbc7b51d075d7ec7f7091e3949e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Can you turn an RV back into a dataset?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-29T12:19:23.035Z updated=2024-11-29T12:19:23.035Z -->

I have a use case where an Object Type is backed by an RV and has edits applied. I want to be able to use the export of that dataset further into another pipeline to make some calculations.

The problem is that the exported data from the Object Type is also and RV and I can’t use it in Pipeline Builder or Code Repository (or maybe you can? but I haven’t found any public docs on this).

Can I turn that RV back into a usable dataset within the pipeline, or can I export the object type as a non-RV?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-29T12:58:53.213Z updated=2024-11-29T12:58:53.213Z -->

Hey @user ! RVs themselves cannot be converted back into datasets or used in pipelines, as the row level permissions would not then be defined. However, it is possible to create dataset materialisations from object types that are backed by RVs, as long as they obey the same markings as any backing datasets. This doesn’t need to interfere with the existing RV materialisations as objects can have both RV and dataset materialisations simultaneously.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-12-02T10:03:42.670Z updated=2024-12-02T10:03:42.670Z -->

Hey @user , thanks for the reply. I can’t see this option when I try to create the materialisation for OSv2 object types, but I can see it for datasets. Is there something wrong I’m doing?

[![Screenshot 2024-12-02 at 09.58.50](https://canada1.discourse-cdn.com/palantir/optimized/2X/6/6364ead50c0966913c9597c9b9fc69407311acfe_2_690x340.png)Screenshot 2024-12-02 at 09.58.501788×882 71.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/6364ead50c0966913c9597c9b9fc69407311acfe.png)

[![Screenshot 2024-12-02 at 09.58.56](https://canada1.discourse-cdn.com/palantir/optimized/2X/3/326539116ec898e4ca43f92ae7083bcdb6f1ef89_2_690x334.png)Screenshot 2024-12-02 at 09.58.561788×866 91 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/326539116ec898e4ca43f92ae7083bcdb6f1ef89.png)

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-12-10T14:32:47.418Z updated=2024-12-10T14:32:47.418Z -->

Looks like this is a permissions issue. If you are an owner of project where the RV is saved, you get the export as a dataset option, otherwise, the only option is to export the RV as an RV.
