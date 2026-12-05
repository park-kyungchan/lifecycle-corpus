---
title: "Dataset preview: Don't erase SQL query when closing editor"
source_url: "https://community.palantir.com/t/2569"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-16"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3f5b05cadfca3d57afdbd60184f4250ad7ce9e06960eb42f9d4885b6d71d8a8f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Dataset preview: Don't erase SQL query when closing editor

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-16T18:37:12.704Z updated=2025-01-16T18:37:12.704Z -->

Current behavior is that if you close the “SQL Preview” drawer and then reopen it, your existing query is gone and all you see is the default “select *” example query. There’s several issues with this:

1. If you haven’t run the query yet, then this causes your work to disappear entirely since it isn’t available in history.

2. Even if it is available in history, it’s annoying to go to history and pull it up. This also removes any comments from the query.

3. It’s a common use case to close a SQL query, inspect a column’s stats, and then go back to the query-- this behavior makes that flow harder.

4. The default “select *” query can already be restored using the “Reset ![:arrows_counterclockwise:](https://emoji.discourse-cdn.com/apple/arrows_counterclockwise.png?v=12)” button.

My proposed behavior is to not reset the query when the preview drawer is reloaded, but to maintain the WIP (or at least reload the most recent query from history).

(sorry this is tagged for “data-lineage”, if there were a “dataset-preview” tag I would have used that)
