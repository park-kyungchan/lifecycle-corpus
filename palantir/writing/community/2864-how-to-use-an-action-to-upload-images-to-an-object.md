---
title: "How to use an action to upload images to an object"
source_url: "https://community.palantir.com/t/2864"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "934898c52e5085c58a5de9eefa4fa72c09534139078183857f0a293a62109914"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to use an action to upload images to an object

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-12T15:56:30.575Z updated=2025-02-12T15:56:30.575Z -->

Hello,

We have an object type with a media reference property that includes photos of the objects. The photos are integrated from a source system and stored in a mediaset.

We want to create an action that allows users to upload new photos for specific objects, and created an action with a media reference parameter:

[![Screenshot 2025-02-12 at 19.54.04](https://canada1.discourse-cdn.com/palantir/optimized/2X/4/4784fdda6a90be3ffda1b5ff8f49eebdb9cd9ed5_2_268x250.png)Screenshot 2025-02-12 at 19.54.041186×1104 47.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/4/4784fdda6a90be3ffda1b5ff8f49eebdb9cd9ed5.png)

However, when trying to invoke the action, we get an error “No backing mediaset found for selected file” after dragging a file into the form. How is this meant to be configured?

[![Screenshot 2025-02-12 at 19.54.45](https://canada1.discourse-cdn.com/palantir/optimized/2X/8/8a5488a5863ea1983726a6e105ba1d1d667d74c4_2_345x106.png)Screenshot 2025-02-12 at 19.54.45970×300 20.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/8/8a5488a5863ea1983726a6e105ba1d1d667d74c4.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-12T17:02:39.890Z updated=2025-02-12T17:02:39.890Z -->

Hello,

Please make sure the media set is added as a source in the capabilities tab for the media reference property that is being uploaded to ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=12)

If it’s a function-backed action, you will need to use the text input display option instead as it currently isn’t possible to use the file picker.

Best,

[user]
