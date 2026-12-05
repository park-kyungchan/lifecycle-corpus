---
title: "Unzipping files in Pipeline Builder"
source_url: "https://community.palantir.com/t/939"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f0a6cdc4b13cfa1caebc82fc23c39cbbc58e52c090a255f571ce133d0fa687b1"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Unzipping files in Pipeline Builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-05T22:38:54.011Z updated=2024-08-05T22:38:54.011Z -->

I have a sync that pulls in entire files from an SFTP source. Sometimes the files are CSVs and sometimes they’re zipped CSVs, and when they’re zip files the Pipeline Builder transform that I’m using to parse the files (extract rows from a CSV file) breaks. Is there any way to handle this in Pipeline Builder or Data Source? I’d like to avoid using a python transform if possible.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-06T10:10:16.498Z updated=2024-08-06T10:10:16.498Z -->

I can answer on the Pipeline Builder side – currently we don’t support unzipping CSV’s but we’re actively tracking this feature request and can update this when we start working on it

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-08-06T16:04:01.423Z updated=2024-08-06T16:04:01.423Z -->

That’s great to hear, is there a projected rollout date for this feature? And will it support some kind of logic that’s able to deal with the uncertainty around whether or not the file is zipped (as far as I’m aware, I can’t use a Case statement to transform a file with no schema – is that correct?)

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-08-06T22:32:29.336Z updated=2024-08-06T22:32:29.336Z -->

I misread this as the feature being actively developed, my bad! An update when work starts would be great
