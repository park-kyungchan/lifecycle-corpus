---
title: "How do I configure an aggregation board in streaming pipeline builder to emit intermediate results after every record?"
source_url: "https://community.palantir.com/t/239"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-16"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "afa885351c5262e1cae2c8dcc3774fbb8dbbe1eafd6bf40e219e37e50cb9207a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How do I configure an aggregation board in streaming pipeline builder to emit intermediate results after every record?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-16T15:28:18.749Z updated=2024-05-16T15:28:18.749Z -->

In pipeline builder, I configured the board “Aggregate Over Window” to calculate the rolling average of my value over a 4 hour period. But it looks like it’s only emitting results after the 4 hour window is passed. I want my results after every record, not just after 4 hours.

Image contains notional data

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/492562517838dd44f7b793b904f16b6166e6dcb6_2_690x411.png)image987×588 40 KB](https://canada1.discourse-cdn.com/palantir/original/1X/492562517838dd44f7b793b904f16b6166e6dcb6.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-16T15:29:36.349Z updated=2024-05-16T15:29:36.349Z -->

You can configure the “Aggregate Over Window” board with an early count trigger set to 1. This will make the board emit results after every record.

Image has notional data:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/246bdb7f01a07673bc0d69d99294a60ae0b5383b_2_572x499.png)image997×870 56.2 KB](https://canada1.discourse-cdn.com/palantir/original/1X/246bdb7f01a07673bc0d69d99294a60ae0b5383b.png)
