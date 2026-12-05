---
title: "How/When can I change the spark configuration of a build via conf.set?"
source_url: "https://community.palantir.com/t/4882"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-08-27"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8572a37cf8ee4ee4c139862e8fb4ededc28ecc344b2fdb175a7ec7590beaffa6"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# How/When can I change the spark configuration of a build via conf.set?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-08-27T16:36:16.177Z updated=2025-08-27T16:36:16.177Z -->

I have a pipeline, defined in code repository, and I need to apply particular configuration to make the run successful (for example if I want to change `pivotMaxValues`, or the skew configuration, etc.).

Given that I can access the context by adding `ctx` as a parameter of my transform, I can actuall perform `conf.set` on the spark session, like:

```
def compute(ctx, ...):
   ctx.spark_session.conf.set("spark.sql.pivotMaxValues", 50000)

```

Is this configuration taken into account ? How does it relates to transform profiles ([see docs](https://www.palantir.com/docs/foundry/code-repositories/spark-profiles)) ? Which config will work and which don’t ?
