---
title: "Resolving merge conflicts and prepping merge"
source_url: "https://community.palantir.com/t/1854"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3c0d5da1652f169cfee3a9a0a210828dbeffca91b927be4c21915e91051a1370"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Resolving merge conflicts and prepping merge

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-12T18:49:30.518Z updated=2024-11-12T18:49:30.518Z -->

Hello,

I have been working on some changes to a pipeline in a branch. In the interim, other changes have been committed to the Main branch. In prepping for deployment, I am attempting to merge changes from Main into my branch.

However, the merge workflow appears to be preparing to overwrite changes I made to my branch that I want to deploy.

For example, I added a new transform in the pipeline in my branch that does not exist in Main. In the diff shown below, it appears that if I go ahead and merge the changes, the new transform I created will be deleted. Is that an accurate understanding of what’s being presented? How can I select which changes I want to merge in from Main and which ones I want to keep from my branch?

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/c/ce3f6cb6391e158d8f6dbdd0e00994dd883e6cc2_2_690x52.png)image2519×190 22.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/c/ce3f6cb6391e158d8f6dbdd0e00994dd883e6cc2.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-13T21:11:56.935Z updated=2024-11-13T21:11:56.935Z -->

Hey @user so just to clarify, you added a new transform that was never on main, but when you merged main in to your branch you get your screenshot above? I’m trying to reproduce what you’re seeing but when I add a new transform I’m not getting the same result.

Normally if there are conflict you’ll see items under the conflict tab on the LHS of the diff view. Is there anything in this tab for you?

[![Screenshot 2024-11-13 at 4.10.19 PM](https://canada1.discourse-cdn.com/palantir/original/2X/6/6ba2beca00f17ffcbdd2b0cee71b24b88f0815ac.png)Screenshot 2024-11-13 at 4.10.19 PM584×274 19.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/6ba2beca00f17ffcbdd2b0cee71b24b88f0815ac.png)

ranch you see the above sc

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-11-13T22:15:19.384Z updated=2024-11-13T22:15:19.384Z -->

Correct. The diff identifies correctly that the transform exists in my branch but not in main, but it is presented as if the transform will be deleted when the merge is completed. When I click through the dialog to resolve merge conflicts, the preview does show my transform still present. So, I think the merge workflow is actually attempting to merge my change, but in the diff it is being presented differently.
