---
title: "Multi-column output from single transform"
source_url: "https://community.palantir.com/t/142"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ce309bfdf24e19b59d36a489f20520440f19a76fe1e7620d3b8929b7658acf58"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Multi-column output from single transform

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-04-23T12:14:30.372Z updated=2024-04-23T12:14:30.372Z -->

Is it possible to enable multiple column outputs from a single transform board in Pipeline Builder. Example is using a case statement and for each condition met, output 3 columns

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-04-23T12:19:27.970Z updated=2024-04-23T12:19:27.970Z -->

A case statement won’t be able to output multiple columns - but you can get close by outputting a struct with three fields in it.

With an extra downstream transform “Flatten struct” you can get all struct fields into the table as columns after.
