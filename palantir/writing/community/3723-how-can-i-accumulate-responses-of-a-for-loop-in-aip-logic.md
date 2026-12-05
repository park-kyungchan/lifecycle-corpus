---
title: "How can I accumulate responses of a For loop in AIP logic?"
source_url: "https://community.palantir.com/t/3723"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a43463094653c1d8a7c6bd322a4e7640fc3cfbb98ad84c2a6c43b4900e791c43"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How can I accumulate responses of a For loop in AIP logic?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-04-29T15:26:49.287Z updated=2025-04-29T15:26:49.287Z -->

In AIP Logic, I can define a For-loop to execute on an array of elements (e.g. strings).

In each iteration of the loop, the string will be processed, for example by an LLM block.

How can I accumulate the responses of each of those elements ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-29T20:17:47.092Z updated=2025-04-29T20:17:47.092Z -->

I think the operation you’re looking for is “Reduce array elements”, which lets you merge the elements in an array together into a single result.  For example, join an array of strings into one string, or merge all the ints in an int array by summing into a single int.

Here’s an example of merging ints into an int:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/a88ede61b63c75b44e200543d34473c6a6a05fd6_2_690x374.png)image1868×1014 49.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/a88ede61b63c75b44e200543d34473c6a6a05fd6.png)

Does that help?

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2025-04-30T07:11:40.733Z updated=2025-04-30T07:11:40.733Z -->

Indeed !

I was as well questioning how the For Loop returns its results, as I assume the “last board” of the loop is basically what populates the array in the first place ?
