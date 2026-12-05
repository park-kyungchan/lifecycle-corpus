---
title: "Workshop has a reference to an object in Marketplace that I can't see in Workshop?"
source_url: "https://community.palantir.com/t/5644"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-12-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "54a2b7bca00dc0f87d5c461c72786c5b4d7618795be57826f3b5dbc98d3aaa90"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Workshop has a reference to an object in Marketplace that I can't see in Workshop?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-12-08T16:57:45.886Z updated=2025-12-08T16:57:45.886Z -->

I have a workshop application built, that was original based on Object Type A, but is now using Object Type B.

For some reason, once packaged, it is still showing a reference to Object Type A in marketplace, but not in Workshop side.

What can be wrong ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-12-08T17:01:52.157Z updated=2025-12-08T17:01:52.157Z -->

A typical element that won’t show up in Workshop but will appear as a dependency in Marketplace are “references to hardcoded object set, that are default values of variables in Workshop”.

To fix it, you need to backtrack which variables might have default values. An easy way that will always work is to delete half of the workshop, refresh marketplace, to see if the reference is gone or not. If not, bring it back, and delete the other half. Continue the dichotomy once you find which variable is affected.

Once you know which one has a default value, you can overwrite it by clicking on “set current value as default”:

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/4/464f349167727b3a6371424b4c08e96790b96aaf.png)image631×374 22.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/4/464f349167727b3a6371424b4c08e96790b96aaf.png)
