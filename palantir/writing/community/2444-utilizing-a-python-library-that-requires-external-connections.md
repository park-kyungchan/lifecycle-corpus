---
title: "Utilizing a Python Library that requires external connections"
source_url: "https://community.palantir.com/t/2444"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "04eb9b56bc3c0ca97b15764adbd3894b705befd13ef20fd22837fb290c784684"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Utilizing a Python Library that requires external connections

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-06T21:30:54.157Z updated=2025-01-06T21:32:45.846Z -->

I am wanting to use the [Kaggle Python Library](https://github.com/Kaggle/kaggle-api/blob/main/docs/README.md) to ingest some data and build some workshop + pipeline workflows.

Given that they don’t offer direct REST access and only offer Python support, I think the only implementation on Foundry that fits is an External Python Transform. However, I’d prefer to be able to use it more as a Function (i.e connect to Automate or Objects to get new comments/posts as they happen).

Additionally, it requires either adding files to folder trunk (`~/.kaggle/kaggle.json`) or edit `env` variables to function properly.

Curious if anyone has seen other deployment/integration patterns for something like this.

Thanks!
