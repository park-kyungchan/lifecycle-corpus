---
title: "More complex string cleaning operations"
source_url: "https://community.palantir.com/t/678"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "1ed8b24a99662be1f8bc982f07aa09ab8f91bcef2b3878055bedea447e45a376"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# More complex string cleaning operations

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-09T18:52:01.271Z updated=2024-07-09T18:52:01.271Z -->

Hey !

What is the best way to add nodes that perform some more complex string cleaning functionalities such as making every X-character word within a string column upper case?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-09T18:54:53.354Z updated=2024-07-09T18:56:53.741Z -->

One way to do it here would be using Regex transforms.

You could use the AI Regex Helper to generate the pattern you want to match in a string.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/b0a7a74249ebbdde98f6c9aa1f52b6ef7129f63c_2_690x276.png)image1152×462 46.5 KB](https://canada1.discourse-cdn.com/palantir/original/1X/b0a7a74249ebbdde98f6c9aa1f52b6ef7129f63c.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/c9147974bc2a0550db04f88960cccfe7dfbfed5b_2_580x500.png)image1776×1530 249 KB](https://canada1.discourse-cdn.com/palantir/original/1X/c9147974bc2a0550db04f88960cccfe7dfbfed5b.png)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-09T19:01:34.566Z updated=2024-07-09T19:01:34.566Z -->

Thank you!

I was looking for a more complex function that would do that recursively for any match, (not just the first instance), with additional regex conditions, something like what we have for title case, but assuming that is not implemented

---

<!-- post 5 group=Palantirians admin=False moderator=True created=2025-02-12T11:22:31.259Z updated=2025-02-12T11:22:31.259Z -->

You can now author [Python Functions](https://www.palantir.com/docs/foundry/functions/python-getting-started) and then use those Python Functions in [Pipeline Builder](https://www.palantir.com/docs/foundry/functions/python-functions-builder) (as well as in Workshop) to implement arbitrary transforms, which would include more complicated text manipulation.
