---
title: "Username collisions by realm"
source_url: "https://community.palantir.com/t/1064"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "5ac7d9b2e89089d089cb4b5cc2b64b40a17a784637bbd9e8340abf6f1eed62cc"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Username collisions by realm

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-19T13:52:04.797Z updated=2024-08-19T13:52:04.797Z -->

Am I correct that username collisions can only happen *within* the same realm? ie, if a user is getting a “Cannot complete login for your user with provider ID  and username XYZ because the username XYZ is already being used by the user with user ID ”, this would *not* be caused by them having 2 accounts in 2 different realms?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-19T13:53:41.943Z updated=2024-08-19T13:54:12.810Z -->

Usernames are unique per realm so this message means that within the realm there is another user that has the same user name but has a different provider ID. Use the user ID provided in the message to locate that user.
