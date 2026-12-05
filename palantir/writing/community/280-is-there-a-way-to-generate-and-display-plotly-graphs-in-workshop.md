---
title: "Is there a way to generate and display Plotly graphs in Workshop?"
source_url: "https://community.palantir.com/t/280"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6730eb2aa3fdf46a8e3685629c3deb10c6cc62287158b1245005c5fbb741e687"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Is there a way to generate and display Plotly graphs in Workshop?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-29T08:35:55.515Z updated=2024-05-29T08:37:01.148Z -->

We would like to generate and display plotly graphs in workshop. At the moment we have a Jupyter Notebook that creates these graphs. But we would like to generate them dynamically (and display them) in workshop when an action is taken by the user.

An example and explanation of how we could achieve it would be great!

Thanks

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-29T13:46:57.224Z updated=2024-05-29T13:47:24.756Z -->

Unfortunately not as of today. What you can do instead is display a similar looking graph via the Slate app or Quiver app in Foundry and use a widget such as the iFrame widget or Quiver Dashboard widget to display these apps in your Workshop module.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-29T14:02:26.874Z updated=2024-05-29T14:02:26.874Z -->

Great, thanks. I will give that a go!

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-06-01T02:04:53.032Z updated=2024-06-01T02:04:53.032Z -->

@user you might try [Vega/Vega-lite plots](https://www.palantir.com/docs/foundry/quiver/cards-vega-plot/#vega-lite-selection) it Quiver as an alternative that offer much of the expressability of plotly.

The AIP configuration can help get you stated with Vega syntax!
