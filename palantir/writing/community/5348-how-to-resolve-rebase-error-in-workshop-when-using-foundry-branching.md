---
title: "How to resolve rebase error in Workshop when using Foundry Branching?"
source_url: "https://community.palantir.com/t/5348"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-10-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "464a4246649fe6067ac92981674cfbc27dd2a2ed61461956b707ffb923ffd533"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to resolve rebase error in Workshop when using Foundry Branching?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-10-29T08:06:57.629Z updated=2025-10-29T08:09:02.026Z -->

I have a workshop that is on the main branch. I created a new branch to develop a few features.

Usually, I can merge this to main without issues. If there are conflict, I can rebase/resolve the conflict with the merge-conflict editor.

However, what should I do if a merge-conflict leads to an unexpected result ?

For example, if a widget is duplicated or is dropped when I wouldn’t it to be dropped, what should I do ? What is Main had new work directly conflicting with what is on my branch ? Can I avoid to redo the work on a new branch ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-10-29T08:07:01.928Z updated=2025-10-29T08:07:01.928Z -->

This might not work for all cases, but cutting and pasting the affected widgets, from the branch to the branch, or from master to the branch, might help.

To do a cut-and-paste, you can select the widget and click “remove widget from layout” on the top right of the screen. Upon adding a new widget you can then navigate to the “unused widget” tab and select the widget you just removed (it was staged in this area, not fully deleted).

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/3/3b1986fa2b511dd34db5d926f3cd328b2a3597c4.png)image396×194 16.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/3b1986fa2b511dd34db5d926f3cd328b2a3597c4.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/d/dad2d044c9c6729be4fbaf90dc5c45238eda12c6_2_690x254.png)image1039×383 17.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/d/dad2d044c9c6729be4fbaf90dc5c45238eda12c6.png)

Alternatively, you can copy-paste the widget, and use a copy of the widget instead of the original one. You can do this by selecting the widget and CTRL+C/CTRL+V. Same principle, the widget will be available in the “unused widget”.

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/9/928e8f92e1f54de365caf3cf6e82837f28b3ffb2.png)image402×135 9.73 KB](https://canada1.discourse-cdn.com/palantir/original/2X/9/928e8f92e1f54de365caf3cf6e82837f28b3ffb2.png)

The same would apply in case a section is affected.

Step by step process, when and if you hit a rebase conflict:

1. copy the widgets affected or the section of the widgets affected or the parent section of the section affected with a conflict

2. go in rebase mode

3. Delete all the sections/widgets where the conflict happens

4. Paste (from 1.) the copy into the now-empty section.

5. [optional] you might need to reconfigure the display of the pasted widget or the conserved parent section, to look the way you want.
