---
title: "Using AIP to predict a future time series"
source_url: "https://community.palantir.com/t/2105"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "eb0ef584310497db5588f4836e8334e1305585329153a78124d895a24c3f22df"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Using AIP to predict a future time series

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-12-05T17:18:42.239Z updated=2024-12-05T17:18:42.239Z -->

We have a year of time series data which shows building occupancy by the minute.

Is there a way we can leverage AIP to predict a future occupancy time series?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-05T17:45:12.513Z updated=2024-12-05T17:45:12.513Z -->

Hi @user, great question!

When using time series with AIP, consider that large language models may need some help analysing numerical data in a large time series dataset.

The best way to do this in my opinion would be to provide a [Typescript function that aggregates over a time series property](https://www.palantir.com/docs/foundry/time-series/time-series-in-functions/) and serialises that to a string as [a tool to AIP Logic](https://www.palantir.com/docs/foundry/logic/getting-started/#call-function).

For example, let’s say I wanted my AIP Logic function to tell the user if building occupancy was increasing, decreasing, higher than average, etc. I could write a Typescript function that would a) see if occupancy was increasing/decreasing, and b) tell me if the occupancy was above/below average and pass this as a string to my logic function for each time bucket I want to look at e.g. 1 hour.

Hope this helps!

JG.
