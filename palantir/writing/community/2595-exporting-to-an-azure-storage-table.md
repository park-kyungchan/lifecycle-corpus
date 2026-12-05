---
title: "Exporting to an Azure Storage Table"
source_url: "https://community.palantir.com/t/2595"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e0c0a33f156575b58f10bf15ef17146dd250599bb0f91892e6879e0656682e47"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Exporting to an Azure Storage Table

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-21T16:45:41.970Z updated=2025-01-21T16:45:41.970Z -->

I am connecting via an agent to a user’s Azure Table Storage table, and I am trying to enable table exports. Looks like table exports are not natively supported within the ATS managed driver, nor via an external transform, as I see the message `Usage in code is not supported for Sources connecting via an Agent` .

I am able to connect instead via the general JDBC driver, but when I try the different export modes, I get one of the following error messages in the screenshots. These appear to me like the Foundry JDBC connection is not compatible with ATS table exports, is this accurate? Anything else I can try here to export to an Azure Table Storage table?

![image](https://canada1.discourse-cdn.com/palantir/original/2X/f/f831603d4798869841d8e6db2dc7aef3380111b7.png)

![image](https://canada1.discourse-cdn.com/palantir/original/2X/8/84c0afbaea415ab9589775e9c35559dc25481d89.png)
