---
title: "Programmatically Adding Column Descriptions in Pipeline Builder"
source_url: "https://community.palantir.com/t/677"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7a390e2c122ccad7db2c2ae5ef83c36b8a2276d7e47361ac6828b23fb3f083bb"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Programmatically Adding Column Descriptions in Pipeline Builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-09T17:44:04.428Z updated=2024-07-09T17:44:04.428Z -->

Hi Palantir community,

I am familiar with two methods of adding descriptions to columns on datasets:

1. Manually via the dataset frontend

2. Programmatically in authoring via the column_description parameter in the write_dataframe function.

Is there an equivalent to 2) available in Pipeline Builder? I didn’t see anything in transform boards, but wondering if it might be part of output settings.

Looking to either have a board where we can input/maintain the descriptions for multiple tables, or a way to pull a mapping from column names to column descriptions from another dataset.

Thanks,

Dustin

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-09T18:33:36.965Z updated=2024-07-09T18:33:36.965Z -->

There is no transform function in Pipeline Builder that supports adding descriptions on columns. This is a feature that we are tracking but need further scoping, no clear timeline though.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-23T14:00:40.736Z updated=2024-07-23T14:00:40.736Z -->

Hi! Just to confirm, is the ability to programmatically *read* column descriptions also currently unsupported in Pipeline Builder?

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-01-06T16:45:25.269Z updated=2025-01-06T16:45:25.269Z -->

Correct we currently don’t support transforms that read column descriptions. Can I ask what the use case is? Could the descriptions be a row in the actual dataset?
