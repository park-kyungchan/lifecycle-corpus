---
title: "Can I recall/deprecate a tag published in a functions repository?"
source_url: "https://community.palantir.com/t/4857"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-08-25"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8f5d2b66b02dbb32942ac3ecb7d6e36db4c73f2f5e280fdf447372db89b682c1"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Can I recall/deprecate a tag published in a functions repository?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-08-25T04:47:19.632Z updated=2025-08-25T04:47:19.632Z -->

Is there a way to recall/deprecate a specific tag generated in a functions repo?

More specifically, when a tag was published as stable release version in the functions repo mistakenly, is there a way to recall/deprecate this specific tag without necessarily publishing a new tag from another branch?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-08-25T15:29:20.386Z updated=2025-08-25T15:29:58.155Z -->

Functions cannot currently be marked as deprecated or be recalled.

I would suggest backporting a revert of your changes in a patch or minor release. This will ensure that any clients that depend on your function at a version range will not pick up your deprecated version. More docs [here](https://www.palantir.com/docs/foundry/functions/functions-versioning/#what-if-i-accidentally-release-a-backward-incompatible-change-as-a-patch-or-minor-version).

Technically, individual function versions published from a code repository can be outright deleted (see attached image), but I would strongly discourage this approach unless you are sure that no consumers depend on this release (e.g., if you just accidentally tagged a release and you delete immediately it afterwards).

[![Screenshot 2025-08-25 at 11.26.23 AM](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/fa14c03369ce7770451ad978767463a50e9aa146_2_690x147.png)Screenshot 2025-08-25 at 11.26.23 AM2926×626 73.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/fa14c03369ce7770451ad978767463a50e9aa146.png)
