---
title: "Generating Gotham Objects with Foundry Actions"
source_url: "https://community.palantir.com/t/120"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "309c61b254c3a5a21bb6e150962bfe0ed905b5409ac3154a5fa202ced54a0de4"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Generating Gotham Objects with Foundry Actions

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-04-17T18:00:33.550Z updated=2024-04-17T18:02:29.314Z -->

On Foundry-to-Gotham actions: One limitation we’ve identified is that properties of Foundry created objects must be lists (list of strings, ints…) in order to port that object to Gotham, given objects are able to have several values for a given property.

Turns out that Foundry actions do not allow the option of having lists as property types. Our current solution is to have an action that creates an intermediate object (an [Object Request FinalObjectType] object type) that we can then integrate into the FinalObjectType backing dataset.

The only reason why we need that intermediate object is to bypass the “list” in properties constrain. We are wondering if there would be a better solution to this problem.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-04-23T15:33:43.865Z updated=2024-04-23T15:33:43.865Z -->

Foundry action types do support both modifying and creating property types that are arrays.

[![Screenshot 2024-04-23 at 17.32.56](https://canada1.discourse-cdn.com/palantir/optimized/1X/32625e82d8f5bb6dd18553fd9f43923cfde8d795_2_690x207.png)Screenshot 2024-04-23 at 17.32.56877×264 9.21 KB](https://canada1.discourse-cdn.com/palantir/original/1X/32625e82d8f5bb6dd18553fd9f43923cfde8d795.png)

[![Screenshot 2024-04-23 at 17.33.05](https://canada1.discourse-cdn.com/palantir/optimized/1X/505f4f4bca64f517d45701426f3b6b69479e2afb_2_690x343.png)Screenshot 2024-04-23 at 17.33.05871×434 18.5 KB](https://canada1.discourse-cdn.com/palantir/original/1X/505f4f4bca64f517d45701426f3b6b69479e2afb.png)
