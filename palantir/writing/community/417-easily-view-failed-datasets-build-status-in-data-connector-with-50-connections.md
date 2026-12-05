---
title: "Easily View Failed Datasets' Build Status in Data Connector with 50+ Connections"
source_url: "https://community.palantir.com/t/417"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "56eb492da491dbe50043837180a555ceda445901e9a3aebe090d94ab6b95d368"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Easily View Failed Datasets' Build Status in Data Connector with 50+ Connections

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-12T00:47:07.826Z updated=2024-06-12T00:47:07.826Z -->

Is there an easy way to view only the failed datasets’ build status when there are more than 50 connections in a single Data Connector? Currently, SAP engineers have to go into each dataset, check the build history, and verify the build results one by one.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-12T20:01:30.114Z updated=2024-06-12T20:01:30.114Z -->

You could expand the source in Data Lineage, then color the datasets by build status. Then you could filter down to only failed builds in the UI and use the history and build timeline tabs at the bottom for more information.

Screenshot contains only notional data:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/34d1c3a860a1d2170242f1010ee8c25ece310548_2_690x417.png)image2153×1304 188 KB](https://canada1.discourse-cdn.com/palantir/original/1X/34d1c3a860a1d2170242f1010ee8c25ece310548.png)
