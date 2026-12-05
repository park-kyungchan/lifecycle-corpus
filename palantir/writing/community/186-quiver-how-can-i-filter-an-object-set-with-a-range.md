---
title: "Quiver - How can I filter an object set with a \"range\"?"
source_url: "https://community.palantir.com/t/186"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d1b84f41f47a98d356f1b8ca20b3fede3478120725a05879c3182114a1bcadea"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Quiver - How can I filter an object set with a "range"?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-05-02T11:18:30.600Z updated=2024-05-02T11:18:36.148Z -->

I’m having a Quiver in which I’m using Vega Plot. The selection on the Vega plot is producing a Transform Table with 2 ranges columns “Number Ranges”.

I want to filter my original Object set with those ranges.

e.g. propertyyA = 10, 20, 30 on 3 different objects

I display them in a Vega plot

The user can select via a rectangle [10, 25]

I want to filter my base object set so that I get only the object for which propertA is in range [10,25]

Is it possible to achieve this ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-05-02T11:22:31.883Z updated=2024-05-02T11:22:31.883Z -->

You can popout cells of the “range” so that they become numeric parameter that then you can use as filters.

See [https://www.palantir.com/docs/foundry/quiver/cards-vega-plot/#construct-a-drill-down-workflow](https://www.palantir.com/docs/foundry/quiver/cards-vega-plot/#construct-a-drill-down-workflow)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-02T13:38:52.017Z updated=2024-05-02T13:39:38.518Z -->

Yes the response above is correct, you can

1. Hover over the Transform Table cell to “pop out” the numeric range value

2. Convert the numeric range into a “range start” and “range end” value via the [next actions menu](https://www.palantir.com/docs/foundry/quiver/timeseries-visualize/#next-actions-menu)

3. Filter the original object set using the start and end values as parameters, with the “between” filter option

There’s also a fix in progress which will allow you use a “within” filter option, and directly insert the numeric range there (without having to split it into start and end dates)

[![Screenshot 2024-05-02 at 9.24.21 AM](https://canada1.discourse-cdn.com/palantir/optimized/1X/ba6342e64fa6d20483154a2746a600a0b974c8fe_2_690x427.png)Screenshot 2024-05-02 at 9.24.21 AM2130×1320 221 KB](https://canada1.discourse-cdn.com/palantir/original/1X/ba6342e64fa6d20483154a2746a600a0b974c8fe.png)

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-06-13T00:20:14.878Z updated=2024-06-13T00:20:14.878Z -->

Quiver now includes a “within range” filter type, so you can instead follow these two steps:

1. Hover over the Transform Table cell to “pop out” the numeric range value

2. Use an “Object set filter” card to filter the original object set. Use a “within range” filter option, inputting the range from step 1 as the parameter

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/353363fad5a56db5d6dfec49f0bcae0ede30e3d0_2_690x101.png)image2086×306 18.3 KB](https://canada1.discourse-cdn.com/palantir/original/1X/353363fad5a56db5d6dfec49f0bcae0ede30e3d0.png)
