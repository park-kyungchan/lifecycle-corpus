---
title: "Search for exact column name in Pipeline Builder"
source_url: "https://community.palantir.com/t/424"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "28aa1e7655f517170feb112a06cfab7998d2c173e79efc00f3a4abc7d012459d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Search for exact column name in Pipeline Builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-12T19:49:12.239Z updated=2024-06-12T19:49:12.239Z -->

In my schema, I have many columns that have the same prefix, like `my_column`, `my_column_timestamp`, `my_column_string`, etc.

When I use the search sidebar to search my pipeline for “my_column” all three options are identified, but I only want the column exactly named “my_column”. Is there any way to do that?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-12T20:31:28.058Z updated=2024-06-12T20:31:28.058Z -->

Hey @user I don’t believe there is currently isn’t a way to do this. A workaround could be to add a temp suffix for searching purposes (eg. my_column-)
