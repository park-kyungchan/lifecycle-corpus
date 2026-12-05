---
title: "\"Format before committing\" should only format files edited in current commit"
source_url: "https://community.palantir.com/t/2657"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-27"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "1e576a45eb83021c12bcb15b1689ec33f016a6decd3fc48e345d2758bd4d9e83"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# "Format before committing" should only format files edited in current commit

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-27T18:15:14.640Z updated=2025-01-27T18:15:14.640Z -->

Right now, “Format Before Committing” is useful but causes issues in shared repos.

1. If one user uses “Format Before Committing” while others are have written unformatted code, then the formatted commit will reformat all other users’ code. This greatly muddies the git blame and makes the resulting PR harder to review.

2. The commit itself takes longer to run when it has to check every single file to format, instead of just edited files.

3. The user is never warned that their commit is editing files other than the ones shown in “Selected changes”.

Making “Format Before Committing” only update edited and added files is more intuitive, collaboration friendly, and performant than the global check it’s currently doing.
