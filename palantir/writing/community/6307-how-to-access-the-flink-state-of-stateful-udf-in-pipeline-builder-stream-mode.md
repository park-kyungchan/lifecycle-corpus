---
title: "How to access the flink state of stateful UDF in Pipeline Builder stream mode?"
source_url: "https://community.palantir.com/t/6307"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-04-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ff3c26469b9da2d0e6246a9428a5515a44adff252d975d6beeb9665e6a7b9991"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# How to access the flink state of stateful UDF in Pipeline Builder stream mode?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2026-04-02T08:47:28.059Z updated=2026-04-02T08:53:10.669Z -->

Is it somehow possible to access the state in the flink checkpoint of a streaming pipeline, of a stateful Java UDF executed in a Pipeline Builder in streaming mode ?

Usecase: Whenever there is a schema change, or something that requires to “migrate the state” of long running window/stateful UDF, it might require a replay, and so will require to “recover the current state” to “inject it in the next replay”.

[![StatefulMigration](https://canada1.discourse-cdn.com/palantir/optimized/2X/b/bb4261e29910f6ac2bb164639c0129c524b95cef_2_690x335.jpeg)StatefulMigration1041×506 70.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/bb4261e29910f6ac2bb164639c0129c524b95cef.jpeg)

What are the solutions to migrate the old state into the new state or at least to access the state (e.g. to be able to dump the state in a dataset, move upstream, union/join and seed the new stateful UDF state with it)
