---
title: "Z-Order of Overlays in Workshop"
source_url: "https://community.palantir.com/t/449"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "bcbb0d84684dfb17b730b6ccdd3bc6bbdb4b401c248ef282f85888b5703157e8"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (5 of 5 regular posts); usernames omitted."
---
# Z-Order of Overlays in Workshop

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-17T18:28:03.177Z updated=2024-06-17T18:28:03.177Z -->

Hi, is there a way to edit the Z-Order (i.e. which one should appear up top) in Workshop? E.g. I’d like to design a sub-menu, where I want to leave the prior opened overlay open and open the next one on top of it. But I created them out of order in the Workshop editor, and drag-drop doesn’t seem to work to re-order them.

Thanks,

Clemens

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-18T13:54:48.923Z updated=2024-06-18T13:54:48.923Z -->

Specifying the order of overlays / dialogs is not currently supported.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-18T13:58:14.359Z updated=2024-06-18T13:58:14.359Z -->

Is there maybe a way for me to download the JSON of the workshop and do the re-order there, and re-upload it, similar to how one can edit a Slate app’s JSON and re-upload?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-06-18T14:31:46.846Z updated=2024-06-18T14:31:46.846Z -->

The order of Workshop modals and drawers is determined by the order they are opened.

There is currently a bug in edit mode where you may see that modals always open behind open drawers, but the ordering behavior should be correct in view mode.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-06-27T15:01:39.778Z updated=2024-06-27T15:01:39.778Z -->

Sorry for the delay in responding - this works, thanks!
