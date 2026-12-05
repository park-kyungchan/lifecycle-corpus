---
title: "Compute module for large .mdf files"
source_url: "https://community.palantir.com/t/5642"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-12-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "83793c169af39f383c15dd106a96f8c46fc9c288721ddadc4d0485a1c3317af2"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Compute module for large .mdf files

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-12-08T14:49:19.619Z updated=2025-12-08T14:49:19.619Z -->

How should I configure a compute module that needs to read large files that represent databases and output some tables from the db into Foundry datasets?

I have a docker container that works well locally, and I am not sure what’s the best way to set it up with compute modules.

It takes large (20-50 GB) *.mdf files that represent sqlserver databases. Container attaches the database and reads then writes files.

In Foundry, I am not sure if I should use the pipeline approach, if I should mount a volume, etc.

A data connector will sync the .mdf files and write them to a dataset.

For reference the container uses this image that gives everything to read the raw files:  mcr.microsoft.com/mssql/server:2017-latest

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-12-08T15:36:40.677Z updated=2025-12-08T15:36:40.677Z -->

You should use Functions mode for this workflow.

Pipeline mode only supports writing to output *streams*.
