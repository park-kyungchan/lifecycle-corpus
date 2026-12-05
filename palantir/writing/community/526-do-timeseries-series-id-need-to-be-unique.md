---
title: "Do timeseries Series ID need to be unique?"
source_url: "https://community.palantir.com/t/526"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0c94937589e027aa1b8a044d047dcd16f99542cbb0f2d99f07a60ed34417e5b1"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Do timeseries Series ID need to be unique?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-06-26T07:07:11.849Z updated=2024-06-26T07:20:15.614Z -->

I see in the UI of a timeseries sync that “A series can only be written by a single sync” but I see [in the documentation that “qualified ID” exist](https://www.palantir.com/docs/foundry/time-series/time-series-concepts-glossary/#qualified-series-id), which include the timeseries sync RID, hence making it unique per sync.

Do timeseries sync need to be unique across timeseries sync ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-26T14:53:30.027Z updated=2024-06-26T14:53:30.027Z -->

By default series IDs must be unique across time series syncs!

Qualified series IDs are necessary when backing a time series property by more than one time series sync. [Backing a time series property with multiple time series syncs](https://www.palantir.com/docs/foundry/time-series/multisync-time-series-setup/#back-a-tsp-with-multiple-time-series-syncs) is a beta feature. Contact Palantir Support if you are interested in using this capability.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-09-04T14:41:51.435Z updated=2024-09-04T14:41:51.435Z -->

Hi Vincent,

I wanted to let you know that backing time series properties with multiple time series syncs is no longer a beta feature. You can learn more about generating qualified series IDs [here](https://www.palantir.com/docs/foundry/time-series/create-or-select-ts-ot/#multiple-datasets-for-a-single-measurement-type). By default, series IDs still must be unique across time series syncs.
