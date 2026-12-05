---
title: "How can I make an X vs Y plot in Quiver where the X axis isn't time?"
source_url: "https://community.palantir.com/t/2272"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0d10ddd2ca3022cd862fb34864766a53c7d53807e430da1bbd97a2ac469851f3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I make an X vs Y plot in Quiver where the X axis isn't time?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-12-19T14:43:48.774Z updated=2024-12-19T14:43:48.774Z -->

Hey,

I have created a transform table in Quiver with some numeric aggregations of time series. I want to plot these two columns against each other, using one as X axis and one as Y axis. They are both numeric. What is the simplest way to do this? Is the only solution a Vega plot?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-19T15:13:56.475Z updated=2024-12-19T15:13:56.475Z -->

The simplest way to do this in Quiver would be to:

1. create a “Categorical plot from transform table” card

2. group by the x column

3. create a sum (or other aggregation) of the y-column

4. in the display configuration of the card, set the display type to “Scatter chart”

5. back in the data configuration of the card, sort by value ascending (sorts by x-column ascending)
