---
title: "Using transforms/pipeline builder to output directly to a restricted view?"
source_url: "https://community.palantir.com/t/224"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "22ed12010ae385de0018d1d1300721bf4bd556613cb635c86ca47487be404227"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Using transforms/pipeline builder to output directly to a restricted view?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-13T15:50:20.902Z updated=2024-07-04T10:31:52.659Z -->

I’m looking to build a transforms in which I have the acl for each row in a “markings” column. Is it possible to have the transforms output directly to a restricted view without materializing a backing dataset?

I’m thinking if I output to a dataset then I will need to set all markings in the data onto the dataset. Making dataset acls depend on dynamic data like that seems a bit unwieldy, so asking to see if there’s a better way.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-13T16:18:03.333Z updated=2024-05-13T16:18:03.333Z -->

Hey @user Pipeline Builder does not currently support outputting a restricted view directly (I believe code repositories also doesn’t support this but can have someone from their team confirm)

However, wouldn’t outputting a restricted view directly still make the RV policies dependent on dynamic data?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-13T17:01:39.748Z updated=2024-05-13T17:01:39.748Z -->

I think the policy shouldn’t change (i.e. you still have rules like “Users’ classification access needs to satisfy markings column”). It’s just the acl requirement of each row will depend on what’s in the markings column, but that’s how restricted view always works.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-05-14T19:37:09.112Z updated=2024-05-14T19:37:09.112Z -->

Would it work for you to have an ‘admin’ marking on the direct output dataset and then just remove that marking in the RV?
