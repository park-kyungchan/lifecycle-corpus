---
title: "Is it currently possible (or planned) to support output of multiple rows, or multiple columns from a python UDF?"
source_url: "https://community.palantir.com/t/2085"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "95a8f47e249f9d3d97dbba2bacb410dc4ae1fa99d97c2dc8457bdc63b0e29965"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Is it currently possible (or planned) to support output of multiple rows, or multiple columns from a python UDF?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-12-03T18:38:19.564Z updated=2024-12-03T18:38:19.564Z -->

is something Similar to the Flatmap java udf possible with python UDFs?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-06T13:28:27.097Z updated=2024-12-06T13:29:22.172Z -->

Unfortunately, this is currently not possible, but you should be able to approximate the same behavior by writing a python function that returns a list and exploding that into multiple rows with Builder’s built-in transforms.

Is that approach sufficient for your use case?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-12-06T17:17:12.180Z updated=2024-12-06T17:17:12.180Z -->

Hey Charlie, thanks for the info! We will use the built in PB transforms for now.
