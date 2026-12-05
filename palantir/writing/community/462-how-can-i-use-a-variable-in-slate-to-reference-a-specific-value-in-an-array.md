---
title: "How can I use a variable in slate to reference a specific value in an array?"
source_url: "https://community.palantir.com/t/462"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "92c563178f3b2b0d34aa1959a79248d1f03b8547d4d4709bcb4270a6fe033670"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I use a variable in slate to reference a specific value in an array?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-19T14:42:27.894Z updated=2024-06-19T14:42:27.894Z -->

Hey,

Following up from https://community.palantir.com/t/how-can-i-reference-the-index-of-my-sub-container-in-a-slate-repeating-container/447 I was able to correctly fetch the index of my sub-container. However, I’m unable to use the index to fetch values from an array. Doing the following does not work:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/c65015169c9be871d609bd2389ed994b4d1010e6_2_690x254.jpeg)image1920×708 59 KB](https://canada1.discourse-cdn.com/palantir/original/1X/c65015169c9be871d609bd2389ed994b4d1010e6.jpeg)

What is the correct way to fetch the elements from the array returned by f_function_1?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-19T14:44:40.140Z updated=2024-06-19T14:44:59.836Z -->

Slate uses handlebar.js for value injection. The correct syntax for looking up and index in an array based on another variable is to use the helper function lookup. Thus, the correct syntax is:

```
{{ lookup f_function_1 w_container_2.index }}

```

https://handlebarsjs.com/guide/builtin-helpers.html#lookup
