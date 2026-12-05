---
title: "Snapshot when switching sync to append/incremental"
source_url: "https://community.palantir.com/t/3192"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b258dc2d8ccf1492d129da6c23e6c0ef859bc190a1c1b9ff0063eba0da7d9b93"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Snapshot when switching sync to append/incremental

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-03-17T10:55:02.653Z updated=2025-03-17T10:55:02.653Z -->

Hey! I have a set of syncs currently running as snapshots that I want to switch to incremental appends. Is there a way to force a snapshot on the first build/remove existing transactions in order to avoid duplicate data after doing the switch?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-03-19T11:24:54.763Z updated=2025-03-19T11:24:54.763Z -->

hey @user !

If these are JDBC syncs, it’s a bit convoluted at the moment, you’d need to:

- enable incremental while keeping a SNAPSHOT

- save and run the sync - this overwrites existing data and sets an initial value for the incremental parameter

- switch to APPEND

- save the sync

on the next run, only the delta will be ingested.

Hope this makes sense,

Barth
