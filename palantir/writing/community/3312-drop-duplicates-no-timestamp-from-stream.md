---
title: "Drop duplicates (no timestamp) from stream"
source_url: "https://community.palantir.com/t/3312"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "08d69fd1a1205a755ca4b1b47babd7ccbdf32889077c7caf8c62b3c8382df68b"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Drop duplicates (no timestamp) from stream

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-03-26T21:24:38.438Z updated=2025-03-26T21:24:48.132Z -->

im trying to extract unique entities from a streaming timeseries dataset. so i’d drop the timestamp and want the output to be a dataset deduped on the entity_id. im not seeing a way to either drop duplicates without a timestamp or even output the dataset as incremental or some way to dedupe on that key. any ideas?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-03-26T21:27:37.950Z updated=2025-03-26T21:28:00.614Z -->

Are you able to use the archive dataset for the stream to process and dedupe? Link to docs: [Cold Buffer](https://www.palantir.com/docs/foundry/data-integration/streams#cold-buffer)
