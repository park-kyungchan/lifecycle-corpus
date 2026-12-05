---
title: "Consistent Schema across transactions"
source_url: "https://community.palantir.com/t/2719"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "138a9bbcb323e727e38c56f32d7f48f4a9d29f56b98530d0794b609be5fe0d22"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 3 regular posts); usernames omitted."
---
# Consistent Schema across transactions

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-30T18:33:01.208Z updated=2025-01-30T18:33:01.208Z -->

Hey, I have a dataset that writes out a snapshot transaction of a text file (with no schema). After manually providing a schema, I’m able to read the dataset as an input downstream no problemo. However, every time I create a new snapshot transaction, the schema is lost and I have to manually add it again - anyone know how to keep the schema persistent across transactions?
