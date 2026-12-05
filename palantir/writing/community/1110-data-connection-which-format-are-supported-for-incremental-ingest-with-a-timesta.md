---
title: "Data Connection - which format are supported for incremental ingest with a timestamp?"
source_url: "https://community.palantir.com/t/1110"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "5690fe7122a135e93034fbb81e1a3872a61cc8a975eafd1902c76df91d9f0c13"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Data Connection - which format are supported for incremental ingest with a timestamp?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-08-22T07:11:46.741Z updated=2024-08-22T07:16:09.834Z -->

When ingesting incrementally from a source-system, I need to specify a timestamp column to avoid old already ingested data to be ingested again. In short I need to use a timestamp column as the incremental column of my incremental sync.

My Query looks like

`SELECT * FROM "table" WHERE "some_timestamp_col" > ?`

Which columns types are supported and will yield to a working incremental ingest ? (no duplicated rows, no error)

- A timestamp column ingested as a String as a date-time epoch-time, like `2021-10-12 00:00:00`

- A timestamp column ingested as a String as an epoch timestamp representation, like `1634083200 `

- A timestamp column ingested as a Long

- A timestamp column ingested as a Timestamp

- A timestamp column ingested as a Date

- Other ?

When I say “ingested as”, that’s the kind of statement I have in mind:

`SELECT *, EXTRACT(EPOCH FROM "some_timestamp_col") FROM "table" WHERE "some_timestamp_col" > ?; ` in Postgres Syntax

To what [I see in the docs](https://www.palantir.com/docs/foundry/questions-answers/data-connection/#how-can-we-handle-the-loss-of-microsecond-precision-in-data-connection-when-importing-timestamps-for-incremental-syncs-to-avoid-duplicate-entries), there might be cases where microseconds are dropped during the ingestion, hence generating duplicated data. In which case this can be a problem ?
