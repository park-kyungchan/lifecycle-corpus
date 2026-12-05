---
title: "How to aggregate at higher-level dimension for time-series?"
source_url: "https://community.palantir.com/t/6107"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-02-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "4ea24575223669724d4787f1abfd43c939eb7d1114c29f465c48d4d619e49b91"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to aggregate at higher-level dimension for time-series?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2026-02-26T20:16:01.272Z updated=2026-02-26T20:16:01.272Z -->

I have very long time-series. I would like to aggregate at month or even year granularity.

Via derived time-series:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/fb00738b0e15f5d65f39b4181366a526358ab5d9_2_307x500.png)image702×1140 57.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/fb00738b0e15f5d65f39b4181366a526358ab5d9.png)

Via api: https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/time-series-properties/stream-points/

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/a185f89b00f81de7ce7cf51803e9820234d00d44_2_625x500.png)image1588×1270 190 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/a185f89b00f81de7ce7cf51803e9820234d00d44.png)

How could I aggregate at month level ? year level ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2026-02-26T23:02:56.631Z updated=2026-02-27T15:00:28.220Z -->

Since month and year are not fixed time periods I think they’re not supported for this card. We do have the [periodic aggregate card](https://www.palantir.com/docs/foundry/quiver/card-periodic-aggregate/) which should allow you to choose month or year but the semantics are a bit different (the docs explain the difference between rolling aggregate and periodic aggregate).

You could also stack multiple operations (do a rolling aggregate on a weekly basis and then do a rolling aggregate on that series of every 4 points to get approximately monthly values or every 52 points to get approximately yearly values). Or just approximate a month as 30 days and a year as 365 days and do a daily aggregation for that number of days
