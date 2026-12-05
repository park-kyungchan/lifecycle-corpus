---
title: "Using Views to read an IncrementalOutput"
source_url: "https://community.palantir.com/t/551"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-27"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7e2c0d3c345f0575f53403d9ebce6c77e7b79433c7bd9b0d47e2a3c8c3b017be"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Using Views to read an IncrementalOutput

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-27T17:57:51.742Z updated=2024-06-27T17:57:51.742Z -->

Hi all, I’m trying to write an incremental transform that reads in the previous version of the dataset. I’ve followed the guidance in “maintaining pipeline performance” and added projections to improve the speed of reads, however we’re still running into slowdowns once the build has ran for awhile just due to sheer row count. Is there a way I can substitute in a View (that performs some PK deduplication/other compaction) for the “previous” version of the dataset without creating a circular dependency?
