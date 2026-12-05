---
title: "Execute an API call during a Stream in Foundry?"
source_url: "https://community.palantir.com/t/475"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "072fa4d0b3c42434e1fd14a486b21a348cbb155ee46d884f386b900411677c59"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 8 regular posts); usernames omitted."
---
# Execute an API call during a Stream in Foundry?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-06-20T15:41:55.064Z updated=2024-06-20T15:41:55.064Z -->

I want to execute an API call (not AIP/not an LLM/not a model) as part of a streaming pipeline.

This would for example be an API to resolve an adress to a geospatial point, with a third party service.

How can I do this ? Is it possible ?

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2024-09-16T21:32:07.006Z updated=2024-09-16T21:32:07.006Z -->

Yes, you can use a [UDF](https://www.palantir.com/docs/foundry/transforms-java/user-defined-functions/#user-defined-function-definition-yaml) to hit an external api as part of a stream.

---

<!-- post 5 group=Palantirians admin=False moderator=True created=2024-09-18T03:50:35.558Z updated=2024-09-18T03:50:35.558Z -->

Currently, you can only write streaming UDFs in Java. You can also execute python functions from a streaming pipeline, however, [queries are not yet supported](https://www.palantir.com/docs/foundry/functions/overview/#function-feature-support-by-language) in python functions.

I believe external sources are supported in streaming UDFs.

---

<!-- post 7 group=Palantirians admin=False moderator=True created=2024-09-20T13:40:47.049Z updated=2024-09-20T13:40:47.049Z -->

The biggest question here would be what are the latency requirements? If the latency requirement is upwards of 10 mins, it might make more sense to do this as an incremental batch transform (python or java).

For other tradeoff considerations, I’d take a look at the [docs on streaming vs batch](https://www.palantir.com/docs/foundry/building-pipelines/stream-vs-batch/#comparison-streaming-vs-batch).
