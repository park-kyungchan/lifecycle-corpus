---
title: "Dealing with dynamic schema's in pipeline builder"
source_url: "https://community.palantir.com/t/700"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a46cbe8d4c25760ad628e2cb862e918402f2574716b5326b539494f682c84876"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Dealing with dynamic schema's in pipeline builder

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-07-11T17:59:52.972Z updated=2024-07-11T17:59:52.972Z -->

Does foundry have functionality to perform column name mapping in PB? We have datasets that have dynamic columns and pipeline builder seems to not do great with this.  For example, can we do something like “if a column exists, rename it to this”

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-12T02:20:24.744Z updated=2024-07-12T02:20:24.744Z -->

I don’t think Pipeline Builder supports this case currently. What are some other examples you would like to input as conditions?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-12T04:20:20.926Z updated=2024-07-12T04:20:20.926Z -->

Hi, Pipeline Builder requires you to define your columns upfront because all of our functions are strongly typed. We automatically limit the functions and conditions you can choose based on your schema, so we must know the schema upfront.

Have you tried wide unioning the dataset inputs with an empty manually entered table with all of the columns that could appear? You can then rename said column because it’ll always exist.
