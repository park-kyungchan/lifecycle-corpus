---
title: "Pipeline Builder Changelog Timestamp Columns"
source_url: "https://community.palantir.com/t/1352"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "5830366350b1ed8cdd769bfa39a71d70d7106d1c3429df8e8097c7e3e49976bb"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 5 regular posts); usernames omitted."
---
# Pipeline Builder Changelog Timestamp Columns

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-09-23T20:19:53.492Z updated=2024-09-23T20:19:53.492Z -->

When using the “Changelog” write mode in pipeline builder, two columns are added to the output dataset - `timestamp` and `is_deleted`.

Which timestamp does the `timestamp` column represent? Is it the first time that row was seen? Is it the most recent time that row was seen? Is it the time it was deleted?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-01-27T08:45:14.321Z updated=2025-01-27T08:45:14.321Z -->

My __changelog_timestamp column is recorded in Integer, how can I change this to datetime?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-01-29T10:56:26.570Z updated=2025-01-29T10:56:26.570Z -->

Hi @user, having the __changelog_timestamp column available a timestamp/datetime also is in the works ![:grinning:](https://emoji.discourse-cdn.com/apple/grinning.png?v=12), and it should be available soon. I will update in this thread when the column has been added.

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2025-02-28T16:27:23.573Z updated=2025-02-28T16:27:23.573Z -->

Hi all, happy to announce that we added a new column to the changelog, which stores the effectiveAt date as a timestamp. You will be able to see this column in the changelog configuration starting next week.
