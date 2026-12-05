---
title: "How can I configure on additional X Axis on Workshop Chart XY Widgets?"
source_url: "https://community.palantir.com/t/1511"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "4292a1f953926063f08b8c027874d3b3ab65800e6b50bec8b656f72db74a5644"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I configure on additional X Axis on Workshop Chart XY Widgets?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-10-10T18:21:41.161Z updated=2024-10-10T18:21:41.161Z -->

In Workshop, I’m display some data with a X axis that is time (e.g. days) and a Y axis that is some value (e.g. count of objects).

I would like to display a second X axis, to show the time in a different bucketing (e.g. weeks) as well, like this:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/a253d918b533bcad2cc2266de67f8cf7790b9a2d_2_690x28.png)image707×29 9.04 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/a253d918b533bcad2cc2266de67f8cf7790b9a2d.png)

Is it possible ? How to build it ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-11T10:03:20.917Z updated=2024-10-11T10:03:20.917Z -->

Workshop does display multiple time axis when for instance the bucketing is by month, and data spans over multiple years, and it’s wide enough to display both months and years. I don’t think it displays weeks though.

If you need something more custom, you should look into using Vega Charts which now have a dedicated Workshop widget: [https://www.palantir.com/docs/foundry/workshop/widgets-vega-chart/](https://www.palantir.com/docs/foundry/workshop/widgets-vega-chart/)
