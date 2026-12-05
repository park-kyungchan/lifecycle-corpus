---
title: "Updating an object thru actions and pipelines"
source_url: "https://community.palantir.com/t/3864"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-14"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "4a508a21a95e8da7953c872bf4e3159b790202415325e1bc6583db7a3b572214"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Updating an object thru actions and pipelines

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-05-14T15:51:45.263Z updated=2025-05-14T16:08:56.752Z -->

Does anyone have any advice/recs for updating an existing object thru both pipelines and actions?

We have an existing facility object that certain users have edited (added object instances, edited properties, etc.). We also have a monthly import into our system from another system that should be incorporated, but isnt always accurate/needs one off changes sometimes, and thus isnt a “source of truth”. We want to incorporate facilities from this monthly import, but also include user edits. Additionally, for conflicts between whats in our platform vs what is coming in from the import, we are planning on creating a resolution workflow where a user can determine which edit is correct.

I was thinking of using a combination of incremental transforms and joining on the materialization for the existing object to create a “proposed facility change” object that could then be resolved via actions in a UI. However, im hesitant because i feel like this could create some weird cyclical logic.
