---
title: "How do I remove custom documentation from AIP Assist Control Panel?"
source_url: "https://community.palantir.com/t/1042"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "605f03fbfc3f0b2cd1e1e5f0b7f8bdb23bdbc1ea0af890fdfe66ce5f439cab9a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How do I remove custom documentation from AIP Assist Control Panel?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-15T15:24:38.564Z updated=2024-08-15T15:24:38.564Z -->

I added a Notepad doc to AIP Assist and configured it to be used everywhere through Control Panel. I now want to remove it - but I don’t see a remove/delete button for the notepad doc to be removed from the AIP Assist config. How can I do this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-23T20:00:13.750Z updated=2024-08-23T20:00:13.750Z -->

@user - this is currently not supported from the frontend, but certainly should be. We’re tracking adding this functionality.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-09-24T18:56:05.491Z updated=2024-09-24T18:56:05.491Z -->

@user - updating my comment here with the latest and the current functionality available to accomplish what you are after.

While there is not a way to remove a Notepad document from the available documentation in AIP Assist via Control Panel, you can do this from the Notepad document itself. From the Notepad document itself, you can choose to ‘toggle-off’ the ‘Add to AIP Assist’ option, which will remove this entirely from the custom documentation registered with AIP Assist (so it will no longer show up in Control Panel).  Also, from Control Panel, you can choose to remove the documentation from being discovered by AIP Assist (so it would not be a part of the search context at all or limited to only when some resources are open).

We expect this to be the standard tooling for managing this for at least the medium term.
