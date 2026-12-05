---
title: "Is it possible to ingest data from a Kafka topics as batch datasets instead of streams?"
source_url: "https://community.palantir.com/t/3917"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d7df8b49b7d37cba24e1d81a4ef8933cbeab629594de2ec7d94b7f9d225a8614"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Is it possible to ingest data from a Kafka topics as batch datasets instead of streams?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-05-19T09:46:08.548Z updated=2025-05-19T09:46:08.548Z -->

I am ingesting data from a Kafka topic into Foundry Streams. But I don’t actually need the near real-time update capabilities offered by Foundry Steams in this particular instance.

Is there a way to ingest data from a Kafka topic on a schedule (e.g. every 5, 15 or 30 mins) into regular datasets using batch compute (w/o every utilizing Flink)?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-05-19T09:57:02.342Z updated=2025-05-19T09:57:02.342Z -->

hey @user

Consuming Kafka as a stream is the most efficient way and why we only support this ingestion method.

If you don’t need to have all of your downstream pipelines to be real-time, our recommendation is to use the archive dataset (also called [cold buffer](https://www.palantir.com/docs/foundry/data-integration/streams#cold-buffer)) as a batch input to your pipeline.
