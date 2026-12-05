---
title: "Pipeline Builder Case Transform Based on Substring in Array"
source_url: "https://community.palantir.com/t/1174"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "11fa20f9176e12fa690bb2a412e2ae38f667600f85adfc8dad37a6115b63fed3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=None admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Pipeline Builder Case Transform Based on Substring in Array

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-29T17:28:23.589Z updated=2024-08-29T17:28:40.037Z -->

Say I have a column with a string array arr[“abc 123”, “cab 543”, “bac 534”]I want to create a case transform such that:

if (condition1):

the value of arr that contains substring "abc"if

(condition2):

the value of arr that contains substring "cab"and so on

Could I do this using the case transform in pipeline builder?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-29T17:40:47.573Z updated=2024-08-29T17:40:47.573Z -->

Hi there,

It depends on what you’re trying to accomplish. If you want to create a value if any or all of these conditions are found within the entire array, case should work. You can check the first condition to see if its in the array and do something, then the next condition, and so forth. If you want to do something per condition, you can use the filter board to filter your array to the items that contains “abc” for instance, and then use that.
