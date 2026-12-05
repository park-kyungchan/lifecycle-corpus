---
title: "Inner join a small dataset and a massive timeseries dataset in Foundry efficiently"
source_url: "https://community.palantir.com/t/3842"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d9b62f1b43f1168b5b62bbe7e6aa10154968be2e44e86f7d754ed22692e9e4ad"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# Inner join a small dataset and a massive timeseries dataset in Foundry efficiently

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-05-12T13:51:10.016Z updated=2025-05-12T13:51:10.016Z -->

Hey,

I have 2 datasets. One is a small number of timeseries ids (1k - 15k) and the other is a 8.3 trillion row timeseries dataset of size 50+ TB. The timeseries has a soho projection associated to it since it is indexed as a timeseries. My goal is to perform an inner join of the two to effectively just extract the timeseries with the timeseries ids stored in the smaller dataset.

When performing an inner join between these datasets, spark seems to try to batchscan the entire 50 TB dataset which takes an extremely long time and is very costly.

Whats the most efficient way to perform this operation?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-05-12T16:04:34.512Z updated=2025-05-12T16:04:34.512Z -->

I see this in my physical plan so I believe the join is already being broadcast but its still extremely slow ![:confused:](https://emoji.discourse-cdn.com/apple/confused.png?v=14)

```
            +- BroadcastHashJoin [<redacted>#83], [<redacted>#86], Inner, BuildLeft, false
               :- BroadcastQueryStage 3
               :  +- BroadcastExchange HashedRelationBroadcastMode(List(input[0, string, true]),false), [plan_id=293]

```
