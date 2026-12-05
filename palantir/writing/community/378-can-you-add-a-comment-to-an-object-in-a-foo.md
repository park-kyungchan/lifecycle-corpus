---
title: "Can you add a comment to an object in a FoO?"
source_url: "https://community.palantir.com/t/378"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c5383d09681e776c82a2997ac8b87c5c59d4e73f4e9a9a56ddfee1b21d7b1d75"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Can you add a comment to an object in a FoO?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-06T15:37:26.112Z updated=2024-06-06T15:37:26.112Z -->

[We can make comments to an object through a Workshop widget](https://www.palantir.com/docs/foundry/workshop/widgets-comments/). However, can we do the same from a Function on Objects? And if so, how?

The reason I’m asking this is that I’d like to automate certain comment creation that I wouldn’t be able to tractably do manually in a Workshop widget. If I can do it in a FoO, that’d solve my problem.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-13T11:04:15.294Z updated=2024-06-13T11:04:15.294Z -->

This is not supported at the moment.

An alternative could be using a property on an Object to model comments, but this may be undesirable.
