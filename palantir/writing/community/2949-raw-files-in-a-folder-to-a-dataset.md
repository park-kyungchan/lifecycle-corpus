---
title: "Raw files in a folder to a dataset"
source_url: "https://community.palantir.com/t/2949"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "36c092971132b3bafd0bc2b3a281f2c2bbdb8dd32315f9a9037643b8f0633b14"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Raw files in a folder to a dataset

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-20T17:25:11.445Z updated=2025-02-20T17:25:11.445Z -->

I have a folder in foundry with many raw files (.csv, .xlsx). I want to grab all of the files and put them files into a single dataset. I don’t want to download the files and re-upload them into a dataset. How would i do this in code repositories with a transform? what foundry apis would i use?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-02-20T20:09:38.499Z updated=2025-02-20T20:09:38.499Z -->

You should be able to leverage the [Public API](https://www.palantir.com/docs/foundry/api/v2/) to list, get and upload [files](https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/files/file-basics/) to a new dataset.

If using python, I’d recommend using the [Palantir Platform SDK](https://github.com/palantir/foundry-platform-python) to interact with the public api.
