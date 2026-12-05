---
title: "Migrating Ontology Property to New Column: Backfilling Strategy for Incremental Builds"
source_url: "https://community.palantir.com/t/3970"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9b506284856713233f56f6521e9f93806ab8c56683dc631a892465f81c3dcae3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Migrating Ontology Property to New Column: Backfilling Strategy for Incremental Builds

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-05-22T15:20:22.869Z updated=2025-05-22T15:20:22.869Z -->

hi!,

i have an ontology object which has a property derived from a column in a backing dataset, I want to use a new column to back that property but this new column does not have rows for the objects already created (it is an incremental build not a snapshot build); i need to do a one-off coalesce to backfill the rows of this new column based on the values of the old column, before i can migrate to the new backing column as this object property is being used in production - any ideas on how i can tackle this? (trying to stay away from approaches that will fundamentally create a different backing dataset, i.e. i don’t want to hit replace  on the backing datasource in ontology manager)
