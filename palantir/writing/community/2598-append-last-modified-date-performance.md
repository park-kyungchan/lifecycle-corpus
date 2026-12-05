---
title: "Append + Last Modified Date Performance"
source_url: "https://community.palantir.com/t/2598"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7edfcd79518208587990a0f4b178e582f0a4480ea7b838988f4eab69f0e0fe7d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Append + Last Modified Date Performance

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-01-21T18:41:29.127Z updated=2025-01-21T18:41:29.127Z -->

Is an append with a last-update-time configuration same as update? If a file has changed but has the same name will it be replaced? Will there be a duplicate?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-01-22T06:54:30.355Z updated=2025-01-22T06:54:57.820Z -->

If the transaction type is set to APPEND and the ingest job tries to add a file that already exists, the job will fail, because multiple files with identical paths in a dataset view are not allowed.

You can use the [Append timestamp to filenames transformer](https://www.palantir.com/docs/foundry/data-connection/file-based-syncs#transformers) if you want to exclusively append files to the dataset while still capturing the latest version of each file from the source filesystem.
