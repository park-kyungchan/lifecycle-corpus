---
title: "How to autosize a Vega chart in the Workshop Vega chart?"
source_url: "https://community.palantir.com/t/1785"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "661945b5b06f8438b6abba9d61356be4019fcbe012448fbf1da7bb9c0a8329a8"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 6 regular posts); usernames omitted."
---
# How to autosize a Vega chart in the Workshop Vega chart?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-11-07T07:47:17.000Z updated=2024-11-07T07:47:17.000Z -->

I would like the vega chart to fit the area where it is display.

I tried the below configuration without any luck:

```
"autosize": {"type": "fit"} 
"width": "container"
"height": "container"

```

How can I make the Vega chart to be fitting the size of the widget in Workshop ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-07T14:59:22.240Z updated=2024-11-07T14:59:22.240Z -->

Are you using the Vega schema, or the Vega-Lite schema?  For Vega-Lite you can set height and width to “container” and that should be sufficient. Right now we only have data input support for the Vega-Lite schema, but Vega schema support will be coming soon.

Regardless the widget can still render Vega schema, so to get responsive sizes I believe you will need to use signals. See this [stack overflow question](https://stackoverflow.com/questions/72770648/responsive-width-and-height-fit-entire-plot-to-screen-size) for an example spec. I believe the key is this part of the spec:

```
"signals": [ {
    "name": "width",
    "init": "isFinite(containerSize()[0]) ? containerSize()[0] : 200",
    "on": [
      {
        "update": "isFinite(containerSize()[0]) ? containerSize()[0] : 200",
        "events": "window:resize"
      }
    ]
  }],

```

Let me know if that is helpful.  Once we have Vega schema support I will ensure this is possible, either through configuration or more clear spec suggestions in the documentation.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-11-12T14:05:45.138Z updated=2024-11-12T14:05:58.375Z -->

@user Yes, it sounds like supporting the Vega input directly is exactly what you worked around.  This feature merged late last week and should be a part of the release on Monday November 18th.

Your workaround sounds reasonable, and as for your issue I became aware of this function reloading error state last week!  I fixed the issue and it should be released tomorrow, Wednesday November 13.

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2025-01-30T15:23:27.523Z updated=2025-01-30T15:23:27.523Z -->

@user we are indeed tracking improvements to the Vega editor. There is no immediate timeline, but the hope is that we can host the same editor you get online in Foundry.
