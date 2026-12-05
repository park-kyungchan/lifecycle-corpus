---
title: "Special Values for Inline Actions"
source_url: "https://community.palantir.com/t/1372"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-25"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "88c31c91192062330f1faad63458edf23596f51e397ec17dd06d4e5fe4c13f24"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Special Values for Inline Actions

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-09-25T15:41:36.699Z updated=2024-09-25T15:41:36.699Z -->

Hey team, is there any reason we don’t allow inline actions to user ‘Current Time’ or ‘Current User’ ? It makes it much harder to track object metadata when trying to track who is performing these inline actions and when. And are there any plans to update/change these requirements?

---

<!-- post 7 group=Palantirians admin=False moderator=False created=2026-10-06T20:44:20.278Z updated=2026-10-06T20:44:20.278Z -->

Hi,

While I can’t speak to product itself, you could use the Action Log as a workaround.

In Ontology Manager:

1. Open the action type used for inline editing.

2. Go to **Capabilities → Create action log objects**.

3. Enable it and select **Generate object type**.

See further steps in the OMA or via the documentation

https://www.palantir.com/docs/foundry/action-types/action-log

This will not, however, populate the original object lastEditedBy or lastEditedAt properties.
