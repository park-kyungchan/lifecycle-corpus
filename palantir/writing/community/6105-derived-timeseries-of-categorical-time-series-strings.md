---
title: "Derived timeseries of \"Categorical time series\" (strings)"
source_url: "https://community.palantir.com/t/6105"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-02-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "62276e30a9a1f57f26ae92de2a0c1ae9c9904948ab25964620581201869bbbcc"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Derived timeseries of "Categorical time series" (strings)

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2026-02-26T20:06:38.364Z updated=2026-02-26T20:10:00.771Z -->

I have multiple time-series that are Categorical, aka, they are not integer or floats, but strings types.

I would like to have a derived timeseries that acts as a “fallback” between different timeseries, for instance:

`If time-series-A is present, take time-series A. Else, take time-series-B. Else, take time-series-C.`

I want to use the `Combine time series` card.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/b/badb322ff79225e46599d80d72fe5f6d899f71d1_2_690x225.png)image3068×1002 139 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/badb322ff79225e46599d80d72fe5f6d899f71d1.png)

It seems that in the derived time-series UI, an error occur if I’m trying to derived new categorical time-series with `A node has an input with an incompatible type. It's likely a categorical series was used as a numeric input, or vice versa`.

Is there a way to achieve this ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2026-02-26T23:00:04.704Z updated=2026-02-27T16:30:30.149Z -->

I think in this case the combine time series card might not support categorical series which is why you’re getting that error. I think you can maybe try to hack this with a time series formula (i.e. use if/else statements in the formula to determine which formula’s values to use).

Edit: This was actually an issue with the implementation of the combine time series card that will be fixed soon but this should work.
