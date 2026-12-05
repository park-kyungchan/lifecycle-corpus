---
title: "PB - Generating notional data using foreign keys from a dataset"
source_url: "https://community.palantir.com/t/3608"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "5a727d6b975a3ddc08707b9a6457b7064bb433f00f31affca39152919f780da6"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# PB - Generating notional data using foreign keys from a dataset

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-21T14:18:34.081Z updated=2025-04-21T14:18:34.081Z -->

Hi, I’m trying to generate notional data  using “Enter Data Manually” and I need to populate using foreign keys from actual datasets, not other manually entered ones. Is this possible in pipeline builder? Thank you!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-21T14:24:52.371Z updated=2025-04-21T14:24:52.371Z -->

Hello and thanks for you question!

Unfortunately, this is not currently supported in Pipeline Builder. You can only generate foreign keys from other manually entered tables.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-04-21T14:30:28.193Z updated=2025-04-21T14:30:28.193Z -->

As a workaround you can either:

1. Use the **List** option to auto populate the column with specifiy values, and you can give the values weights depending on how often you want each of them to show up

2. Make a manually entered table with the foreign keys (ie. copy and paste from original dataset to manually entered table)

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-04-22T13:39:47.877Z updated=2025-04-22T13:39:47.877Z -->

This worked for me, thank you!
