---
title: "Reset button in code repositories"
source_url: "https://community.palantir.com/t/744"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8a47446eb8bbdf013b30d0b808f544304b674aa6bbd6e1eeebd3b02bb22bee40"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Reset button in code repositories

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-17T06:38:01.713Z updated=2024-07-17T06:39:43.051Z -->

I sometimes saw yellow files upon opening a code repository instance (in master branch), and thinking that those were unintended changes I made during my previous sessions browsing the code, I use the reset button to bring it into sync with remote master. I thought this would reset only my uncommitted changes, i.e. only for my code repo session; however we noticed that all the uncommitted changes to master from all user gets flushed if just one user (in this case, me) uses the reset button. Is this expected? I know it is best practice to work in branches and protect master, but I was still expecting reset button would work in a user-specific way.

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-07-17T09:00:55.802Z updated=2024-07-17T09:00:55.802Z -->

This is intended behaviour and not specific to Palantir’s code repositories. The reset button is equivalent to a git reset which as you describe results in all uncommitted changes of that branch to be reset to the latest commit. As you mentioned, using branches and protecting the main development branch is recommended.
