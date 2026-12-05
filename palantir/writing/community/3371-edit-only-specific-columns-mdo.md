---
title: "Edit only specific columns? (MDO)"
source_url: "https://community.palantir.com/t/3371"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e2cc041d9a62c65986fe4dd97768213f50223a9a64707a8463429d1bfce5120c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 5 regular posts); usernames omitted."
---
# Edit only specific columns? (MDO)

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-02T17:42:49.388Z updated=2025-04-02T17:43:52.491Z -->

Heyo! Is there a supported way to only allow for columns from a certain dataset to be edited on a multi-dataset object?

Basically, we have col_A and col_B from dataset A and col_A and col_Z from dataset Z

I want to create a new object with props A (pkey), B, and Z, but only let Z be editable…is that possible? What is best practice for that?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-04-04T01:10:51.588Z updated=2025-04-04T01:10:51.588Z -->

Brilliant - thank you!

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-04-04T01:13:14.148Z updated=2025-04-04T01:13:14.148Z -->

Just to follow-up, though, there is no explicit control in OMA that would prevent this? You would need to just trust that whoever creates Actions on this Object only edits Z?
