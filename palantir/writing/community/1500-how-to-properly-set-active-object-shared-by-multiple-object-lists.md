---
title: "How to properly set Active Object shared by multiple object lists?"
source_url: "https://community.palantir.com/t/1500"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "45d073ac083dfa4154de02580f8422e5abf8f915c2a13ab519e667afcee7ce1d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to properly set Active Object shared by multiple object lists?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-09T14:14:20.950Z updated=2024-10-09T14:14:20.950Z -->

I have a workshop app with 4 Object Lists that share an “Active Object” variable. It’s currently experiencing non deterministic behavior in the case where one of the object lists has one object and the others are empty - On loading the workshop, sometimes the active object will populate with the one object present, other times it will remain undefined/null. I’d like to ensure the former happense every time on load.

Is there a first-class pattern to avoid this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-09T15:24:22.842Z updated=2024-10-09T15:24:22.842Z -->

Hi @user,

Do each of these object list widgets use the same input object set? If not, you may be running into issues with each trying to set an auto selection.

I’d recommend trying to set up your module in a way where only one widget is responsible for the auto selection if you have that configured, and ideally to only have widgets share selection state if they share the same input object set.
