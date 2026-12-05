---
title: "Stream and batch dataset join behavior with keyed stream"
source_url: "https://community.palantir.com/t/3945"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a3f47cdf3a37a1ac6a5dd533067a5c2bc4513460cc7efef6c9ba20e934c0cbc9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Stream and batch dataset join behavior with keyed stream

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-05-20T17:44:27.309Z updated=2025-05-20T17:47:03.821Z -->

Hey!

I have a stream of events, keyed by a column `idColumnA`, I want to use to back an object type with `idColumnA` as the primary key.

The stream also contains another `idColumnB` which contains a reference to an ID for a row from another dataset generated via a batch sync.

I want to do a left join of the stream with the batch dataset (following the docs [here](https://www.palantir.com/docs/foundry/pipeline-builder/transforms-streaming-joins/#join-streams-with-batch-datasets)) to populate some additional columns on the streamed events from the batch synced data.

What’s the expected behavior on existing streaming records when new matching rows are added to the batch dataset in subsequent transactions?

e.g.

- New record arrives in stream for `idColumnA=123`,  `idColumnB=456`, and there is no matching row in batch dataset

  - Output of join has nulls for columns from batch dataset

- Batch dataset is updated to add new row for `idColumnB=456`

  - Assuming the join in the streaming pipeline runs when the next record arrives, does it include the latest record for each streamed key in the join against the new batch dataset, or only join newly received records?

The desired behavior I’m looking for here is that the object for a given `idColumnA` gets populated with the latest view of columns from the associated `idColumnB` row

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-05-22T03:42:41.327Z updated=2025-05-22T03:42:41.327Z -->

Hey there!

The behavior of the left join is that of a lookup table, your intuition is correct. A match will only be emitted once a record from the stream side is processed and a valid match exists in the RHS.

If the batch dataset is incremental and receives append transactions, then the RHS of the join will be periodically updated and reindexed to reflect the most up to date data at some cadence, however matches against records already seen in the stream will not be emitted.

It sounds like the behavior you desire somewhat mimics the outer caching join. If you read your RHS as a stream instead of a lookup table, you can use it in a the OCJ stateful join, which will store in state matches, and emit appropriately whether the RHS or LHS record is emitted first.
