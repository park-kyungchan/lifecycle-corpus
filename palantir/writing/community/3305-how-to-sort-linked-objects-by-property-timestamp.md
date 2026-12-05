---
title: "How to sort linked objects by property timestamp"
source_url: "https://community.palantir.com/t/3305"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8aa149e6c277ec335a4ded4da96c3f475bf0578c85ab6432de03096a031edcd7"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to sort linked objects by property timestamp

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-03-26T20:47:18.722Z updated=2025-03-26T20:47:18.722Z -->

Hello! We are using an object table where we display a list of people, and then we have a column that’s linked responses. Every person could have one or multiple responses. Each of the responses has an associated time. Is there a way that I can sort the responses by time so that the order is consistent across people rows? Right now the order looks random.

cc @user

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-03-27T14:05:59.992Z updated=2025-03-27T14:05:59.992Z -->

The object table does not currently offer a sort by linked object property. For now, you could configure a function backed column which returns the timestamp you want to sort by and use a function backed column sort.

We are tracking this internally as a feature request and I will add this signal there!
