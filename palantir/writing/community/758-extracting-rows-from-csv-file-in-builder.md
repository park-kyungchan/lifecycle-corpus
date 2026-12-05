---
title: "Extracting rows from CSV file in Builder"
source_url: "https://community.palantir.com/t/758"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-18"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "1b52d56ec63fb4ab9c748423a2c10bf48b3af5195afa942fc3b2484117273ee6"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Extracting rows from CSV file in Builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-18T11:26:13.554Z updated=2024-07-19T05:14:14.117Z -->

hi there,

There already exists a few transform functions in Pipeline Builder such as extracting rows from JSON, XML or even excel, but there does not appear to be an option for extracting rows from a CSV file.

Is there a solution that I could use within Builder, or do I have to use something like https://www.palantir.com/docs/foundry/dataset-preview/csv-parsing/ instead ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-18T12:38:43.228Z updated=2024-07-18T12:38:43.228Z -->

Hey @user, our team actually just finished developing  a parse CSV transform in Pipeline Builder. Depending on what stack you’re on it should show up in a few days if it’s not already available!
