---
title: "Moving Edit Only to Datasource backed property"
source_url: "https://community.palantir.com/t/3368"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "da7b6fbc07d4f1f188208800ca4552f1f98112c74d22de13a3ddd4608dc5693d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Moving Edit Only to Datasource backed property

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-02T15:43:03.789Z updated=2025-04-02T15:43:03.789Z -->

Hi there,

I am planning to create an edit only property but just wanted to confirm if eventually I want to change it so that the property is backed by a datasource + the edits that already exist (as well as future ones) is that possible? If you go from edit only → datasource do those edits get dropped? Just want to check before implementing. Thanks!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-03T09:22:02.071Z updated=2025-04-03T09:22:02.071Z -->

Edits in OSv2 can be migrated between different property types or datasources. You can check out [Manage schema changes](https://www.palantir.com/docs/foundry/object-edits/schema-migrations) docs to learn more.
