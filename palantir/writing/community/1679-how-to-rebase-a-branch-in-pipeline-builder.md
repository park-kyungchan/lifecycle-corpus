---
title: "How to rebase a branch in Pipeline Builder?"
source_url: "https://community.palantir.com/t/1679"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "547f21e15de35c486567cb6db7e7f9ac1df108ad0a613e880e96f7e0e7e1df30"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to rebase a branch in Pipeline Builder?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-29T15:18:28.490Z updated=2024-10-29T15:18:28.490Z -->

I had two branches based on one version of the “Main” branch. I merged one of them, and now in the proposal for the other, it seems to be attempting to revert the changes just made. How can i rebase this other branch onto the current version of the “Main” branch?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-29T18:44:15.066Z updated=2024-10-29T18:45:10.617Z -->

Hey @user you should be able to resolve this my merging the latest main into your current branch. To do this select resolve changes under the three dots next to your branch.

[![Screenshot 2024-10-29 at 2.43.11 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/8/8682e4b5c307a438e48562a5eb6654e8900bfb1a_2_690x252.png)Screenshot 2024-10-29 at 2.43.11 PM738×270 26 KB](https://canada1.discourse-cdn.com/palantir/original/2X/8/8682e4b5c307a438e48562a5eb6654e8900bfb1a.png)

and then select the main branch. If there are any conflicts you should be able to resolve them after you attempt the merge

[![Screenshot 2024-10-29 at 2.43.31 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/1/1e6cb0217e5b69d1a65c2c7df8238fee80551a5a_2_690x279.png)Screenshot 2024-10-29 at 2.43.31 PM998×404 25 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/1e6cb0217e5b69d1a65c2c7df8238fee80551a5a.png)
