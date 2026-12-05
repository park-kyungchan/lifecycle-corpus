---
title: "Resetting sync status in a data connection / unable to detect files to sync"
source_url: "https://community.palantir.com/t/4453"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ce1c0defc93ab0ef27ddb441f757bf8d533ef1628badf22f903a8698f48f9c2f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Resetting sync status in a data connection / unable to detect files to sync

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-07-10T21:35:19.982Z updated=2025-07-10T21:35:19.982Z -->

I have a data connection with a sync, the data connection has folders each with a different day.

Previously I’ve set up a sync for each subfolder / each day’s folder and output to a different output_dataset_{different_date} with matching path {specific_date}/filepath.txt. Now I’m trying to redo it again with append sync (no syncing already synced) where I’m in the root folder with matching path ./*/filepath.txt that should go into every date folder and append ALL of their files into a SINGLE output dataset. But it seems to be picking up only a select few files and then soon detecting 0 files to upload when there are a lot of files that are not in the overall large output dataset. Is there something going on with the append operation that marks files as synced from previous syncs set up? I’ve tried deleting those individual date’s syncs and resulting datasets, but my overall big sync is still unable to detect all the files. Is there anyway to reset the data connection so that all the files can be recognized as never synced / never appended to any synced output?
