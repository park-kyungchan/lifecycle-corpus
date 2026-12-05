---
title: "Tracking row updates in builder"
source_url: "https://community.palantir.com/t/771"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "5e259b91821029fdad0f68af5f1ba0a04cee2592d849b1e572efb695af65eb8b"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Tracking row updates in builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-19T11:28:00.455Z updated=2024-07-19T11:28:06.572Z -->

I have a dataset that I need to track changes with.

I.e every row should have a date columns that corresponds to when that row was made or changed last.

Can I do this in builder, it is possible in transforms via incremental builds but I would like to stay in builder if possible ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-19T12:56:27.324Z updated=2024-07-19T12:56:27.324Z -->

You can try using the changelog output write mode but this wouldn’t get you the exact date (the changelog calculates it using what number build it was)

Could you maybe have two separate datasets one being the changelog and one being the output and join the changelog onto the actual output to figure out which rows you need to update the date on?
