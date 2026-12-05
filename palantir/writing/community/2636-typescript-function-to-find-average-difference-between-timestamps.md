---
title: "Typescript function to find average difference between timestamps"
source_url: "https://community.palantir.com/t/2636"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "762c1c855e87f4f27916ec598f76748bcf961acaa7ebb8708d9aea8194b4d210"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Typescript function to find average difference between timestamps

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-24T16:08:15.930Z updated=2025-01-24T16:08:15.930Z -->

I have an object with two timestamp properties (timestampOpen and timestampClose). I want to find the average difference between the two (average of all (timestampClose - timestampOpen). Is this possible using the Typescript object aggregation functions? Ideally, I do not want to convert the object set to a list and then calculate the average using native Typescript functions.
